"""Reconstruct a watermarked patch of sky, frame by frame.

`delogo` interpolates from the region's own border and leaves visible bands on
a smooth gradient; a box blur leaves corners. What works on a featureless sky
is rebuilding it: sample the row above and the row below the mark, interpolate
column by column, then add grain so the patch matches its surroundings.

    python tools/watermark_repair.py in.mp4 out.mp4 1060 610 180 74
"""

import subprocess
import sys

import numpy as np


def read_frames(path):
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                           "-show_entries", "stream=width,height,r_frame_rate",
                           "-of", "csv=p=0", path], capture_output=True, text=True)
    w, h, rate = info.stdout.strip().split(",")[:3]
    w, h = int(w), int(h)

    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    size = w * h * 3
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        yield np.frombuffer(buf, dtype=np.uint8).reshape(h, w, 3).copy()
    p.stdout.close()
    p.wait()
    return w, h, rate


def repair(frame, box, rng=None, grain=1.6, feather=6):
    """box = (x, y, w, h) in pixels."""
    x, y, bw, bh = box
    h, w, _ = frame.shape
    top = frame[max(0, y - 2)]
    bottom = frame[min(h - 1, y + bh + 1)]

    out = frame.copy()
    for j in range(bh):
        t = (j + 1) / (bh + 1)
        out[y + j, x:x + bw] = (top[x:x + bw] * (1 - t) + bottom[x:x + bw] * t).astype(np.uint8)

    if grain:
        rng = rng or np.random.default_rng(7)
        patch = out[y:y + bh, x:x + bw].astype(np.float32)
        patch += rng.normal(0, grain, patch.shape).astype(np.float32)
        out[y:y + bh, x:x + bw] = np.clip(patch, 0, 255).astype(np.uint8)

    if feather:                                  # soften only the outer edge
        for k in range(feather):
            a = 1 - k / feather
            out[y + k, x:x + bw] = (out[y + k, x:x + bw] * (1 - a) + top[x:x + bw] * a).astype(np.uint8)
            out[y + bh - 1 - k, x:x + bw] = (out[y + bh - 1 - k, x:x + bw] * (1 - a) + bottom[x:x + bw] * a).astype(np.uint8)
    return out


def repair_video(src, dst, box):
    w = h = None
    for i, frame in enumerate(read_frames(src)):
        if w is None:
            h, w = frame.shape[:2]
            enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y",
                                    "-f", "rawvideo", "-pix_fmt", "rgb24",
                                    "-s", f"{w}x{h}", "-r", "24", "-i", "-",
                                    "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p",
                                    str(dst)], stdin=subprocess.PIPE)
        enc.stdin.write(np.ascontiguousarray(repair(frame, box), dtype=np.uint8).tobytes())
        print(f"\r  frame {i + 1}", end="")
    enc.stdin.close()
    enc.wait()
    print(f"\n  repaired -> {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 7:
        raise SystemExit(__doc__)
    repair_video(sys.argv[1], sys.argv[2], tuple(int(v) for v in sys.argv[3:7]))