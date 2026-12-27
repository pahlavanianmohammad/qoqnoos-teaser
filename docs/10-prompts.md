# Every prompt, and what it was actually for

**همه‌ی پرامپت‌ها، و این‌که هر کدام واقعاً برای چه بود**

Three kinds of text made this film: what I asked for, what the agent asked the tools, and what I said when the result was wrong. This page collects all three and marks which ones are **verbatim** and which are **reconstructed patterns** — because a prompt that pretends to be exact when it is not is worse than no prompt at all.

**سه نوع متن این فیلم را ساخت: چیزی که من خواستم، چیزی که عامل از ابزارها خواست، و چیزی که وقتی نتیجه غلط بود گفتم. این صفحه هر سه را جمع می‌کند و مشخص می‌کند کدام **عیناً** است و کدام **الگوی بازسازی‌شده** — چون پرامپتی که ادعای دقیق‌بودن کند و دقیق نباشد، از نبودنش بدتر است.**

---

## English

### 1. The narration — verbatim

This is the complete text given to **Gemini 3.8 Flash TTS**, as one prompt, in one pass. No style instructions, no "read it warmly" — just the script, with paragraph breaks.

> ققنوس. رویداد ملی تولید محتوا با هوش مصنوعی. پرنده‌ای که از خاکستر برمی‌خیزد، تا حماسه‌ی «ایران قوی» را روایت کند.
>
> اینجا، خلاقیت و فناوری دست در دست هم می‌دهند، تا شکوه این سرزمین را به تصویر بکشند.
>
> از همه‌ی آفرینندگان محتوا دعوت می‌کنیم: بال‌هایتان را باز کنید.
>
> پنج محور، پنج روایت: ایرانِ زخمی، اما استوار و امیدوار؛ سروی، و سرنوشتت ماندن است، ایران؛ اسطوره‌های مدافع وطن در ادبیات ایران؛ مقاومت در تاریخ، و مقاومتِ تاریخیِ ایرانیان؛ طلای سیاه، و چشمِ طمعِ بیگانگان.
>
> شرکت برای همگان آزاد است. هر کس داستانی برای گفتن دارد، جایش اینجاست.
>
> بیش از پنجاه میلیون تومان جایزه‌ی نقدی... پاداشی برای روایت‌هایی که دیده می‌شوند.
>
> و برای برگزیدگان، یک بوت‌کمپ یک‌روزه‌ی هوش مصنوعی، با آموزش تخصصی.
>
> ققنوس. مهلت ارسال آثار: ششم دی‌ماه.

Four notes that matter more than the wording:

- **Punctuation is direction.** The `...` before «پاداشی» is a breath, and the model took it as one. The `:` after «دعوت می‌کنیم» lifts the next clause.
- **Persian digits are spelled out** («پنجاه میلیون», «ششم دی») — a TTS model reading `۵۰,۰۰۰,۰۰۰` will invent a number.
- **One pass, eight paragraphs.** Splitting the script into eight requests would have produced eight slightly different narrators.
- **No stage directions in the text.** "Read this slowly" as an instruction is weaker than writing shorter sentences.

### 2. The image prompts — pattern, reconstructed

The exact wording lived in the session chat and was not saved as files. What follows is the **shape** that produced the nine stills, not a transcript. Use it as a template.

```
16:9 cinematic still, [scene: place + time of day + one subject].
Light from [direction], [warm/cool] palette, deep shadows, high detail.
Composition: subject [left/right], the lower third calm and uncluttered
for text. No text, no letters, no watermark, no logo.
Photographic, not illustration. 2K.
```

Why each clause is there:

| clause | what it prevents |
|---|---|
| "16:9 … still" | square or portrait outputs that must be re-cropped |
| place + time of day | a subject floating in a void with no world around it |
| light direction | flat, evenly-lit images that look like stock art |
| "lower third calm" | a busy image where the Persian card becomes unreadable |
| **"no text, no letters"** | fake Latin-ish gibberish baked into the art |
| "photographic, not illustration" | a poster look when you wanted a film still |

**Never ask an image model to render Persian.** It will produce beautiful, confident nonsense. The words are typeset separately — see `03-visual-language.md`.

### 3. The video prompt — verbatim, and short on purpose

