# The agent proposed its own next skills

**عامل، مهارت‌های بعدی خودش را پیشنهاد داد**

> This is the part of the build I did not expect, and the part I would keep if I had to throw the rest away.

**این همان بخشی است که انتظارش را نداشتم، و اگر مجبور شوم بقیه را دور بریزم، همین را نگه می‌دارم.**

![CREATE NEW SKILLS — five suggestions, each with Create and Dismiss](../assets/skills/skill-evolution-suggestions.png)

---

## English

### What happened

When the film was finished and the task was closed, the work panel did something I had not seen before. Under **CREATE NEW SKILLS**, it offered five things I could teach it — each with a one-line rationale and two buttons, **Create** and **Dismiss**:

| # | proposed skill | its own description |
|---|---|---|
| 1 | `persian-teaser-video-pipeline` | "New skill: end-to-end Persian (RTL) event-teaser production on Windo…" |
| 2 | `persian-rtl-video-overlays` | "Typeset Persian/Arabic text as transparent PNG video overlays…" |
| 3 | `persian-video-text-overlays` | "Typeset correct Persian/Arabic text overlays for video with headless…" |
| 4 | `motion-graphics-teaser-from-s…` | "Build a cinematic teaser cut from still images with ffmpeg when video…" |
| 5 | `cinematic-motion-on-stills` | "Build smooth Ken-Burns-style motion from still images with…" |

It was not asking me what I wanted next. It had gone back over what it had just done — the failures, the corrections, the things I asked for twice — and proposed writing them down as procedures, so the next job would not start from zero.

### Why this is the interesting part

The normal shape of AI tooling is a **vendor roadmap**. A model is what it is on the day you get it; when it is wrong, you wait for the next version, or you work around it, or you switch products. Capability is rented, and the landlord decides when the ceiling moves.

This is a different shape. The improvement is **local, written, and installable**. It came out of my own session, in my own vocabulary, about my own material — and if I accept it, the next Persian teaser starts with the fourteen things I learned on this one already in the agent's hands.

That is the closest thing to professional growth I have seen in a tool: not a bigger model, but a colleague who took notes.

> «لازم نیست با هوش مصنوعی‌ای که یک شرکت تحویلمان می‌دهد بسازیم، یا منتظر بمانیم نسخه‌ی بعدی بهترش کند. می‌تواند یاد بگیرد و خودش را بهتر کند، مثل یک آدم واقعی.»
>
> — the reason this document exists

### Judging the five

Five suggestions is more than three good ones, and the panel does not rank them for you. The test I use:

> **Accept it if it encodes a rule that cost me a bug. Dismiss it if it restates the task I just did.**

| # | verdict | why |
|---|---|---|
| 1 | **accept** | the five-stage pipeline, the frame arithmetic, and the verification gates. This is the skeleton every future teaser hangs on. |
| 2 | **accept** | it carries `failures.md#2` (panel composited twice) and `#9` (crop origin travels with the crop). Two bugs, one page. |
| 3 | **merge into 2** | same ground truth, different tooling ("headless…"). Two skills that disagree later is worse than one that is right. |
| 4 | **accept, narrowed** | "cinematic teaser from stills" is a real method — but it must carry the `zoompan` prohibition and the retime limits, or it will teach the next run to be shaky. |
| 5 | **merge into 4** | the Ken Burns specifics belong inside the method, not beside it. |

So: **three skills, not five** — one pipeline, one typesetting, one motion. The rest is the same knowledge wearing a different hat.

### What "accepting" actually looks like

A suggestion is a title and a truncated sentence. The work is writing the procedure underneath it — specific enough that a future run cannot get it subtly wrong, and short enough that it gets read.

This repository ships one of them, written out in full, as an example of the standard:

**[`skills/persian-rtl-video-overlays/SKILL.md`](../skills/persian-rtl-video-overlays/SKILL.md)**

It is not a summary of `docs/03-visual-language.md`. It is the version with the traps in it: full-frame canvases so the crop origin cannot travel, one composite for the semi-transparent panel, the lower third at y = 584, and a verification step that exports two frames and looks at them.

A skill without a verification step is a wish. The step is the skill.

### If you are building ten more of these

Then the panel is the most valuable thing on this page, because it is the only part that compounds.

1. Accept the three that carry rules.
2. Rewrite each suggestion in your own words before saving it — the truncated title is the agent's guess at what it learned; only you know which correction actually mattered.
3. Add the check, not just the instruction: "export a frame at the cue and look at it" is worth more than "make the typography correct".
4. After the next film, read the new suggestions against the old skills. If a suggestion repeats a skill you already have, the skill is not being loaded — that is a different bug, and a more expensive one.

**فارسی:** اگر ده تیزر دیگر در پیش دارید، این پنل ارزشمندترین چیز این صفحه است، چون تنها بخشی است که انباشته می‌شود: سه پیشنهاد را بپذیرید، هر کدام را با کلمات خودتان بازنویسی کنید، و به‌جای دستور، **بررسی** را داخلش بگذارید. مهارتی که مرحله‌ی تأیید ندارد، آرزوست.

---

## فارسی

### چه شد

