# Publish the film — Telegram, Aparat, and the order that works

**انتشار فیلم — تلگرام، آپارات، و ترتیبی که جواب می‌دهد**

Two Telegram texts are finalised and formatted for `@hooshyarir`: they live in **`telegram-posts-2026-12-20.docx`** in this folder, with the fixed footer already inside them. Copy from the Word file, not from this page — the `.md` file would strip the bold markers.

**دو متن تلگرام نهایی شده‌اند و قالب کانال را دارند؛ در فایل `telegram-posts-2026-12-20.docx` همین پوشه هستند، با فوتر ثابت. از فایل Word کپی کنید، نه از این صفحه.**

---

## 0. Before you post

- [ ] Repo is public and the README renders in a private window.
- [ ] Release `v1.0.0` has the MP4 attached.
- [ ] `renders/qoqnoos-teaser-83s.mp4` plays from a phone with the audio intact at the roar.
- [ ] You are publishing the organiser's own film — you are the organiser; still keep the credit line.

---

## 1. Telegram — video first, then the text, then pin

### The format rule

A Telegram **media caption maxes out at 1024 characters**, and the channel's fixed footer is part of every post. So this is two posts, not one:

1. **the video**, with the short caption (792 characters including footer);
2. **the long text**, immediately after (890 characters including footer), which you then **pin**.

A pinned video is awkward to scroll past on mobile; a pinned text post is not.

Copy both blocks from the `.docx`. **Do not remove the `**` markers** — in Telegram's manual composer they are what produces bold, and they are counted inside the 1024 limit.

Order and buttons:

- upload as **video**, not as a file, so it plays inline;
- after the video is sent, post the second text, then long-press → **Pin**;
- three days later, one image post from `before-after/` to keep the repo in the feed — that one needs the footer too.

> The `.docx` also contains the counted character totals and the editorial notes; those pages are not for publishing.

### What the two posts say

The short one leads with the constraint ("این ویدیو را هیچ‌کس تدوین نکرد"), names the tools, gives the repo link, promises the tutorial, and closes with a takeaway. The long one tells the eleven-turn story in one paragraph, gives three numbers (0.133 s, 4.3 dB, 1.74×), links the repo, and closes on the lesson.

Both are deliberately free of dates, greetings, and anything that would read as stale next week.

**فارسی:** پست کوتاه با محدودیت شروع می‌شود، ابزارها را نام می‌برد، لینک مخزن را می‌دهد، آموزش را وعده می‌دهد و با یک درس تمام می‌شود. پست بلند ماجرای یازده‌نوبتی را در یک پاراگراف می‌گوید، سه عدد می‌دهد و با همان درس تمام می‌شود. هیچ تاریخی در متن نیست تا فردا کهنه نشود.

---

## 2. Aparat — the Persian watch page

Aparat gives you a page that search engines index and that outlives a channel post. Treat it as the canonical Persian watch page.

**Upload:** aparat.com → sign in → **آپلود ویدیو** → `renders/qoqnoos-teaser-83s.mp4` (720p, 9 MB — well under the limit; run the 1080p master through the same steps if you want full quality on Aparat).

| field | value |
|---|---|
| **عنوان** | ققنوس \| تیزر رویداد ملی تولید محتوا با هوش مصنوعی |
| **دسته** | علمی و آموزشی |
| **برچسب‌ها** | هوش مصنوعی، تولید محتوا، ققنوس، موشن گرافیک، هوش مصنوعی عامل‌محور، QwenWork، ffmpeg، تیزر |
| **تصویر بندانگشتی** | `gallery/01-title.jpg` — the title card survives thumbnail size; the phoenix does not |
| **حریم** | عمومی |

Description:

```
این فیلم را هیچ تدوینگری نساخته.

نه دوربینی بود، نه آرشیوی، نه نرم‌افزار موشن‌گرافیکی. یک پوستر بود، یک متن، و یک گفت‌وگو با یک عامل هوش مصنوعی. نُه تصویر ساخته شد، یک کلیپ پنج‌ثانیه‌ای ترمیم و کند شد، متن با یک تیک صدا خوانده شد، و یک خط تولید پایتون همه را روی هم نشاند — بر حسب فریم، نه ثانیه.

اگر کنجکاوید که چطور، همه‌چیز را نوشته‌ام: کد، پرامپت‌ها، تایم‌لاین ۲۴۹۴ فریمی، و سیزده اشتباهی که در راه مرتکب شدم.

مخزن کامل (فارسی و انگلیسی):
https://github.com/pahlavanianmohammad/qoqnoos-teaser

نسخه‌ی خواندنی، برای کسانی که ترمینال باز نکرده‌اند:
https://pahlavanianmohammad.github.io/qoqnoos-teaser/

به‌زودی یک آموزش کوتاه هم منتشر می‌کنم؛ اگر خودتان چیزی می‌سازید، بفرستید تا ببینیم.

«ققنوس» — رویداد ملی تولید محتوا با هوش مصنوعی
ایده، کارگردانی و متن: محمد پهلوانیان · اجرا، کد و مستندسازی: QwenWork (DeepSeek V4.1 Flash) · صدا: Gemini 3.8 Flash TTS
برگزارکننده: جهاد دانشگاهی استان سمنان و پارک علم و فناوری دانشگاه سمنان
مهلت ارسال آثار: ۶ دی · ثبت‌نام: roytab.ir
```

After it processes, watch it once at 480p on a phone. If the five-axes lines turn to mush in Aparat's transcode, re-encode the master at 12 Mbps from the CRF 16 source and upload again.

---

## 3. Everywhere else, one job per channel

| channel | the job | the angle |
|---|---|---|
| **LinkedIn (English)** | proof of capability | "A production record, not a showreel" — link the repo, not the video |
| **X / Twitter** | the thread people forward | one failure per post, whip-transition GIF at the top |
| **r/ffmpeg** | the people who will use it | `zoompan` jitter, CFR drift, the BOM — three findings, no marketing |
| **GitHub Discussions** | where questions land | a pinned "Show and tell" thread with the release link |

LinkedIn copy:

```
An 83-second event teaser. 2494 frames. Zero hands on the timeline.

There was no footage, no editor, and no budget for either — so the film was
built from nine generated stills, one repaired five-second clip, a single
synthetic narration take, and a five-stage Python/ffmpeg pipeline.

The interesting part is not the output. It is the record: the audio graph,
the frame arithmetic, and thirteen failures with the fix for each — a
0.133 s drift that shifted every scene, a semi-transparent panel composited
twice, a watermark rebuilt out of the sky instead of blurred.

Directed entirely in plain language, through an agentic AI.

Code, docs (English + Persian), and the master file:
github.com/pahlavanianmohammad/qoqnoos-teaser
```

---

## 4. Credit line — use it everywhere

```
ققنوس — تیزر رویداد ملی تولید محتوا با هوش مصنوعی
ایده، کارگردانی و متن: محمد · اجرا، کد و مستندسازی: QwenWork (DeepSeek V4.1 Flash) · صدا: Gemini 3.8 Flash TTS
برگزارکننده: جهاد دانشگاهی استان سمنان و پارک علم و فناوری دانشگاه سمنان
```