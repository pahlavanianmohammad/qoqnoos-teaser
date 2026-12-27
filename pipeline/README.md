# pipeline/

**کد ساخت**

Five stages, one config, no absolute paths. Run them in order; each one is
idempotent and can be re-run alone.

```
s1_split_vo.py   105 s take -> 8 blocks        build/vo/
s2_timeline.py   blocks -> frame plan          data/timeline.json
s3_render.py     stills + cards -> segments    build/segments/
s4_mix.py        blocks + bed -> master        build/audio/master.wav
s5_concat_mux.py segments + master -> film     renders/qoqnoos-teaser.mp4
```

Tools that are not on the critical path:

```
tools/phoenix_scene.py    clip -> 263-frame CFR segment (retime + optional watermark repair)
tools/watermark_repair.py rebuild a patch of sky, frame by frame
tools/transitions.py      the three candidates, A / B / C
```

## Requirements

- **ffmpeg** with libx264, on `PATH`. Windows builds from gyan.dev are fine.
- **Python 3.10+**, `pip install -r requirements.txt`
- A Persian-capable font is **not** needed to run this build: the overlay
  cards are committed as PNGs. It is only needed if you re-typeset them.
  The originals were set in **Noto Naskh Arabic** (Bold for the name,
  Regular for the body), which ships with Windows.

## What to check when a run looks wrong

1. `data/timeline.json` — does `total_frames` equal 2494?
2. `ffprobe -count_frames` on each segment — `nb_read_frames`, not `duration`.
3. One still frame at each cut — the moving picture forgives everything.

## Known deviations from the shipped master

- The shipped master measures **−15.29 LUFS / +0.27 dBTP**. This code targets
  −15 LUFS with a 0.94 sample-peak ceiling; the true peak still overshoots
  after AAC. Lower `alimiter` to 0.79 if you need a broadcast-clean master.
- `s3_render.py` places the logo at `(52, H-140)` at 96 px tall; the original
  build used `(48, H-108)`. The difference is four pixels and one reflow.
- The end card is rendered from the finished `endcard-1920x1080.png`, so the
  type on it is not re-set by this pipeline. Re-typesetting lives in the
  poster rebuild, not here.