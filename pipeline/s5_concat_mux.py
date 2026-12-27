"""Stage 5 - prove every segment, concatenate, mux, then verify the file.

Reads  : build/segments/*.mp4, build/audio/master.wav, data/timeline.json
Writes : renders/qoqnoos-teaser.mp4

The concat demuxer trusts container duration, and container duration lies.
So each segment is checked with nb_read_frames first; anything that disagrees
is re-encoded to true CFR before it is allowed into the list.
"""

import json
import subprocess

import config as C


def probe_frames(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-count_frames",
                        "-select_streams", "v:0",
                        "-show_entries", "stream=nb_read_frames,avg_frame_rate",
                        "-of", "default=nw=1", str(path)],
                       capture_output=True, text=True)
    vals = dict(line.split("=") for line in p.stdout.strip().splitlines())
    return int(vals["nb_read_frames"]), vals["avg_frame_rate"]


def force_cfr(path, frames):
    tmp = path.with_name(path.stem + "_cfr.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path),
                    "-vf", "fps=30", "-frames:v", str(frames), "-r", "30",
                    "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    "-pix_fmt", "yuv420p", str(tmp)], check=True)
    tmp.replace(path)
    print(f"  re-encoded {path.name} to CFR ({frames} frames)")


def main():
    tl = json.loads((C.DATA / "timeline.json").read_text(encoding="utf-8"))
    expected = {s["id"]: s["frames"] for s in tl["scenes"]}

    paths = []
    for sid, want in expected.items():
        path = C.SEG_DIR / f"{sid}.mp4"
        if not path.exists():
            raise SystemExit(f"missing segment {path}")
        got, rate = probe_frames(path)
        if got != want or rate != "30/1":
            force_cfr(path, want)
            got, rate = probe_frames(path)
            assert got == want, (sid, got, want)
        print(f"  {sid:>4}  {got:4d}/{want:<4d} fr  {rate}")
        paths.append(path)

    total = sum(expected.values())
    if total != C.TOTAL_FRAMES:
        raise SystemExit(f"segment total {total} != {C.TOTAL_FRAMES}")

    listing = C.BUILD / "concat.txt"
    # written by Python, UTF-8, LF: a shell redirect adds a BOM and the
    # demuxer then reads the first keyword as '\ufefffile'
    with open(listing, "w", encoding="utf-8", newline="\n") as fh:
        for p in paths:
            fh.write("file '%s'\n" % p.as_posix())

    base = C.BUILD / "base.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
                    "-i", str(listing), "-c", "copy", str(base)], check=True)

    C.RENDERS.mkdir(parents=True, exist_ok=True)
    out = C.RENDERS / "qoqnoos-teaser.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(base),
                    "-i", str(C.AUDIO_DIR / "master.wav"),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", str(C.SAMPLE_RATE), "-ac", "2",
                    "-movflags", "+faststart", str(out)], check=True)

    got, _ = probe_frames(out)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                                "format=duration", "-of", "csv=p=0", str(out)],
                               capture_output=True, text=True).stdout.strip())
    print(f"\n  {out.relative_to(C.ROOT)}  {got} frames  {dur:.3f} s")
    if got != C.TOTAL_FRAMES or abs(dur - C.TOTAL_SECONDS) > 0.01:
        raise SystemExit("final file does not match the plan - do not ship it")
    print("  matches the plan")


if __name__ == "__main__":
    main()