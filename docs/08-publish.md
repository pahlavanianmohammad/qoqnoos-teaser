# Put it on GitHub

**روی گیت‌هاب بگذار**

Everything below assumes the folder is already on disk and passes the checks in `06-reproduce.md`. Nothing here is reversible-destructive: it initialises, commits, and pushes.

---

## English

### Before you make it public — four checks

1. **The music.** Done — the bed is royalty-free and cleared by the organiser for this film. Drop the provider's licence or receipt into `assets/audio/` as `MUSIC-LICENCE.*` so the claim is backed by a file, and do not reuse the track in an unrelated project without checking its terms again.
2. **The voice.** The narration was generated on your Google account. Publishing the audio is normally fine for a project you commissioned; check your plan's terms for commercial redistribution if the repo is also a portfolio piece.
3. **The poster and the mark.** The artwork belongs to the organisers. Publishing it as part of "here is how we made their film" is reasonable; publishing it as a free asset is not. `LICENSE.md` says so explicitly.
4. **The phone number.** It is on the poster in the end card. If you would rather it were not machine-readable, that is a rebuild of the card, not a crop.

### Create the repository

```bash
cd qoqnoos-teaser
git init -b main
git add .
git commit -m "Qoqnoos teaser: 2494-frame build, pipeline, and production record"
gh repo create qoqnoos-teaser --public --source=. --remote=origin --push
```

Without the GitHub CLI:

```bash
git remote add origin git@github.com:<you>/qoqnoos-teaser.git
git push -u origin main
```

### Repository settings that matter

| field | value |
|---|---|
| Description | `83 s national event teaser, built end-to-end by an agentic AI — render pipeline, audio graph, and 13 documented failures.` |
| Topics | `ffmpeg` `video-production` `agentic-ai` `text-to-speech` `persian` `motion-graphics` `deepseek` `gemini-tts` |
| Social preview | upload `gallery/01-title.jpg` (1280×720) |
| Releases | tag `v1.0.0` — attach `renders/qoqnoos-teaser-83s.mp4` as a release asset so visitors do not clone the repo to watch it |
| Issues | on, with a pinned issue titled "What broke, and what I would do differently" linking `docs/failures.md` |

The release asset matters more than it sounds: a full clone is a barrier, a 9 MB download is not.

### Suggested pinned issue

> **What broke, and what I would do differently**
>
> Thirteen failures, four causes: time encoded in two places, alpha composited twice, taste standing in for measurement, and trusting an input. If you are building something similar, `docs/failures.md#1` (the 0.133 s drift) and `#13` (the shaky stills) will save you a day each. PRs that add a fourteenth are welcome — bring a frame.

### README length

It is long on purpose, and it is bilingual on purpose. If you want a shorter front page, cut the Persian half into `README.fa.md` and link it — but keep the numbers and the "if you only read one file" line. Those are what make people open `failures.md`, and `failures.md` is what makes them trust the rest.

---

## فارسی

### پیش از عمومی‌کردن — چهار بررسی

۱. **موسیقی.** حل شد — بستر رویالتی‌فری است و برگزارکننده برای همین فیلم پاک‌سازی‌اش کرده. متن مجوز یا رسید را با نام `MUSIC-LICENCE.*` کنار فایل در `assets/audio/` بگذارید تا این ادعا پشتوانه‌ی فایلی داشته باشد؛ و همان قطعه را در پروژه‌ی بی‌ربط بدون بررسی دوباره‌ی شرایط به کار نبرید.
۲. **صدا.** روایت با حساب گوگل خودتان ساخته شده؛ انتشارش برای پروژه‌ای که سفارش داده‌اید معمولاً بی‌اشکال است، اما شرایط طرح خود را برای بازتوزیع تجاری ببینید.
۳. **پوستر و نشان.** آثار هنری مال برگزارکننده است. انتشارشان در قالب «این‌طور فیلمشان را ساختیم» منطقی است؛ انتشارشان به‌عنوان دارایی رایگان نه. `LICENSE.md` همین را صریح گفته است.
۴. **شماره تلفن.** روی پوسترِ کارت پایانی هست. اگر نمی‌خواهید ماشین‌خوان باشد، باید کارت را از نو بسازید، نه اینکه برش بزنید.

### ساخت مخزن

```bash
cd qoqnoos-teaser
git init -b main
git add .
git commit -m "Qoqnoos teaser: 2494-frame build, pipeline, and production record"
gh repo create qoqnoos-teaser --public --source=. --remote=origin --push
```

### تنظیماتی که مهم‌اند

- **توضیح:** یک تیزر ۸۳ ثانیه‌ای برای یک رویداد ملی، ساخته‌شده تمام‌وکمال با هوش مصنوعی عامل‌محور — خط تولید رندر، گراف صدا، و سیزده شکست مستند.
- **تاپیک‌ها:** ffmpeg، video-production، agentic-ai، text-to-speech، persian، motion-graphics
- **تصویر اجتماعی:** `gallery/01-title.jpg`
- **ریلیز:** تگ `v1.0.0` و پیوست‌کردن `renders/qoqnoos-teaser-83s.mp4` — تا کسی مجبور نباشد ۱۶۴ مگابایت کلون کند برای دیدن فیلم.
- **ایشوی پین‌شده:** «چه چیزی خراب شد، و چه کار دیگری می‌کردم» با لینک به `docs/failures.md`.