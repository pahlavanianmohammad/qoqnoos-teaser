# Reproduce it

**بازسازی**

Everything you need is in this repository except two things: a Python environment and an ffmpeg build.

**هر چیزی که لازم دارید در این مخزن هست، به‌جز دو چیز: یک محیط پایتون و یک نسخه‌ی ffmpeg.**

---

## English

### 1. Install

```bash
ffmpeg -version            # needs libx264; gyan.dev builds on Windows are fine
python -m venv .venv
. .venv/Scripts/activate   # Windows;  source .venv/bin/activate elsewhere
pip install -r pipeline/requirements.txt
```

### 2. Build the voice blocks

```bash
python pipeline/s1_split_vo.py
```

Expected shape of the output — eight blocks, with the speech total well under the source length:

```
source: 105.41 s @ 24000 Hz
  b01  <start> -> <end>   <n> phrases  12.060 s
  ...
speech: 71.14 s  (was 105.41 s, saved 34.27 s)
```

If the block count is not 8, the silence threshold is wrong for your take. Look at `speech_runs(threshold_db=-38)` in `pipeline/s1_split_vo.py`; a noisier recording needs −34, a very clean one −42.

### 3. Build the timeline

```bash
python pipeline/s2_timeline.py
```

This is the gate. It writes `data/timeline.json` and refuses to continue unless the scenes sum to exactly **2494 frames**. If it reports a drift, that number is your problem, not the code's — read `failures.md#1` before changing anything.

### 4. Build the phoenix segment, then render

```bash
python pipeline/tools/phoenix_scene.py     # 5 s clip -> 263-frame CFR segment
python pipeline/s3_render.py               # 8 still scenes, frame by frame
```

`s3_render.py` takes roughly 12 minutes at `-preset medium` on a modern laptop: 2231 frames go through Pillow, one at a time, and each one is a bicubic resize of a 2752×1536 source.

> **About the watermark.** The clip in `assets/video/` is the repaired version's source, with the generator mark at `(1060, 610, 180, 74)` in 1280×720. If you want to see the repair work:
> `python pipeline/tools/phoenix_scene.py --watermark 1060 610 180 74`
> It reads the original clip, rebuilds the sky patch, then retimes. Costs about a minute.

### 5. Mix

```bash
python pipeline/s4_mix.py            # -> build/audio/master.wav
python pipeline/s4_mix.py --stem     # -> the ducked bed alone, for verification
```

The mix prints every per-block gain it computed. If one block needs more than ±6 dB, the take is uneven — re-generate the voice rather than fixing it here.

### 6. Concatenate, mux, verify

```bash
python pipeline/s5_concat_mux.py
```

Expected:

```
  s1a   232/232  fr  30/1
  ...
  renders/qoqnoos-teaser.mp4  2494 frames  83.133 s
  matches the plan
```

If `s5` re-encodes a segment, that is the drift bug being caught before it spreads. Do not "fix" it by skipping the check.

### 7. Check what you made

```bash
# frames and rate
ffprobe -v error -count_frames -select_streams v:0 \
        -show_entries stream=nb_read_frames,r_frame_rate -of csv=p=0 \
        renders/qoqnoos-teaser.mp4

# loudness and true peak
ffmpeg -hide_banner -i renders/qoqnoos-teaser.mp4 -af loudnorm=print_format=json \
       -f null - 2>&1 | grep input_

# one still at every cut - the only QC that has ever caught anything
ffmpeg -ss 14.43 -i renders/qoqnoos-teaser.mp4 -frames:v 1 cut-01.jpg
```

### 8. Known differences from the shipped master

- **True peak.** This pipeline has a 0.94 sample-peak limiter; the shipped master measures +0.27 dBTP after AAC. For a broadcast-clean file, change `alimiter=limit=0.94` to `0.79` in `s4_mix.py`.
- **Logo position.** 96 px tall at `(52, H−140)` here; the original was 108 px at `(48, H−108)`.
- **The end card.** Rendered from the finished `assets/poster/endcard-1920x1080.png`. The type is not re-set by this pipeline.
- **The music bed.** `assets/audio/music-bed.mp3` is royalty-free and licensed by the organiser for this film, so it ships with the repository. It carries its own licence, not this repository's MIT/CC terms — if you reuse it elsewhere, the track's terms apply again. The record is in `assets/audio/MUSIC-LICENCE.md`.
- **The web page.** `index.html` at the repository root is the GitHub Pages version of this README, in Persian and English. It references `renders/`, `gallery/`, `docs/` and `assets/` by relative path, so it must stay at the root when you publish.

### What is deliberately not automatable

The cut points. They come from where the narrator breathes, and in this build they were adjusted by hand, by ear, block by block. `data/timeline.json` records the result, not the reasoning. If you re-record the voice, expect to re-do step 3's numbers by listening — the code will only tell you when the total is wrong.

---

## فارسی، در یک نگاه

**نصب.** ffmpeg با libx264، پایتون ۳٫۱۰ به بالا، و `pip install -r pipeline/requirements.txt`.

**اجرا، به ترتیب:**
۱. `s1_split_vo.py` — تیک ۱۰۵ ثانیه‌ای به هشت بلوک. اگر تعداد بلوک‌ها ۸ نشد، آستانه‌ی سکوت برای ضبط شما مناسب نیست (`threshold_db`).
۲. `s2_timeline.py` — دروازه‌ی پروژه. تا جمع صحنه‌ها دقیقاً ۲۴۹۴ فریم نشود، ادامه نمی‌دهد.
۳. `tools/phoenix_scene.py` و بعد `s3_render.py` — حدود ۱۲ دقیقه رندر، فریم‌به‌فریم.
۴. `s4_mix.py` — بهره‌ی هر بلوک را چاپ می‌کند؛ اگر بلوکی بیش از ±۶ دسی‌بل خواست، صدا را دوباره بسازید.
۵. `s5_concat_mux.py` — هر سگمنت را با `nb_read_frames` بررسی می‌کند، بعد الحاق و مالتی‌پلکس، بعد تأیید فایل نهایی.

**بازرسی.** تعداد فریم، بلندی صدا، و گرفتن یک فریم در هر برش. همین سه چیز کافی است؛ تماشای ویدیو همه‌چیز را می‌بخشد.

**تفاوت‌های شناخته‌شده با مستر منتشرشده:** اوج واقعی ‎+۰٫۲۷ dBTP (برای نسخه‌ی پخش حرفه‌ای، لیمیتر را روی ۰٫۷۹ بگذارید)، جای لوگو ۴ پیکسل، و کارت پایانی که از PNG نهایی رندر می‌شود. موسیقی متن رویالتی‌فری است و مجوزش را برگزارکننده برای همین فیلم دارد؛ برای استفاده در پروژه‌ای دیگر، شرایط خودِ قطعه دوباره اعمال می‌شود.
