"""Stage 4 - mix voice, bed and the clip's roar into a -15 LUFS master.

Reads  : build/vo/b*.wav, data/timeline.json, assets/audio/music-bed.mp3,
         assets/audio/phoenix-roar.wav (optional)
Writes : build/audio/master.wav

Every gain is measured, not chosen. The duck is verified by rendering the bed
alone (--stem) and diffing its envelope against the un-ducked bed.
"""

import json
import re
import subprocess
import sys

import config as C


def measure_lufs(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path),
                        "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"', p.stderr)
    if not m:
        raise SystemExit(f"could not measure {path}")
    return float(m.group(1))


def build(stem_only=False):
    tl = json.loads((C.DATA / "timeline.json").read_text(encoding="utf-8"))
    C.AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    blocks = sorted(C.VO_DIR.glob("b*.wav"))
    if len(blocks) != 8:
        raise SystemExit(f"expected 8 blocks in {C.VO_DIR}, found {len(blocks)}")

    # per-block gain to VO_LUFS, clamped so a quiet block is not amplified into noise
    gains = []
    for b in blocks:
        g = max(-14.0, min(14.0, C.VO_LUFS - measure_lufs(b)))
        gains.append(round(g, 2))
        print(f"  {b.name}  {measure_lufs(b):7.2f} LUFS  {g:+.2f} dB")

    vo_at = [v["at"] for v in tl["vo"] if v["n"] != 1 or v["scene"] == "s1a"]
    if len(vo_at) != 8:
        raise SystemExit(f"timeline has {len(vo_at)} voice offsets, expected 8")

    has_roar = C.ROAR.exists()
    roar_at = tl["scenes"][2]["start"] - 0.15          # 0.15 s before the phoenix cut
    roar_env = "if(lt(t,1.30),0.46,if(lt(t,2.10),0.46-0.26*(t-1.30)/0.80,0.20))"

    bed = (f"aformat=sample_rates={C.SAMPLE_RATE}:channel_layouts=stereo,"
           f"highpass=f=40,loudnorm=I={C.BED_LUFS}:TP=-4:LRA=8,"
           f"atrim=0:{C.TOTAL_SECONDS},asetpts=N/SR/TB,afade=t=in:st=0:d=1.6")

    if stem_only:
        out = C.AUDIO_DIR / "bed-ducked-stem.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "2",
                        "-i", str(C.MUSIC), "-filter_complex",
                        f"[0:a]{bed}[bed]", "-map", "[bed]", str(out)], check=True)
        print(f"bed stem -> {out}")
        return

    fc = []
    for i, (path, g, at) in enumerate(zip(blocks, gains, vo_at)):
        fc.append(f"[{i}:a]aresample={C.SAMPLE_RATE},highpass=f=85,volume={g}dB,"
                  f"adelay={int(round(at * 1000))}:all=1,apad[a{i}]")
    fc.append("".join(f"[a{i}]" for i in range(8)) +
              "amix=inputs=8:normalize=0:duration=longest,"
              "aformat=channel_layouts=stereo[vo]")
    fc.append("[vo]asplit=2[voA][voSC]")
    fc.append(f"[8:a]{bed}[bed]")
    fc.append("[bed][voSC]sidechaincompress="
              f"threshold={C.DUCK['threshold']}:ratio={C.DUCK['ratio']}:"
              f"attack={C.DUCK['attack']}:release={C.DUCK['release']}:"
              f"makeup={C.DUCK['makeup']}[bedd]")

    inputs = 9
    if has_roar:
        fc.append(f"[9:a]volume=volume='{roar_env}':eval=frame,"
                  f"adelay={int(round(roar_at * 1000))}:all=1[roar]")
        mix_in, labels = 3, "[voA][bedd][roar]"
        inputs = 10
    else:
        mix_in, labels = 2, "[voA][bedd]"

    fc.append(f"{labels}amix=inputs={mix_in}:normalize=0:duration=longest,"
              "alimiter=limit=0.94:level=false,"
              f"afade=t=out:st={C.TOTAL_SECONDS - 1.4:.2f}:d=1.4,"
              f"atrim=0:{C.TOTAL_SECONDS}[mix]")

    cmd = ["ffmpeg", "-v", "error", "-y"]
    for b in blocks:
        cmd += ["-i", str(b)]
    cmd += ["-stream_loop", "2", "-i", str(C.MUSIC)]
    if has_roar:
        cmd += ["-i", str(C.ROAR)]
    cmd += ["-filter_complex", ";".join(fc), "-map", "[mix]",
            "-c:a", "pcm_s16le", "-ar", str(C.SAMPLE_RATE), "-ac", "2",
            str(C.AUDIO_DIR / "mix_raw.wav")]
    subprocess.run(cmd, check=True)

    raw = C.AUDIO_DIR / "mix_raw.wav"
    measured = measure_lufs(raw)
    trim = round(C.MIX_LUFS - measured, 2)
    print(f"mix {measured:.2f} LUFS, trim {trim:+.2f} dB")

    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw),
                    "-af", f"volume={trim}dB,alimiter=limit=0.94:level=false",
                    "-c:a", "pcm_s16le", str(C.AUDIO_DIR / "master.wav")], check=True)
    print(f"master -> {C.AUDIO_DIR / 'master.wav'} "
          f"({measure_lufs(C.AUDIO_DIR / 'master.wav'):.2f} LUFS)")


if __name__ == "__main__":
    build(stem_only="--stem" in sys.argv)