وقتی فیلم تمام شد و کار بسته شد، پنل کار چیزی کرد که تا آن روز ندیده بودم. زیر **CREATE NEW SKILLS**، پنج چیز پیشنهاد داد که می‌توانستم به آن یاد بدهم — هر کدام با یک خط توضیح و دو دکمه: **Create** و **Dismiss**.

| # | مهارت پیشنهادی | توضیح خودش |
|---|---|---|
| ۱ | `persian-teaser-video-pipeline` | تولید تیزر رویداد فارسی (راست‌به‌چپ) از صفر تا صد، روی ویندوز |
| ۲ | `persian-rtl-video-overlays` | حروف‌چینی متن فارسی/عربی به‌صورت لایه‌های PNG شفاف برای ویدیو |
| ۳ | `persian-video-text-overlays` | لایه‌های متنی فارسی درست، با ابزار هدلس |
| ۴ | `motion-graphics-teaser-from-stills` | ساخت تیزر سینمایی از تصاویر ثابت با ffmpeg، وقتی ویدیو نیست |
| ۵ | `cinematic-motion-on-stills` | حرکت نرمِ کن‌برنز روی تصاویر ثابت |

این‌که «حالا چه کار کنم؟» نمی‌پرسید. برگشته بود روی کاری که همین حالا کرده بود — شکست‌ها، تصحیح‌ها، چیزهایی که دو بار خواسته بودم — و پیشنهاد می‌داد آن‌ها را به‌صورت رویه بنویسد، تا کار بعدی از صفر شروع نشود.

### چرا این بخش جذاب است

شکل معمول ابزارهای هوش مصنوعی، **نقشه‌ی راه شرکت** است: مدل، همان است که روز تحویل هست؛ اگر اشتباه کند، منتظر نسخه‌ی بعد می‌مانی، یا دورش می‌زنی، یا محصول را عوض می‌کنی. توانایی، اجاره‌ای است و سقفش را مالک تعیین می‌کند.

این شکل دیگری است. بهبود، **محلی، نوشته‌شده و نصب‌شدنی** است. از نشست خودم بیرون آمده، با واژه‌های خودم، درباره‌ی متریال خودم — و اگر بپذیرمش، تیزر فارسی بعدی با آن چهارده درسی که این‌جا یاد گرفتم شروع می‌شود.

نزدیک‌ترین چیزی که در یک ابزار به «رشد حرفه‌ای» دیده‌ام همین است: مدل بزرگ‌تر نه، همکاری که یادداشت برمی‌دارد.

### داوریِ پنج پیشنهاد

پنج پیشنهاد، بیشتر از سه پیشنهادِ خوب است، و پنل برایتان رتبه‌بندی نمی‌کند. آزمون من این است:

> **بپذیر اگر قاعده‌ای را رمزگذاری می‌کند که برایت باگ ساخته. رد کن اگر همان کاری را که تازه کردی، دوباره تعریف می‌کند.**

| # | حکم | چرا |
|---|---|---|
| ۱ | **بپذیر** | خط تولید پنج‌مرحله‌ای، حساب فریم، و دروازه‌های تأیید. اسکلتی که هر تیزر بعدی رویش سوار می‌شود. |
| ۲ | **بپذیر** | `failures.md#2` (پنل دو بار کامپوزیت‌شده) و `#9` (مبدأ برش با برش سفر می‌کند) را با خود دارد. دو باگ، یک صفحه. |
| ۳ | **در ۲ ادغام شود** | همان حقیقت، ابزار متفاوت. دو مهارت که بعداً با هم اختلاف پیدا کنند، بدتر از یکیِ درست است. |
| ۴ | **بپذیر، محدودشده** | روش واقعی است، اما باید ممنوعیت `zoompan` و سقف ضریب تغییر سرعت را با خود ببرد، وگرنه اجرای بعدی را لرزان یاد می‌دهد. |
| ۵ | **در ۴ ادغام شود** | جزئیات کن‌برنز باید *داخل* روش باشد، نه کنارش. |

یعنی: **سه مهارت، نه پنج** — یک خط تولید، یک حروف‌چینی، یک حرکت. بقیه، همان دانش با کلاه دیگر است.

### «پذیرفتن» در عمل چه شکلی است

پیشنهاد، یک عنوان است و یک جمله‌ی نیمه‌کاره. کارِ واقعی، نوشتن رویه‌ی زیر آن است: به‌قدری دقیق که اجرای بعدی نتواند ظریف اشتباه کند، و به‌قدری کوتاه که خوانده شود.

این مخزن یکی از آن‌ها را کامل نوشته و کنار گذاشته، به‌عنوان نمونه‌ی استاندارد:

**[`skills/persian-rtl-video-overlays/SKILL.md`](../skills/persian-rtl-video-overlays/SKILL.md)**

این فایل خلاصه‌ی `docs/03-visual-language.md` نیست؛ نسخه‌ای است که تله‌ها در آن هست: بوم کامل تا مبدأ برش سفر نکند، یک بار کامپوزیت برای پنل نیمه‌شفاف، یک‌سوم پایین از y = ۵۸۴، و یک مرحله‌ی تأیید که دو فریم خروجی می‌گیرد و نگاه می‌کند.

مهارتی که مرحله‌ی تأیید ندارد، آرزوست. خودِ آن مرحله، مهارت است.