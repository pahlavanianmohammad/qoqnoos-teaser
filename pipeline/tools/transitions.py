"""Three transition candidates, rendered from the two frames that meet.

    python tools/transitions.py renders/segments/s1b.mp4 renders/segments/s2_cfr.mp4 build/transitions

A = gold bloom   (the outgoing frame bleeds into a warm haze, the incoming one
                  arrives out of it) -- pretty, but it softens the phoenix
B = light wipe   (a hard bar sweeps left, the new frame is revealed behind it)
                  -- clean, but reads as a slide deck
C = whip bridge  (70 px horizontal smear, warm grade on the incoming shot)
                  -- chosen: it has a direction, and it hides the orange->cyan clash

The one rule encoded here: every branch returns uint8, contiguous. A raw
rgb24 pipe has no schema; a float array entering it desynchronises ffmpeg
and the writer dies on a closed pipe three hundred frames later.
"""

import subprocess
import sys

import numpy as np
from PIL import Image

W, H, FPS, N = 1920, 1080, 30, 45


def grab(path, last=True):
    ss = [] if last else ["-ss", "0"]
    p = subprocess.run(["ffmpeg", "-v", "error"] + ss + ["-i", str(path),
                        "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    if len(p.stdout) < W * H * 3:
        # fall back: decode from the start and keep the last frame
        p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True)
        buf = p.stdout[-W * H * 3:]
        return np.frombuffer(buf, dtype=np.uint8).reshape(H, W, 3).copy()
    return np.frombuffer(p.stdout[:W * H * 3], dtype=np.uint8).reshape(H, W, 3).copy()


def ease(t):
    return t * t * (3 - 2 * t)


def bloom(a, b, k):
    gold = np.array([255, 196, 118], np.float32)
    out = (a * (1 - 0.55 * k) + gold * (0.55 * k)).astype(np.float32)
    out += np.float32(38.0 * k)
    return np.clip(out * (1 - k * 0.15) + b * (k * 0.15), 0, 255)


def wipe(a, b, k):
    x = int(W * ease(k))
    out = a.copy()
    if x > 24:
        out[:, :x - 24] = b[:, :x - 24]
        bar = np.linspace(0, 1, 24, dtype=np.float32)[None, :, None]
        out[:, x - 24:x] = (a[:, x - 24:x] * (1 - bar) + 255 * bar).astype(np.uint8)
    return out


def whip(a, b, k):
    amt = 70.0 * max(0.0, 1 - abs(2 * k - 1))
    base = (a if k < 0.5 else b).astype(np.float32)
    if amt < 1:
        return base.astype(np.uint8)
    taps = 7
    acc = np.zeros_like(base)
    for i in range(taps):
        acc += np.roll(base, int(round((i / (taps - 1) - 0.5) * amt)), axis=1)
    out = acc / taps
    out += np.float32(18.0 * (amt / 70.0))
    return np.clip(out, 0, 255)


def render(fn, a, b, out):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16",
                          "-pix_fmt", "yuv420p", "-r", str(FPS), str(out)],
                         stdin=subprocess.PIPE)
    for f in range(N):
        k = ease(f / (N - 1))
        fr = fn(a, b, k)
        # the single normalisation point of the whole program
        p.stdin.write(np.ascontiguousarray(fr, dtype=np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    print(f"  {out.name}")


def main():
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    import pathlib
    a_path, b_path, outdir = map(pathlib.Path, sys.argv[1:])
    outdir.mkdir(parents=True, exist_ok=True)
    a, b = grab(a_path, last=True), grab(b_path, last=False)
    render(bloom, a, b, outdir / "transition-A-gold-bloom.mp4")
    render(wipe,  a, b, outdir / "transition-B-light-wipe.mp4")
    render(whip,  a, b, outdir / "transition-C-whip-bridge.mp4")


if __name__ == "__main__":
    main()