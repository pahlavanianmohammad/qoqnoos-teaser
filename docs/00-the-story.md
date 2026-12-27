# How a poster became a film, in eleven turns

**چطور یک پوستر، در یازده نوبت، فیلم شد**

> This is the narrative record. For the technical record, read `01-pipeline.md`; for the wreckage, `failures.md`.
> این روایتِ ماجراست. برای جزئیات فنی `01-pipeline.md` و برای خرابی‌ها `failures.md` را بخوانید.

---

## English

### 1. The brief was a poster

The event had a poster, a date, five thematic axes, a prize, a one-day bootcamp for the winners, and a registration site. It did not have a film. The ask was a one-minute teaser — "short, four or five cuts, ten at most" — for a channel feed and a screen at the venue.

The constraint that shaped everything: **there was no footage.** No shoot, no archive, no budget for either. Everything on screen would have to be generated, or typed.

### 2. Nine stills, six of them used

Nine 16:9 frames were generated: ash and ruins, an ignition, a rising phoenix, a creator, hope, a prize, a bootcamp, a poster card — plus one alternate. Each was prompted as a *scene*, not as an illustration — a light direction, a horizon, a place for type to sit without fighting the image.

The one mistake made here was structural, not visual: the first set assumed a scene about oil derricks, because one of the event's five axes is "black gold and the greed in strangers' eyes". That scene was generated, cut, and never used. The axis is in the narration; it does not need a stock metaphor on screen.

### 3. The first cut: 57 seconds

A Python renderer pushed sub-pixel crops of each still into ffmpeg, one frame at a time, with overlay cards fading in over them. The narration was split into blocks and the cut points were derived from where the voice paused.

It looked like a real teaser. It was also 26 seconds short of the brief, and the poster scene was a rectangle of artwork dropped on the right third with a dead column of black beside it.

### 4. "A little bit shaky"

The note came back: the stills looked *shaky*. Nothing in the footage moved, so nothing should have been shaking. The cause was `zoompan`, ffmpeg's zoom/pan filter, which quantises the zoom factor per frame — a slow push therefore advances in single-pixel jumps, and a crawl of micro-judder reads to the eye as camera shake.

The fix was to stop using a filter for a transform: sample the source with float coordinates in Pillow (`Image.resize(..., box=(x0, y0, x1, y1))`), ease the zoom with a smoothstep, and the same push becomes continuous. This one change is the difference between "AI slideshow" and "shot".

### 5. Cutting a scene, and building a better one

The oil-derricks scene went. In its place the five axes — the actual content of the event — became a card that reveals one line at a time, each line landing on the syllable where the narrator names it. That card is the longest scene in the film: 23.77 seconds, 713 frames, six layers.

It also produced the ugliest bug in the project: faint darker strips behind each revealed line, because the semi-transparent panel was being composited twice. The fix was architectural — one panel layer, five text-only layers — and it is written up in `failures.md#2`.

### 6. The end card, and the deadline

The last scene had to do three jobs: show the poster, state the deadline, and give people a way in. It became a split card — the poster on the left at its own aspect ratio, and on the right the four facts a viewer needs in the two seconds before they decide: name, what it is, deadline (۶ دی), and where to register.

The deadline moved once during production, from ۳۰ آذر to ۶ دی. The card is a rebuild, not a text swap: the type is re-set, because a poster's date line and a 1080p card's date line are not the same object.

### 7. Voice, attempt one: Vira

The first narration was made in **Vira**, an Iranian generative-AI application. It worked, and for a first pass it was genuinely good: usable Persian, no accent problem, no nonsense phonemes.

The limits were practical. A single read could not be long — the script had to be broken into pieces, which means every seam is a chance for the delivery to change. And control over pace and emphasis was coarse: you could ask for a tone, but not for *this sentence, slower, and land on the last word*.

### 8. Voice, attempt two: Gemini 3.8 Flash TTS

The whole script — eight paragraphs, 105 seconds — was then given to **Gemini 3.8 Flash TTS** in AI Studio in one pass.

It came back as one continuous read with consistent breath, consistent pace, and correct stress on the words that carry the film ("ققنوس", "بال‌هایتان را باز کنید", "۶ دی"). The retakes that were needed were few, and they were easy: change a phrase in the prompt, get a new take, drop it in. No stitching, no time-stretch, no de-essing.

The difference was not subtle. Vira was a tool that could do the job; Gemini was a tool that made the job disappear.

### 9. The video that never arrived

The plan had one scene of real motion: a five-second clip of the phoenix, to be extended and retimed into an 8.77-second scene. Two video-generation jobs were submitted. Both returned `MEDIA_SUBMISSION_UNKNOWN` — `http_status: 0`, no task ID that would ever resolve.

They were not retried. An unknown outcome can mean "never queued" or "queued and billing now"; resubmitting blindly risks two jobs, two charges and two assets that do not match. The branch was recorded and closed, and the plan moved to what existed.

The one clip that did exist — five seconds, 720p, with a generator watermark in the corner — became the phoenix scene anyway: watermark reconstructed out of the sky, frame by frame; retimed 1.74×; graded warm at the head so the cut from the ignition scene reads as a continuation rather than a jump.

