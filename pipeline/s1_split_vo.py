"""Stage 1 - split the single voice take into 8 blocks.

Reads  : assets/audio/vo-full-take-105s.wav   (one continuous read)
Writes : build/vo/b01.wav ... b08.wav, build/vo/vo.json

The split is by silence, not by text. Paragraph pauses (2.5 s+) separate the
blocks; within a block, phrase gaps are shortened to config.PAUSE so the read
tightens without any time-stretching. Speech only -- pitch is untouched.
"""

import json
import wave

import numpy as np

import config as C


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        raw = w.readframes(n)
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


def speech_runs(x, sr, threshold_db=-38.0):
    """Return [(start_s, end_s)] of speech, merging micro-gaps."""
    hop = int(0.01 * sr)
    nf = len(x) // hop
    env = np.sqrt((x[: nf * hop].reshape(nf, hop) ** 2).mean(axis=1) + 1e-12)
    mask = 20 * np.log10(env + 1e-9) > threshold_db

    edges = np.flatnonzero(np.diff(np.r_[0, mask.astype(np.int8), 0]))
    runs = [(edges[i], edges[i + 1]) for i in range(0, len(edges), 2)]

    merged = []
    for a, b in runs:
        if merged and (a - merged[-1][1]) * 0.01 < 0.28:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    return [(a * 0.01, b * 0.01) for a, b in merged if (b - a) * 0.01 > 0.10]


def fade(seg, sr, fin=0.008, fout=0.012):
    seg = seg.copy()
    a, b = int(fin * sr), int(fout * sr)
    if a > 1:
        seg[:a] *= np.linspace(0, 1, a) ** 1.5
    if b > 1:
        seg[-b:] *= np.linspace(1, 0, b) ** 1.5
    return seg


def write_wav(path, x, sr):
    with wave.open(str(path), "wb") as o:
        o.setnchannels(1)
        o.setsampwidth(2)
        o.setframerate(sr)
        o.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    x, sr = read_wav(C.VO_TAKE)
    print(f"source: {len(x) / sr:.2f} s @ {sr} Hz")

    runs = speech_runs(x, sr)

    # group phrases into blocks at gaps longer than 2.5 s
    blocks, cur = [], [runs[0]]
    for prev, nxt in zip(runs, runs[1:]):
        if nxt[0] - prev[1] > 2.5:
            blocks.append(cur)
            cur = [nxt]
        else:
            cur.append(nxt)
    blocks.append(cur)

    if len(blocks) != len(C.PAUSE):
        raise SystemExit(
            f"expected {len(C.PAUSE)} blocks, found {len(blocks)} "
            f"({[len(b) for b in blocks]}) - check the silence threshold"
        )

    C.VO_DIR.mkdir(parents=True, exist_ok=True)
    PAD = 0.025
    meta = []

    for i, blk in enumerate(blocks):
        parts = []
        for j, (a, b) in enumerate(blk):
            if j:
                parts.append(np.zeros(int(C.PAUSE[i] * sr), dtype=np.float32))
            lo = max(0, int((a - PAD) * sr))
            hi = min(len(x), int((b + PAD) * sr))
            parts.append(fade(x[lo:hi], sr))
        seg = np.concatenate(parts)
        out = C.VO_DIR / f"b{i + 1:02d}.wav"
        write_wav(out, seg, sr)
        meta.append(dict(n=i + 1, file=str(out.relative_to(C.ROOT)),
                         start=round(blk[0][0], 3), duration=round(len(seg) / sr, 3)))
        print(f"  b{i + 1:02d}  {blk[0][0]:7.2f} -> {blk[-1][1]:7.2f}  "
              f"{len(blk)} phrases  {len(seg) / sr:6.3f} s")

    total = sum(m["duration"] for m in meta)
    (C.VO_DIR / "vo.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(f"speech: {total:.2f} s  (was {len(x) / sr:.2f} s, saved {len(x) / sr - total:.2f} s)")


if __name__ == "__main__":
    main()