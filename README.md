# Agentic AI Video Mastering — the Qoqnoos teaser

**How I made an 83-second event film without a camera, an editor, or a timeline — and wrote down every step, every choice, and every mistake.**

**چطور یک فیلم ۸۳ ثانیه‌ای ساختم؛ بدون دوربین، بدون تدوینگر، بدون تایم‌لاین — و هر قدم، هر انتخاب و هر اشتباهش را نوشتم.**

A field notebook by **Mohammad Pahlavanian** · Built with **QwenWork** · [English](#english) · [فارسی](#فارسی)

[وبسایت من ↗](https://pahlavanianmohammad.gt.tc) · [Website ↗](https://pahlavanianmohammad.gt.tc)

[جعبه‌ابزارهای ققنوس ↗](https://github.com/pahlavanianmohammad/qoqnoos-toolkits) — سه بسته‌ی آموزشی برای رویداد · [Qoqnoos Toolkits ↗](https://github.com/pahlavanianmohammad/qoqnoos-toolkits) — three teaching toolkits for the event

![The opening card](gallery/01-title.jpg)

---

## English

### Start where you are

- **Just want to watch it?** → [`renders/qoqnoos-teaser-83s.mp4`](renders/qoqnoos-teaser-83s.mp4) (83 seconds, 720p, 9 MB).
- **Prefer a normal web page?** → [Aparat](https://aparat.com/v/nez1sa0) (Persian) · [LinkedIn](https://lnkd.in/p/dFyDq6Ar) (English).
- **Curious how it was done, but not technical?** → read [`docs/00-start-here.md`](docs/00-start-here.md). No jargon, no terminal, just the story and the decisions.
- **Want to build one yourself?** → fork this repo and follow [`docs/06-reproduce.md`](docs/06-reproduce.md). Five scripts, one `make`.

That is the whole idea: one place where a beginner can understand *what happened*, and a professional can *run it again*.

### What this is

Qoqnoos (ققنوس, "phoenix") is a national AI content-creation event in Semnan Province. It needed a one-minute teaser. There was no footage, no editor, no motion-graphics suite, and no budget for any of them.

What existed was a poster, a brief, and a conversation with an AI agent.

I directed it in plain Persian and English. QwenWork — Alibaba's agentic app — wrote the renderer, measured the audio, caught its own bugs, and documented the result. Not once did I touch a keyframe, a timecode, or a filter string.

| | |
|---|---|
| Runtime | 83.13 s — 2494 frames |
| Picture | 1920×1080, 30 fps |
| Sound | −15 LUFS, one synthetic narration take |
| Scenes | 9, built from 9 stills and one 5-second clip |
| Typographic cards | 7, typeset in Persian and composited as PNG layers |
| Hands on the timeline | **0** |
| Documented failures | **13**, each with its fix |

### The method, in seven plain steps

1. **Write the film as words first.** Eight paragraphs of narration, read aloud, cut where the voice breathes.
2. **Make the images.** Nine stills, each described as a *scene* — light, horizon, and a quiet place for the text to sit.
3. **Move the images.** A slow push or pull, computed in Python so it stays smooth. No slideshow, no shaking.
4. **Put the words on screen.** Persian cards, full-frame, fading in on the syllable that names them.
5. **Make the sound.** One voice take, split at silence, a music bed that steps back politely under the narrator.
6. **Cut to the frame.** 83.13 seconds, not 83. Verify the count.
7. **Look at one still frame at every cut.** The moving picture forgives everything; a still frame does not.

### The two things people ask about

**"Did the AI do it all?"** No — and that is the interesting part. It did the work; I made the judgements. When the stills looked shaky, I said so in one sentence; the agent found `zoompan`'s rounding and replaced it. When a scene was wrong, I said "drop the derricks". The leverage was language, not code.

**"How much did it cost?"** For this much output, remarkably little. The run was frugal with tokens — cheaper than models I had used for far smaller jobs — and it paid for itself in time rather than money.

### What is in here

```
docs/00-start-here.md      the story, for someone who has never opened a terminal
docs/01-pipeline.md        the five stages, with the code
docs/02-audio.md           the voice, the bed, and the ducking numbers
docs/03-visual-language.md type, colour, movement, and why the logo is white
docs/04-decisions.md       eight forks in the road, and the road not taken
docs/10-prompts.md         every prompt: images, video, narration, and the corrections
docs/11-qwen.md            the Qwen family, QwenWork, and why this was possible
docs/failures.md           thirteen failures, each with its fix  (فارسی: failures.fa.md)
docs/05-toolchain.md       what each model actually did
docs/06-reproduce.md       rebuild it from this folder
docs/07-glossary.md        Persian ↔ English, for the words that do not translate
docs/08-publish.md         the repository-publishing checklist
docs/09-skills.md          the skills the agent proposed, and how to judge them
launch/                    how this went to GitHub, Telegram, and Aparat
launch/04-status.md        what is live right now, and what is still open
pipeline/                  the build scripts, relative-path and re-runnable
assets/                    audio, stills, overlays, brand, poster, the clip, prompts
skills/                    one skill the agent proposed — and wrote
index.html                 the same story as a web page, in Persian and English
```

### The honest part

[`docs/failures.md`](docs/failures.md) is the reason this repository exists. Thirteen things broke; four shapes: time encoded in two places, transparency composited twice, taste standing in for measurement, and trusting an input that lied.

The failures cost hours. The record of them saves someone else those hours — which is the only reason to publish a making-of at all.

### About Qwen and QwenWork

Qwen is Alibaba's model family: open-weight models across many sizes, competing seriously with the closed ones, free to use in the Qwen app and in AI Studio-style playgrounds. QwenWork is the agentic app built on top — files, data, connectors, scheduled work, a real computer it can use.

This film is what that looks like when you point it at a creative problem instead of a spreadsheet. The longer story, with sources: [`docs/11-qwen.md`](docs/11-qwen.md).

### Credits

Direction, script, and every judgement call: **Mohammad Pahlavanian**. Execution, code, documentation: **QwenWork** (model: deepseek‑v4.1‑flash). Voice: **Google Gemini 3.8 Flash TTS** in AI Studio. Images and the clip: generated. Event and artwork: Jihad Daneshgahi Semnan Province and Semnan University Science and Technology Park.

### License

Code — MIT. Text — CC BY 4.0. Images, voice, poster, brand — the owners' rights reserved; the music bed is royalty-free and cleared for this film. Details in [`LICENSE.md`](LICENSE.md).

---

## فارسی

### از هر جا که هستید شروع کنید

- **فقط می‌خواهید ببینید؟** → [`renders/qoqnoos-teaser-83s.mp4`](renders/qoqnoos-teaser-83s.mp4) — ۸۳ ثانیه.
- **صفحه‌ی معمولی‌تر می‌خواهید؟** → [آپارات](https://aparat.com/v/nez1sa0) (فارسی) · [لینکدین](https://lnkd.in/p/dFyDq6Ar) (انگلیسی).
- **کنجکاوید بدانید چطور ساخته شد، اما فنی نیستید؟** → [`docs/00-start-here.md`](docs/00-start-here.md). بدون اصطلاح تخصصی، بدون ترمینال؛ فقط ماجرا و تصمیم‌ها.
- **می‌خواهید خودتان یکی بسازید؟** → مخزن را فورک کنید و [`docs/06-reproduce.md`](docs/06-reproduce.md) را دنبال کنید.

ایده همین است: یک جا که تازه‌کار بفهمد *چه شد*، و حرفه‌ای بتواند *دوباره اجرا کند*.

### این چیست

«ققنوس» رویداد ملی تولید محتوا با هوش مصنوعی در استان سمنان است. یک تیزر یک‌دقیقه‌ای می‌خواست. هیچ تصویری نبود، تدوینگری نبود، نرم‌افزار موشن‌گرافیکی نبود، و بودجه‌ای برای هیچ‌کدام.

آنچه بود: یک پوستر، یک بریف، و یک گفت‌وگو با یک عامل هوش مصنوعی.

من با فارسی و انگلیسی ساده کارگردانی کردم. QwenWork — اپلیکیشن عامل‌محور علی‌بابا — رندرکننده را نوشت، صدا را اندازه گرفت، باگ‌های خودش را پیدا کرد و نتیجه را مستند کرد. یک بار هم به کی‌فریم، تایم‌کد یا رشته‌ی فیلتر دست نزدم.

| | |
|---|---|
| مدت | ۸۳٫۱۳ ثانیه — ۲۴۹۴ فریم |
| تصویر | ۱۹۲۰×۱۰۸۰، ۳۰ فریم |
| صدا | ‎−۱۵ LUFS، یک تیک گفتار |
| صحنه | ۹ صحنه، از ۹ تصویر و یک کلیپ پنج‌ثانیه‌ای |
| کارت‌های تایپوگرافی | ۷ کارت فارسی، به‌صورت لایه‌های PNG |
| دستِ انسان روی تایم‌لاین | **صفر** |
| اشتباه‌های مستندشده | **۱۳**، هر کدام با راه‌حلش |

### روش، در هفت قدم ساده

۱. **اول فیلم را بنویس.** هشت پاراگراف روایت، بلند خوانده، بریده از جایی که صدا نفس می‌گیرد.
۲. **تصویرها را بساز.** نُه تصویر، هر کدام به‌عنوان یک *صحنه*: نور، افق، و جایی آرام برای متن.
۳. **تصویرها را حرکت بده.** زوم آرام، محاسبه‌شده در پایتون تا نرم بماند. نه اسلایدشو، نه لرزش.
۴. **کلمه‌ها را روی تصویر بگذار.** کارت‌های فارسی، تمام‌قاب، روشن‌شده روی همان هجایی که نامش را می‌برد.
۵. **صدا را بساز.** یک تیک، شکسته بر سکوت، و موسیقی‌ای که مؤدبانه زیر راوی عقب می‌نشیند.
۶. **بر حسب فریم ببر.** ۸۳٫۱۳ ثانیه، نه ۸۳. تعداد را چک کن.
۷. **در هر برش، یک فریم را نگاه کن.** تصویر متحرک همه‌چیز را می‌بخشد؛ فریم ثابت نه.

### دو سؤالی که همه می‌پرسند

**«هوش مصنوعی همه‌کار را کرد؟»** نه — و بخش جذاب همین است. کار را او کرد؛ قضاوت با من بود. وقتی تصویرها لرزان به نظر می‌رسید، در یک جمله گفتم؛ عامل ریشه‌اش را پیدا کرد. وقتی صحنه‌ای غلط بود، گفتم «دکل‌ها را بردار». اهرمِ کار زبان بود، نه کد.

**«چقدر هزینه داشت؟»** در برابر این حجم کار، به‌شکل محسوسی کم. مصرف توکن‌ها کم بود و هزینه‌اش بیشتر زمان بود تا پول.

### چه چیزی اینجاست

- `docs/00-start-here.md` — ماجرا، برای کسی که هرگز ترمینال باز نکرده
- `docs/01-pipeline.md` — پنج مرحله‌ی ساخت، با کد
- `docs/02-audio.md` — صدا و موسیقی و عددهای داکینگ
- `docs/03-visual-language.md` — تایپ، رنگ، حرکت، و این‌که چرا لوگو سفید است
- `docs/04-decisions.md` — هشت دوراهی و راهی که نرفتیم
- `docs/10-prompts.md` — همه‌ی پرامپت‌ها: تصویر، ویدیو، روایت، و تصحیح‌ها
- `docs/11-qwen.md` — خانواده‌ی Qwen، QwenWork، و این‌که چرا این کار ممکن شد
- `docs/failures.fa.md` — سیزده شکست، هر کدام با راه‌حل (انگلیسی: `failures.md`)
- `docs/05-toolchain.md` — هر مدل دقیقاً چه کاری کرد
- `docs/06-reproduce.md` — بازسازی از همین پوشه
- `docs/07-glossary.md` — واژه‌های فارسی ↔ انگلیسی
- `docs/08-publish.md` — چک‌لیست انتشار مخزن
- `docs/09-skills.md` — مهارت‌هایی که عامل پیشنهاد داد
- `launch/` — مسیر انتشار: گیت‌هاب، تلگرام، آپارات
- `launch/04-status.md` — چه چیزی همین حالا منتشر شده و چه چیزی مانده
- `pipeline/` — کد ساخت، با مسیرهای نسبی
- `assets/` — صدا، تصاویر، لایه‌ها، برند، پوستر، کلیپ، پرامپت‌ها
- `skills/` — مهارتی که خودِ عامل پیشنهاد داد و نوشت
- `index.html` — همین ماجرا به‌صورت یک صفحه‌ی وب، فارسی و انگلیسی

### بخش صادقانه

[`docs/failures.fa.md`](docs/failures.fa.md) دلیل وجود این مخزن است. سیزده چیز خراب شد؛ چهار الگو: زمانِ رمزگذاری‌شده در دو جا، شفافیت دو بار کامپوزیت‌شده، سلیقه به‌جای اندازه‌گیری، و اعتماد به ورودی‌ای که دروغ گفت.

این شکست‌ها ساعت‌ها وقت گرفتند. نوشتنشان، همان ساعت‌ها را برای نفر بعدی صرفه‌جویی می‌کند — و تنها دلیل منتشرکردن یک «پشت‌صحنه» همین است.

### درباره‌ی Qwen و QwenWork

Qwen خانواده‌ی مدل‌های علی‌باباست: مدل‌های وزن‌باز در اندازه‌های مختلف که جدی با مدل‌های بسته رقابت می‌کنند و استفاده‌شان در اپ Qwen آزاد است. QwenWork اپلیکیشن عامل‌محور روی همان پایه است: فایل، داده، اتصال به ابزارها، کارهای زمان‌بندی‌شده، و یک کامپیوتر واقعی که می‌تواند از آن استفاده کند.

این فیلم، همان است وقتی به یک مسئله‌ی خلاقانه اشاره کنید، نه به یک صفحه‌گسترده. ماجرای کامل: [`docs/11-qwen.md`](docs/11-qwen.md).

### اعتبارها و مجوز

کارگردانی، متن و همه‌ی قضاوت‌ها: **محمد پهلوانیان**. اجرا، کد و مستندسازی: **QwenWork** (مدل deepseek‑v4.1‑flash). صدا: **Gemini 3.8 Flash TTS** گوگل در AI Studio. تصاویر و کلیپ: تولیدشده. رویداد و آثار هنری: جهاد دانشگاهی استان سمنان و پارک علم و فناوری دانشگاه سمنان.

کد: MIT. متن: CC BY 4.0. تصاویر، صدا، پوستر و برند: حقوق صاحبانشان محفوظ. موسیقی رویالتی‌فری و برای همین فیلم پاک‌سازی شده. جزئیات در [`LICENSE.md`](LICENSE.md).