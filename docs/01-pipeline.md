# The pipeline

**خط تولید**

Five stages. Each one reads files, writes files, and can be re-run alone. Nothing is hidden in a GUI state; nothing depends on a session that has ended.

**پنج مرحله. هر کدام فایل می‌خواند، فایل می‌نویسد، و به‌تنهایی قابل اجراست. هیچ‌چیز در وضعیت یک رابط گرافیکی پنهان نیست.**

```
  s1  split_vo      105.41 s WAV        ->  8 mono blocks + vo.json
  s2  timeline      blocks + scene table ->  timeline.json, 2494 frames
  s3  render        9 stills + 7 overlays ->  9 CFR segments
  s4  mix           8 blocks + bed + roar ->  audio master, -15 LUFS
  s5  concat_mux    9 segments + master  ->  the film
```

---

## English

### Stage 1 — splitting the take

The narration arrived as one 105.41-second WAV: eight paragraphs, read continuously, with the paragraph pauses left in. The split is not by text; it is by **silence**, then re-timed by hand-written gap lengths.

```python
# envelope at 10 ms resolution, speech gate at -38 dBFS
hop = int(0.01 * SR)
env = np.sqrt((x[:nf*hop].reshape(nf, hop) ** 2).mean(axis=1) + 1e-12)
sp  = 20 * np.log10(env + 1e-9) > -38.0

# merge phrases separated by < 0.28 s; drop anything shorter than 0.10 s
# split into blocks where the gap exceeds 2.5 s  ->  exactly 8 blocks
```

Each block is then rebuilt from its phrases with a **shorter internal pause** than the original — 0.34 to 0.55 s, per block — and 25 ms of head/tail padding. This removes the dead air a TTS model inserts between sentences without touching the words, and without time-stretching.

Result: 105.41 s of source becomes 71.14 s of speech in 8 blocks. A 34-second saving with zero pitch artefacts.

### Stage 2 — the timeline is frames

Seconds are a display unit. The plan is an integer count of frames, and every scene duration is computed as `lead + vo_frames + tail`:

```python
LEAD = {1: 1.55, 2: 0.25, 3: 0.30, 4: 0.35, 5: 0.30, 6: 0.30, 7: 0.30, 8: 0.55}
TAIL = {1: 0.90, 2: 1.10, 3: 1.00, 4: 1.90, 5: 1.00, 6: 1.00, 7: 1.00, 8: 2.50}
# scene frames = ceil((lead + vo_duration + tail) * 30)

scenes   = [232, 202, 263, 178, 713, 211, 220, 210, 265]
assert sum(scenes) == 2494
```

Note that scene 3 is 263 frames because the clip was retimed to that length, and scene 4 is 713 frames because its narration is 22.88 s long — the timeline is not a rhythm imposed on the voice, it is derived from it.

`docs/timeline.json` is the output of this stage: scene starts, durations, VO offsets, and the absolute time of every overlay layer.

### Stage 3 — rendering frames, not filters

The renderer is deliberately boring: for each frame, crop a box from the source, resize it to 1920×1080, composite the layers that are live at that time, write 6 223 200 bytes into a pipe.

```python
def frame_at(im, z, cx, cy):
    bw, bh = im.width / z, im.height / z
    x0 = min(max(cx * im.width  - bw / 2, 0), im.width  - bw)
    y0 = min(max(cy * im.height - bh / 2, 0), im.height - bh)
    return im.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + bw, y0 + bh))

# ffmpeg is only an encoder here - rawvideo in, H.264 out
p = subprocess.Popen(["ffmpeg", "-f", "rawvideo", "-pix_fmt", "rgb24",
                      "-s", "1920x1080", "-r", "30", "-i", "-",
                      "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                      "-pix_fmt", "yuv420p", "-r", "30", out], stdin=subprocess.PIPE)
```

Three consequences worth naming:

- **Sub-pixel, because floats.** `box=` takes floats; the zoom is a smoothstep from `z0` to `z1`, so a 1.03 → 1.08 push across 232 frames never lands on the same integer crop twice. This is the entire fix for "shaky".
- **Layers are PNGs with alpha.** A card fades in by multiplying its alpha channel per frame — 1.15 s, smoothstepped — and slides 14 px on the same curve when it needs to feel attached to the voice.
- **The encoder is not the editor.** No `zoompan`, no `overlay` filter with expressions, no filter graph longer than a single encode. Every decision that involves time is made in Python, where it can be read.

The only exception is the transition at the head of the phoenix scene, which needs a horizontal smear: 7 taps, 70 px maximum, weighted average, plus a warm bloom at the peak. See `pipeline/tools/transitions.py`.

### Stage 4 — mixing by measurement

Two buses, one duck:

```python
# voice: static gain to -16 LUFS per block, highpass 85 Hz, delayed to its offset
f"[{i}:a]aresample=48000,highpass=f=85,volume={gains[i]}dB,adelay={ms}:all=1,apad[a{i}]"
# bed: -24 LUFS, 40 Hz highpass, sidechained off the voice bus
f"[bed][voSC]sidechaincompress=threshold=0.09:ratio=3.5:attack=45:release=750:makeup=1"
# clip roar: envelope BEFORE the delay, always
f"[9:a]volume=volume='{ROAR_ENV}':eval=frame,adelay={ms}:all=1[roar]"
```

