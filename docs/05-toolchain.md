# The toolchain, and what each part actually did

**زنجیره‌ی ابزار، و این‌که هر بخش واقعاً چه کرد**

---

## English

| job | tool | why this one |
|---|---|---|
| direction, code, timeline, mix, documentation | **QwenWork** on **deepseek‑v4.1‑flash** | it could hold the whole plan and act on single frames |
| narration | **Gemini 3.8 Flash TTS** (AI Studio) | one continuous 105 s read, no stitching |
| nine stills, one clip | text-to-image / image-to-video | there was no footage, and no budget for any |
| assembly | Python + Pillow + NumPy + ffmpeg | frame-exact, re-runnable, inspectable |

### The agent was the project

The honest summary of this build: **one person with an idea, one agent with a terminal, and a folder of generated images.** There was no editor, no motion designer, no sound engineer. Every artefact in this repository — the renderer, the audio graph, the overlay geometry, the fourteen thousand words of documentation — was produced inside a conversation.

What that looked like in practice, concretely:

- It **held the arithmetic.** 2494 frames, nine scenes, eight voice blocks, ten overlay cues, and a rule that the sum had to match exactly. When a segment came back with 263 frames but an 8.9 s container, it found the 0.133 s drift by measuring rather than by watching.
- It **measured instead of guessing.** The music "sounding switched off" became a 9.3 dB median duck and a 22.5 dB peak; the fix was a number (4.3 / 13.6), not a taste.
- It **looked at frames.** The seam on the five-axes card, the strips behind the list, the logo that vanished on scene nine — all three were caught by exporting one still and inspecting it, not by watching the video, which forgives everything.
- It **refused to blind-retry.** When two video jobs returned `MEDIA_SUBMISSION_UNKNOWN`, it stopped the branch, explained the billing risk, and re-planned around the material that existed.
- It **wrote its own post-mortem.** `failures.md` is not a marketing artefact; it is the actual debug log, reorganised by cost.

**On cost, plainly:** for the volume of work — a 63.8 MB master, twenty-odd source files, a working pipeline — the run was remarkably frugal with tokens. It consistently came in cheaper than models I had used for far smaller jobs, which is not what "sophisticated" is supposed to feel like. The trade was time, not money: this took many turns, several of them spent undoing an over-clever idea. A cheaper model would not have found the drift; a more expensive one would not have found it faster.

**On control:** not one instruction in this project was a timecode, a keyframe, or a filter string. Every change was a sentence — "the stills look shaky", "drop the derricks", "fill the dead space beside the poster", "the music gets shut off under the voice". That is the part I did not expect: the leverage of plain language over a system that can read the frame you are complaining about.

The failures are in the repository too, with the same honesty: many turns of iteration that should have been fewer, a poster that arrived as an eight-page worksheet, a transition that read as datamosh, and one whole scene generated and then deleted.

### The voice: Gemini 3.8 Flash TTS

A single 105.41-second read, generated in AI Studio in one pass, from eight paragraphs submitted together.

The model's own feature set explains why the workflow collapsed to one step: expressive speech with **inline vocal tags and style direction**, two-speaker dialogue, and coverage across 130+ languages with a library of thousands of voices. In practice what mattered was narrower:

- **Length.** A hundred seconds in one continuous read, with consistent breath and pace from the first word to the last.
- **Persian.** Correct ezafe, correct stress on the words the film leans on, no phoneme artefacts at clause boundaries.
- **Retakes.** Change a phrase in the prompt, get a new take, drop it in. No re-recording of the paragraph, no stitching.

### The voice before that: Vira

The first narration was made in **Vira**, an Iranian generative-AI application. It deserves to be in this document rather than written out of it: it worked, it produced usable Persian, and it proved the script before a single second of video was cut.

Its limits were the reason for the switch, and they were structural rather than tonal:

- **A single read had a length ceiling.** The script had to be broken up, which means every break is a seam, and every seam is a chance for the delivery to change.
- **Direction was coarse.** You could ask for a mood; you could not ask for *this sentence, slower, and land on the last word*.

Google's model did not sound "more AI". It sounded like the same narrator, uninterrupted — which is exactly what an eighty-three-second film needs.

> «با ویرا فکر می‌کردم عالی است. وقتی گوگل را تجربه کردم، مثل چیزی بود که از آسمان رسیده باشد.»
>
> — the organiser, on the switch