### 10. The drift, the seams, and the logo

Three defects survived to the near-final cut, and each one is a lesson rather than an accident:

- the phoenix segment carried a container duration that disagreed with its frame count, shifting every later scene by **0.133 s**;
- the five-axes card still showed a seam where a composited crop met its own background;
- the logo vanished on the one scene that began dark and ended bright, because the black-or-white choice was made from the scene's *average* luminance.

Fixed in that order: force CFR before concat, composite the panel once, and use the white mark with a shadow everywhere.

### 11. 83 seconds

The final file is 2494 frames: 83.133 s, −15 LUFS, nine scenes, eight voice blocks, six cards, one repaired clip, one poster, and no human hand on the timeline.

Everything in this repository came out of a conversation. Not one instruction was a keyframe, a timecode, or a filter string. The work was in deciding *what* was wrong with the frame in front of us — and that is the part a person still has to bring.

---

## فارسی

### ۱. بریف، یک پوستر بود

رویداد پوستر داشت، تاریخ داشت، پنج محور داشت، جایزه داشت، بوت‌کمپ یک‌روزه داشت و سایت ثبت‌نام. فیلم نداشت. درخواست، یک تیزر یک‌دقیقه‌ای بود برای فید یک کانال و یک پرده در سالن.

محدودیتی که همه‌چیز را شکل داد: **هیچ تصویری وجود نداشت.** نه فیلم‌برداری، نه آرشیو، نه بودجه‌ی هیچ‌کدام. هر چه روی پرده می‌رفت باید ساخته می‌شد یا تایپ می‌شد.

### ۲. نُه تصویر، شش تای آن در فیلم

نُه فریم ۱۶:۹ ساخته شد: خاکستر و ویرانه، اشتعال، ققنوسِ برخاسته، آفریننده، امید، جایزه، بوت‌کمپ، و کارت پوستر. هر کدام به‌عنوان یک «صحنه» پرامپت شد، نه یک تصویر: جهت نور، خط افق، و جایی برای متن که با تصویر بجنگد.

یک اشتباه ساختاری همین‌جا رخ داد: مجموعه‌ی اول صحنه‌ای با دکل‌های نفت داشت، چون یکی از پنج محور رویداد «طلای سیاه و چشم طمع بیگانگان» است. آن صحنه ساخته شد، بریده شد و هرگز استفاده نشد. محور در روایت هست؛ روی تصویر به استعاره‌ی کلیشه‌ای نیاز ندارد.

### ۳. برش اول: ۵۷ ثانیه

یک رندرکننده‌ی پایتونی، برش‌های زیرپیکسلی هر تصویر را فریم‌به‌فریم به ffmpeg می‌فرستاد و کارت‌های متنی با محو شدن روی آن می‌نشستند. گفتار به بلوک شکسته شد و نقطه‌های برش از جای سکوت راوی آمد.

مثل یک تیزر واقعی بود. اما ۲۶ ثانیه از بریف کوتاه‌تر بود، و صحنه‌ی پوستر یک مستطیل اثر هنری بود که در یک‌سوم راست رها شده بود و کنارش ستونی سیاه و مرده.

### ۴. «یک‌کم لرزان است»

بازخورد آمد: تصویرها لرزان به نظر می‌رسند. هیچ‌چیز در قاب حرکت نمی‌کرد، پس هیچ‌چیز هم نباید می‌لرزید. مقصر `zoompan` بود؛ فیلتر زوم ffmpeg ضریب زوم را در هر فریم کوانتیزه می‌کند، پس یک زوم آرام با جهش‌های یک‌پیکسلی پیش می‌رود و این خزشِ ریز، برای چشم مثل لرزش دوربین خوانده می‌شود.

راه‌حل، کنار گذاشتن فیلتر برای یک تبدیل هندسی بود: نمونه‌برداری با مختصات اعشاری در Pillow و نرم‌سازی زوم با smoothstep. همین یک تغییر، مرز میان «اسلایدشوی هوش مصنوعی» و «نما» است.

### ۵. بریدن یک صحنه، ساختن صحنه‌ای بهتر

صحنه‌ی دکل‌های نفت رفت. جایش، پنج محور رویداد — یعنی محتوای واقعی آن — کارتی شد که خط‌به‌خط باز می‌شود، و هر خط روی همان هجایی می‌نشیند که راوی نامش را می‌برد. این کارت، طولانی‌ترین صحنه‌ی فیلم است: ۲۳٫۷۷ ثانیه، ۷۱۳ فریم، شش لایه.

و زشت‌ترین باگ پروژه هم از همین‌جا آمد: نوارهای تیره‌ی محو پشت هر خط، چون پنل نیمه‌شفاف دو بار کامپوزیت می‌شد. راه‌حل ساختاری بود — یک لایه پنل، پنج لایه متن — و در `failures.fa.md` نوشته شده است.

### ۶. کارت پایانی و مهلت

