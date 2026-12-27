"""Stage 3 - render the nine scenes, frame by frame.

Reads  : assets/stills/*.png, assets/overlays/*.png, data/timeline.json
Writes : build/segments/s1a.mp4 ... s8.mp4   (true CFR, exact frame counts)

The move is done here, in Python, with float crop boxes -- never with
ffmpeg's zoompan, which quantises the zoom per frame and reads as camera
shake. ffmpeg is used only as an encoder, fed raw rgb24 frames on stdin.
"""

import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageFilter

import config as C

WANT = set(sys.argv[1:])          # python s3_render.py s1a  -> render one scene


# ---------------------------------------------------------------- geometry
def smooth(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def load_source(path):
    if path.suffix == ".mp4":
        raise SystemExit(f"{path.name} is a segment, not a still - see tools/phoenix_scene.py")
    im = Image.open(path).convert("RGB")
    tw = round(im.height * 16 / 9)
    if tw <= im.width:                       # crop 16:9 out of a wider frame
        x = (im.width - tw) // 2
        im = im.crop((x, 0, x + tw, im.height))
    return im


def crop_at(im, zoom, cx, cy):
    bw, bh = im.width / zoom, im.height / zoom
    x0 = min(max(cx * im.width - bw / 2, 0), im.width - bw)
    y0 = min(max(cy * im.height - bh / 2, 0), im.height - bh)
    return im.resize((C.W, C.H), Image.BICUBIC, box=(x0, y0, x0 + bw, y0 + bh))


def with_alpha(img, k):
    if k >= 0.999:
        return img
    out = img.copy()
    out.putalpha(img.getchannel("A").point(lambda v: int(v * k)))
    return out


# ---------------------------------------------------------------- logo
def logo_layers():
    mark = Image.open(C.LOGO).convert("RGBA")
    h = C.LOGO_H
    mark = mark.resize((round(mark.width * h / mark.height), h), Image.LANCZOS)
    canvas = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
    canvas.paste(mark, C.LOGO_XY, mark)

    shadow = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
    dx, dy = C.LOGO_SHADOW["offset"]
    shadow.paste(mark, (C.LOGO_XY[0] + dx, C.LOGO_XY[1] + dy), mark)
    a = shadow.getchannel("A").filter(ImageFilter.GaussianBlur(C.LOGO_SHADOW["blur"]))
    shadow.putalpha(a.point(lambda v: int(v * C.LOGO_SHADOW["opacity"])))
    return canvas, shadow


# ---------------------------------------------------------------- pipeline
def encode_into(path, frames_total):
    cmd = ["ffmpeg", "-v", "error", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{C.W}x{C.H}", "-r", str(C.FPS),
           "-i", "-",
           "-c:v", "libx264", "-crf", "16", "-preset", "medium",
           "-pix_fmt", "yuv420p", "-r", str(C.FPS), "-frames:v", str(frames_total),
           str(path)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def render_scene(scene, cues, logo, shadow, fade_in=0.0, fade_out=0.0, panel=None):
    frames = scene["frames"]
    src = C.ROOT / scene["src"]
    im = load_source(src)
    (z0, z1), ((cx0, cy0), (cx1, cy1)) = scene["zoom"], scene["centre"]

    layers = []
    if panel:
        layers.append(panel)
    for cue in cues:
        layers.append((Image.open(C.OVERLAYS / cue["card"]).convert("RGBA"),
                       cue["at"], cue["fade"], cue["slide"]))
    layers.sort(key=lambda L: L[1])

    out = C.SEG_DIR / f"{scene['id']}.mp4"
    p = encode_into(out, frames)
    dur = frames / C.FPS

    try:
        for f in range(frames):
            t = f / C.FPS
            u = smooth(f / max(1, frames - 1))
            img = crop_at(im, z0 + (z1 - z0) * u,
                          cx0 + (cx1 - cx0) * u, cy0 + (cy1 - cy0) * u).convert("RGBA")

            for layer, at, fade, slide in layers:
                if t < at:
                    continue
                k = smooth(min(1.0, (t - at) / fade)) if fade > 0 else 1.0
                if slide:
                    tmp = Image.new("RGBA", (C.W, C.H), (0, 0, 0, 0))
                    tmp.paste(layer, (0, round(slide * (1 - k))))
                    img = Image.alpha_composite(img, with_alpha(tmp, k))
                else:
                    img = Image.alpha_composite(img, with_alpha(layer, k))

            img = Image.alpha_composite(img, shadow)
            img = Image.alpha_composite(img, logo)

            gain = 1.0
            if fade_in and t < fade_in:
                gain *= (t / fade_in) ** 1.2
            if fade_out and t > dur - fade_out:
                gain *= max(0.0, (dur - t) / fade_out) ** 1.2

            arr = np.asarray(img.convert("RGB"), dtype=np.float32)
            if gain < 1.0:
                arr *= gain
            # raw pipe has no schema: normalise dtype and contiguity here, once
            p.stdin.write(np.ascontiguousarray(arr, dtype=np.uint8).tobytes())
    finally:
        p.stdin.close()
        p.wait()

    if p.returncode:
        raise SystemExit(f"ffmpeg failed on {scene['id']}")
    print(f"  {scene['id']:>4}  {frames:4d} fr  {dur:6.3f} s  -> {out.relative_to(C.ROOT)}")


def main():
    timeline = json.loads((C.DATA / "timeline.json").read_text(encoding="utf-8"))
    C.SEG_DIR.mkdir(parents=True, exist_ok=True)
    spec = {s["id"]: s for s in C.SCENES}          # zoom / centre live in config

    logo, shadow = logo_layers()
    panel = None
    if C.AXES_PANEL:
        _, rel, at, fade = C.AXES_PANEL
        panel = (Image.open(C.OVERLAYS / rel).convert("RGBA"), at, fade, 0)

    for scene in timeline["scenes"]:
        if WANT and scene["id"] not in WANT:
            continue
        if scene["id"] == "s2":
            # built from the clip by tools/phoenix_scene.py, already CFR
            seg = C.SEG_DIR / "s2_cfr.mp4"
            if not seg.exists():
                raise SystemExit("run  python pipeline/tools/phoenix_scene.py  first")
            print(f"  s2    (clip)  -> {seg.relative_to(C.ROOT)}")
            continue

        if not spec[scene["id"]]["zoom"]:
            continue
        scene = {**scene, "zoom": spec[scene["id"]]["zoom"],
                 "centre": spec[scene["id"]]["centre"]}
        cues = [c for c in timeline["cues"] if c["scene"] == scene["id"]]
        render_scene(scene, cues, logo, shadow,
                     fade_in=0.55 if scene["id"] == "s1a" else 0.0,
                     fade_out=1.1 if scene["id"] == "s8" else 0.0,
                     panel=panel if scene["id"] == "s4" else None)

    print("stage 3 done - verify frame counts with s5 before you trust it")


if __name__ == "__main__":
    main()