**با ویرا فکر می‌کردم عالی است؛ وقتی گوگل را تجربه کردم، مثل چیزی بود که از آسمان رسیده باشد.**

### Images and the one clip

Nine 16:9 stills were generated from scene descriptions rather than object descriptions: a light direction, a horizon, a place for type to sit. One five-second 720p clip was generated for the phoenix and then repaired (watermark reconstructed out of the sky) and retimed 1.74×.

Two further video jobs were submitted and never returned a task. That is documented rather than hidden, because "the model failed" and "the request never reached the queue" are different facts and only one of them is about the model.

### What the models did not do

- They did not choose the cut. Every scene length came from the narration.
- They did not judge the grade in isolation; the orange-to-cyan clash was found on a contact sheet of six frames.
- They did not get the first, second, or third attempt right. The record is in `failures.md`.

---

## فارسی، در یک نگاه

**عامل، خودِ پروژه بود.** یک نفر با یک ایده، یک عامل با یک ترمینال، و یک پوشه تصویر تولیدشده. نه تدوینگر، نه موشن‌دیزاینر، نه مهندس صدا. رندرکننده، گراف صدا، هندسه‌ی لایه‌ها، و این چند هزار کلمه مستند — همه داخل یک گفت‌وگو ساخته شد.

کارهای مشخصِ QwenWork روی **deepseek‑v4.1‑flash**: حساب ۲۴۹۴ فریم را نگه داشت و دریفت ۰٫۱۳۳ ثانیه‌ای را با اندازه‌گیری پیدا کرد، نه با تماشا؛ «موسیقی خاموش می‌شود» را به عدد تبدیل کرد (میانه ۹٫۳ ← ۴٫۳ دسی‌بل)؛ درزِ کارت پنج محور و ناپدید شدن لوگو را با گرفتن یک فریم دید؛ و حاضر نشد کار نامعلوم ویدیو را کورکورانه دوباره بفرستد.

**درباره‌ی هزینه، بی‌تعارف:** در برابر حجم کاری که انجام شد، مصرف توکن‌ها به‌شکل محسوسی کم بود — کم‌تر از مدل‌هایی که برای کارهای بسیار کوچک‌تر استفاده کرده بودم. چیزی که خرج شد زمان بود، نه پول. چند نوبت هم صرف undone کردن یک ایده‌ی بیش‌ازحد هوشمندانه شد. مدل ارزان‌تر دریفت را پیدا نمی‌کرد؛ مدل گران‌تر سریع‌تر پیدا نمی‌کرد.

**درباره‌ی کنترل:** هیچ دستوری تایم‌کد، کی‌فریم یا رشته‌ی فیلتر نبود. هر تغییر یک جمله بود: «تصویرها لرزان است»، «دکل‌ها را بردار»، «فضای خالی کنار پوستر را پر کن»، «موسیقی زیر صدا خاموش می‌شود». همین اهرمِ زبان ساده چیزی است که انتظارش را نداشتم.

**صدا.** یک تیک ۱۰۵٫۴۱ ثانیه‌ای با **Gemini 3.8 Flash TTS** در AI Studio، یک پاس، از هشت پاراگرافی که یک‌جا داده شد. مشخصات خود مدل توضیح می‌دهد چرا کار به یک مرحله رسید: گفتار بیانی با برچسب‌های آوایی درون‌متنی و جهت‌دهی سبک، دیالوگ دوگوینده، و پوشش بیش از ۱۳۰ زبان با کتابخانه‌ای از هزاران صدا. آنچه در عمل مهم بود سه چیز بود: طول (صد ثانیه در یک اجرای پیوسته)، فارسی درست (اضافه، تأکید، بدون واجِ معیوب در مرز جمله‌ها)، و تیک دوباره‌ی آسان.

**پیش از آن، ویرا.** روایت اول با **ویرا** ساخته شد و باید در این سند بماند: کار می‌کرد، فارسی سالم می‌داد، و متن را قبل از برش اول اثبات کرد. محدودیت‌هایش ساختاری بود: سقف طول هر تیک (و هر تکه یک درز)، و کنترل خشن روی اجرا. مدل گوگل «آی‌ای‌تر» صدا نمی‌داد؛ صدای همان راوی می‌داد، بی‌وقفه — و یک فیلم ۸۳ ثانیه‌ای دقیقاً همین را می‌خواهد.