صحنه‌ی آخر سه کار داشت: نشان دادن پوستر، گفتن مهلت، و دادن راه ورود. کارتی دوتکه شد: پوستر در چپ با نسبت ابعاد خودش، و در راست چهار واقعیتی که بیننده در دو ثانیه‌ی تصمیم‌گیری نیاز دارد — نام، چیستی، مهلت (۶ دی)، و محل ثبت‌نام.

مهلت یک بار در میانه‌ی کار عوض شد، از ۳۰ آذر به ۶ دی. کارت از نو ساخته شد، نه اینکه تاریخش عوض شود؛ چون خطِ تاریخِ یک پوستر و خطِ تاریخِ یک کارت ۱۰۸۰p یک چیز نیستند.

### ۷. صدا، تلاش اول: ویرا

روایت اول با **ویرا**، اپلیکیشن ایرانی هوش مصنوعی مولد، ساخته شد. کار می‌کرد و برای نسخه‌ی اول واقعاً خوب بود: فارسیِ سالم، بدون مشکل لهجه، بدون واجِ بی‌معنی.

محدودیت‌ها عملی بودند. یک تیک نمی‌توانست طولانی باشد — متن باید تکه می‌شد، و هر درز یک شانس برای عوض شدن اجراست. و کنترل روی سرعت و تأکید خشن بود: می‌شد لحن خواست، اما نه این‌که «این جمله، آرام‌تر، و روی کلمه‌ی آخر بنشین».

### ۸. صدا، تلاش دوم: Gemini 3.8 Flash TTS

کل متن — هشت پاراگراف، ۱۰۵ ثانیه — یک‌جا به **Gemini 3.8 Flash TTS** در AI Studio داده شد.

یک تیک پیوسته برگشت، با نفسِ یکدست، سرعتِ یکدست، و تأکید درست روی کلمه‌هایی که فیلم را حمل می‌کنند («ققنوس»، «بال‌هایتان را باز کنید»، «۶ دی»). تیک‌های دوباره کم بودند و آسان: یک عبارت را در پرامپت عوض کن، تیک تازه بگیر، بگذار سر جایش. بدون دوخت، بدون کشیدن زمان، بدون جراحی روی صدا.

تفاوت ظریف نبود. ویرا ابزاری بود که از پس کار برمی‌آمد؛ گوگل ابزاری بود که کار را محو کرد.

### ۹. ویدیویی که نرسید

نقشه یک صحنه‌ی حرکت واقعی داشت: کلیپی پنج‌ثانیه‌ای از ققنوس که تا ۸٫۷۷ ثانیه کشیده و باززمان‌بندی شود. دو کار تولید ویدیو فرستاده شد. هر دو `MEDIA_SUBMISSION_UNKNOWN` برگشتند — بدون task ID که روزی معتبر شود.

دوباره فرستاده نشد. نتیجه‌ی نامعلوم می‌تواند یعنی «اصلاً صف نشده» یا «صف شده و در حال صورت‌حساب»؛ ارسال دوباره یعنی دو کار، دو هزینه و دو فایل ناهمخوان. شاخه ثبت و بسته شد و نقشه با آنچه بود جلو رفت.

همان یک کلیپی که وجود داشت — پنج ثانیه، ۷۲۰p، با واترمارک گوشه — باز هم صحنه‌ی ققنوس شد: واترمارک فریم‌به‌فریم از آسمان بازسازی شد، زمان ۱٫۷۴ برابر شد، و سرِ کلیپ گرم رنگ خورد تا برش از صحنه‌ی اشتعال، ادامه باشد نه پرش.

### ۱۰. دریفت، درزها، و لوگو

سه نقص تا نزدیک نسخه‌ی نهایی زنده ماندند و هر سه درس‌اند نه اتفاق:

- مدت کانتینریِ سگمنت ققنوس با تعداد فریمش نمی‌خواند و همه‌ی صحنه‌های بعدی را **۰٫۱۳۳ ثانیه** جابه‌جا کرد؛
- کارت پنج محور هنوز درزی داشت، آن‌جا که برشِ کامپوزیت‌شده به پس‌زمینه‌ی خودش می‌رسید؛
- لوگو روی همان صحنه‌ای که تاریک شروع می‌شد و روشن تمام می‌شد محو شد، چون انتخاب سیاه یا سفید از روی *میانگین* روشنایی صحنه گرفته شده بود.

به همان ترتیب اصلاح شد: CFR اجباری پیش از الحاق، کامپوزیت یک‌باره‌ی پنل، و نشانِ سفید با سایه در همه‌جا.

### ۱۱. ۸۳ ثانیه

فایل نهایی ۲۴۹۴ فریم است: ۸۳٫۱۳۳ ثانیه، ‎−۱۵ LUFS، نُه صحنه، هشت بلوک گفتار، شش کارت، یک کلیپ ترمیم‌شده، یک پوستر، و هیچ دستِ انسانی روی تایم‌لاین.

هر چیزی در این مخزن از یک گفت‌وگو بیرون آمد. هیچ دستوری کی‌فریم، تایم‌کد یا رشته‌ی فیلتر نبود. کار، تشخیصِ این بود که *چه چیزی* در فریمِ روبه‌رو اشتباه است — و این همان بخشی است که هنوز باید از یک آدم بیاید.
