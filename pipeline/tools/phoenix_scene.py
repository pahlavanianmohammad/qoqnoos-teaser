"""Build scene 2: the 5-second phoenix clip -> a 263-frame CFR segment.

The clip is 121 frames at 24 fps (5.04 s). The scene is 263 frames at 30 fps
(8.77 s), so the clip is slowed by 1.74x. That retime is the one place in this
build where an interpolating filter is justified -- and the one place where the
0.133 s drift was born: `minterpolate` writes a variable-rate stream, and the
concat demuxer believes the container. So the segment is forced to CFR here,
before it ever reaches stage 5.

    python tools/phoenix_scene.py
    python tools/phoenix_scene.py --watermark 1060 610 180 74

The watermark box is in the clip's own 1280x720 coordinates.
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import config as C                      # noqa: E402
from tools.watermark_repair import repair_video   # noqa: E402

TARGET_FRAMES = 263
RETIME = 1.74


def frames_of(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                          "-select_streams", "v:0",
                          "-show_entries", "stream=nb_read_frames,avg_frame_rate",
                          "-of", "default=nw=1", str(path)],
                         capture_output=True, text=True).stdout
    return dict(line.split("=") for line in out.strip().splitlines())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--watermark", nargs=4, type=int, metavar=("X", "Y", "W", "H"))
    args = ap.parse_args()

    C.SEG_DIR.mkdir(parents=True, exist_ok=True)
    C.BUILD.mkdir(parents=True, exist_ok=True)
    src = C.CLIP

    if args.watermark:
        clean = C.BUILD / "clip_clean.mp4"
        repair_video(src, clean, tuple(args.watermark))
        src = clean

    out = C.SEG_DIR / "s2_cfr.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src),
                    "-vf", f"setpts={RETIME}*PTS,"
                           "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,"
                           "fps=30",
                    "-frames:v", str(TARGET_FRAMES), "-r", "30",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    "-pix_fmt", "yuv420p", str(out)], check=True)

    got = frames_of(out)
    if int(got["nb_read_frames"]) != TARGET_FRAMES or got["avg_frame_rate"] != "30/1":
        # the exact repair from failures.md#1 -- time encoded in two places
        tmp = C.SEG_DIR / "s2_fix.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out),
                        "-vf", "fps=30", "-frames:v", str(TARGET_FRAMES), "-r", "30",
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", str(tmp)],
                       check=True)
        tmp.replace(out)
        got = frames_of(out)

    print(f"  s2  {got['nb_read_frames']} frames  {got['avg_frame_rate']}  "
          f"-> {out.relative_to(C.ROOT)}")
    assert int(got["nb_read_frames"]) == TARGET_FRAMES, got


if __name__ == "__main__":
    main()