Two versions exist. The **Seedance** version was a long timecoded beat sheet with "preserve composition / preserve palette" clauses repeated throughout. It never rendered: the engine returned `MEDIA_SUBMISSION_UNKNOWN` on every attempt (see `failures.md#6`).

The **Wan-family** version was written for a first-frame image-to-video model, and it is deliberately 78 words:

> Static background. The phoenix beats its wings twice, slow and heavy, each downstroke driving it a little higher until it has risen a body-length above the peak; on the second upstroke the wings sweep wide and hold open at full span. Feathers flex and separate at the tips, embers shake loose and drift down toward the summit, thin smoke trails off the wing edges. Slow dolly in, low angle, one unbroken take. Warm god-rays stay fixed behind the peak, cyan rim light on the wing edges.

The full brief — model choice, negative prompt, settings, and a symptom→fix table — is committed at [`../assets/prompts/phoenix-shot-03.md`](../assets/prompts/phoenix-shot-03.md).

The rule from that brief, worth repeating anywhere: **do not re-describe what the start frame already shows.** Repeating the bird, the mountain, and the palette competes with the pixels and is the usual cause of drift. Describe only what changes.

### 4. What I said when it was wrong — verbatim

These are the actual corrections, and they are the most useful prompts in this document, because each one moved the work forward in a single sentence:

| I said | what the agent had to work out |
|---|---|
| "the stills are a little bit shaky" | that `zoompan` quantises per frame; that the fix is a float crop box |
| "didn't make sense to put derricks + oil droplet with the 04-prize" | that the scene order and the metaphor were both wrong |
| "fill the poster card's dead side space" | layout, not a new image |
| "in some places the music was just shut off" | a 9.3 dB duck, not a volume problem |
| "the endcard is a bit dull — make it the poster plus the facts" | a rebuild, not a tweak |
| "stop trying to do difficult local work" | re-generate the asset instead of pixel-surgery |

Note what is **not** in that list: no timecodes, no filter names, no code. Every correction is a sentence about what is wrong with the picture or the sound. That is the skill this repository is trying to teach.

### 5. The operating rules I gave the agent

Not prompts in the art sense — constraints that kept the build honest. They are the reason the film is 83.133 and not "about 83":

- "Count everything in frames, never seconds."
- "Prove the frame count of every segment before you concatenate."
- "If a job comes back unknown, stop — do not resend it."
- "When something looks wrong, export the frame and look at it before you change anything."
- "Write down what broke, with the fix, while you still remember why."

**فارسی:** پنج قاعده‌ای که کل کار را صادق نگه داشت: همه‌چیز را با فریم بشمار، نه ثانیه؛ تعداد فریم هر سگمنت را قبل از الحاق ثابت کن؛ کارِ نامعلوم را دوباره نفرست؛ وقتی چیزی غلط به نظر می‌رسد، اول فریم را خروجی بگیر و نگاه کن؛ و آنچه خراب شد را همان‌جا بنویس، تا یادت هست.

---

## فارسی، در یک نگاه

**روایت** عیناً همان هشت پاراگرافی است که به Gemini 3.8 Flash TTS داده شد، یک‌جا و یک‌پاس. نقطه‌گذاری، دستور اجراست: «...» یعنی نفس، و «:» یعنی جمله‌ی بعد بالا برود. عددها با حروف نوشته شده‌اند تا مدل عدد از خودش نسازد.

**پرامپت تصویر** به‌صورت الگو آمده، نه متن دقیق — چون متن دقیق در گفت‌وگو بود و ذخیره نشد. الگو: صحنه + نور + پالت + «یک‌سوم پایین خالی» + **«بدون متن و حروف»**. هیچ‌وقت از مدل تصویر نخواهید فارسی بنویسد.

**پرامپت ویدیو** عیناً در `assets/prompts/phoenix-shot-03.md` است: ۷۸ کلمه، یک کنش روشن، و این قاعده که آنچه فریم اول نشان می‌دهد را دوباره توصیف نکنید.

**تصحیح‌ها** عیناً آمده‌اند، و ارزشمندترین بخش این سندند: هر کدام یک جمله بود، بدون تایم‌کد و بدون نام فیلتر.