Per-block gains are computed, not chosen: each block is measured with `loudnorm=print_format=json`, and the gain is `-16 − measured`, clamped to ±14 dB. In this film they ranged from +0.3 to +5.3 dB (measured: −16.27 to −21.30 LUFS), which is why the quiet closing line does not disappear.

The final limiter is set to `limit=0.94` with `level=false` so it cannot silently re-normalise the mix after the loudness target has been hit.

### Stage 5 — concatenation and mux

The concat demuxer is trusted only after every segment has been proven CFR:

```bash
ffmpeg -i s2.mp4 -vf fps=30 -frames:v 263 -r 30 s2_cfr.mp4   # repair, not taste
printf "file '%s'\n" seg/*.mp4 > concat.txt                  # written by Python, UTF-8, no BOM
ffmpeg -f concat -safe 0 -i concat.txt -c copy base.mp4
ffmpeg -i base.mp4 -i audio_master.wav -c:v copy -c:a aac -b:a 192k \
       -ar 48000 -ac 2 -movflags +faststart out.mp4
```

Then two verifications, both cheap, both non-negotiable:

```bash
ffprobe -v error -count_frames -select_streams v:0 \
        -show_entries stream=nb_read_frames,duration -of csv=p=0 out.mp4
# 2494,83.133333

ffmpeg -i out.mp4 -af loudnorm=print_format=json -f null - 2>&1 | grep input_i
# -15.0
```

### The numbers, in one place

| Stage | In | Out | Time |
|---|---|---|---|
| s1 split | 105.41 s WAV, 24 kHz mono | 8 blocks, 71.14 s | seconds |
| s2 timeline | 8 durations | 2494 frames / 83.133 s | instant |
| s3 render | 9 stills, 7 cards | 9 segments, CRF 16 | ~12 min |
| s4 mix | 8 blocks, bed, roar | 48 kHz stereo, −15 LUFS | ~20 s |
| s5 concat | 9 segments + master | 63.8 MB master | ~40 s |

---

## فارسی، در یک نگاه

**مرحله ۱ — شکستن تیک.** روایت یک فایل ۱۰۵٫۴۱ ثانیه‌ای بود. تقسیم بر اساس متن نیست، بر اساس **سکوت** است: پوش صدا با دقت ۱۰ میلی‌ثانیه، آستانه‌ی گفتار ‎−۳۸ دسی‌بل، شکستن در فاصله‌های بیش از ۲٫۵ ثانیه ← دقیقاً هشت بلوک. بعد هر بلوک از عبارت‌هایش بازساخته می‌شود، با مکث‌های داخلی کوتاه‌تر (۰٫۳۴ تا ۰٫۵۵ ثانیه) و ۲۵ میلی‌ثانیه حاشیه. نتیجه: ۱۰۵٫۴۱ ثانیه به ۷۱٫۱۴ ثانیه می‌رسد؛ ۳۴ ثانیه صرفه‌جویی، بدون کشیدگی زمان و بدون تغییر زیر و بمی.

**مرحله ۲ — تایم‌لاین، فریم است.** ثانیه واحد نمایش است. مدت هر صحنه از `lead + vo + tail` به فریم حساب می‌شود و جمعشان باید دقیقاً ۲۴۹۴ باشد. خروجی این مرحله `docs/timeline.json` است.

**مرحله ۳ — رندر فریم، نه فیلتر.** برای هر فریم، یک کادر از تصویر منبع با مختصات اعشاری بریده و به ۱۹۲۰×۱۰۸۰ رسانده می‌شود؛ ffmpeg فقط انکودر است. دلیلش سه چیز است: زومِ زیرپیکسلی (رفع کامل لرزش)، لایه‌های PNG با آلفای هر فریم، و این‌که هر تصمیمِ زمان‌دار در پایتون گرفته می‌شود، جایی که می‌شود خواندش.

**مرحله ۴ — میکس با اندازه‌گیری.** هر بلوک گفتار با `loudnorm` اندازه‌گیری و بابهرهٔ ثابت به ‎−۱۶ LUFS می‌رسد؛ بستر موسیقی روی ‎−۲۴ LUFS قفل است و با سایدچین ۳٫۵:۱ (حمله ۴۵ میلی‌ثانیه، رهاشدن ۷۵۰) زیر گفتار می‌نشیند. پوشِ غرشِ کلیپ هم **پیش از** `adelay` اعمال می‌شود، نه بعدش.

**مرحله ۵ — الحاق و مالتی‌پلکس.** هر سگمنت پیش از الحاق به CFR واقعی تبدیل می‌شود؛ فهرست الحاق را پایتون با UTF-8 و بدون BOM می‌نویسد؛ و در پایان دو بررسی ارزان اما غیرقابل‌مذاکره: تعداد فریم‌ها و بلندی صدا.
