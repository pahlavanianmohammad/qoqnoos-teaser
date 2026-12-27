# Start here — even if you have never opened a terminal

**از اینجا شروع کنید — حتی اگر هرگز ترمینال باز نکرده‌اید**

This page assumes you have never written code. It explains what I actually did, in the order I did it, and what I would say to the AI at each step. The technical version is in `06-reproduce.md`; you do not need it yet.

**این صفحه فرض می‌کند هرگز کد ننوشته‌اید. همان کاری را توضیح می‌دهد که من کردم، به همان ترتیبی که کردم، و این‌که در هر مرحله به هوش مصنوعی چه می‌گفتم. نسخه‌ی فنی در `06-reproduce.md` است؛ فعلاً لازمش ندارید.**

---

## English

### What you are about to make

A short film — a minute or two — where every image is generated, the voice is generated, and the only thing you bring is the idea and the judgement about what looks wrong.

You will not need: a camera, a microphone, an editing program, or design skills.
You will need: a computer, an internet connection, an AI app that can run tasks, and the patience to look at a frame and say "no, this one is wrong".

### The eight words you need

| word | what it actually means |
|---|---|
| **prompt** | the sentence you type to ask for an image or a piece of text |
| **scene** | one shot in the film — one image, one idea, one line of narration |
| **still** | a generated picture, not moving |
| **overlay** | a transparent picture of text that sits on top of the scene |
| **voiceover (VO)** | the narration you hear |
| **render** | turning all the pieces into a finished video file |
| **frame** | one still image inside a video; 30 of them make one second |
| **cut** | the moment one scene ends and the next begins |

### Step 1 — Write the words before you think about pictures

Open a notes app. Write what the narrator says, in plain sentences. Eight short paragraphs is a good shape for one minute.

Read it out loud. Where you naturally pause, that is where the film will breathe.

> Say to the AI: *"Read this aloud in my language, slowly, and tell me which sentences are too long."*

**What goes wrong:** people write like a brochure. Write like a person explaining something they care about.

### Step 2 — Describe pictures as scenes, not as objects

Instead of "a phoenix", describe a *place and a moment*: the light, the horizon, where the empty space is for the text.

> Say to the AI: *"Make a 16:9 image: a phoenix rising over a dark mountain at dawn, warm light from the left, the lower third empty and calm so I can put text there. No text in the image."*

The last part matters. Generated images are bad at writing — especially Persian. Never ask an image model to spell your title.

**What goes wrong:** the image looks like a poster with fake letters in it. Ask for "no text" every time, and put the words on yourself, later.

### Step 3 — Give the pictures a slow, real move

A still that sits perfectly still looks dead. A still that shakes looks cheap. The fix is a *very* slow push in or out.

> Say to the AI: *"Add a slow zoom, from 100% to 108%, over the whole shot, and make it ease in and out. It must not shake."*

**What goes wrong:** the easy tool jitters. If someone says "it looks shaky", do not accept "it's fine" — make them fix the cause.

### Step 4 — Put the words on screen, one line at a time

Persian text needs a Persian font and right-to-left layout. Ask for the text as a *transparent picture*, then place that picture over the scene.

> Say to the AI: *"Make the title as a transparent PNG, 1920×1080, Persian, right-aligned, and keep it in the lower third."*

**What goes wrong:** text that is bold, huge, *and* coloured. Pick one emphasis per card.

### Step 5 — Make the sound behave

Two tracks: the voice, and music. The music must step back when the voice speaks and come forward when it stops — gently, never a hard cut.

> Say to the AI: *"Lower the music under the narration by about 4 decibels, with a slow release, so it never sounds switched off."*

**What goes wrong:** the music disappears under every sentence. That is a number problem, not a taste problem.

### Step 6 — Assemble, then count

The pieces go together in order. The film should be exactly as long as the narration plus small breaths.

> Say to the AI: *"Put the scenes in order with the narration, and tell me the exact duration in seconds and in frames."*

**What goes wrong:** each piece is a fraction of a second off, and the narrator ends up describing the previous picture. Ask for the frame count, not just the duration.

### Step 7 — Look at frames, not at the film

This is the single habit that made the difference. Watching the video hides small errors; a still frame shows them.

> Say to the AI: *"Export the first frame of each scene and the frame where each cut happens. I want to look at them."*

Then look. Words too close to the edge? Logo invisible? A dark strip behind a line? Say which frame and what is wrong.

### Your first project: thirty seconds, one image, one sentence

Do not start with the film above. Start with:

1. one generated image, 16:9, no text;
2. one sentence of narration, recorded or generated;
3. one title, as a transparent PNG;
4. a slow zoom, a fade in, a fade out.

If those four things look right, you already know how to make the eighty-three-second one. It is the same four things, nine times, with better judgement.

### What nobody tells you

The work is not "asking the AI for a video". The work is **looking at what came back and knowing what is wrong**. That skill is yours, and it improves with every frame you actually inspect.

**فارسی:** کار، «از هوش مصنوعی ویدیو خواستن» نیست. کار این است که به چیزی که برگشته نگاه کنی و بدانی چه چیزی اشتباه است. آن مهارت مالِ خودت است و با هر فریمی که واقعاً نگاه کنی بهتر می‌شود.

---

## فارسی

### چه چیزی می‌خواهید بسازید

یک فیلم کوتاه — یکی دو دقیقه — که همه‌ی تصویرهایش ساخته‌شده است، صدا هم ساخته‌شده، و تنها چیزی که شما می‌آورید ایده و قضاوت است: این‌که بفهمید چه چیزی غلط است.

لازم **ندارید**: دوربین، میکروفن، نرم‌افزار تدوین، یا مهارت طراحی.
لازم **دارید**: یک کامپیوتر، اینترنت، یک اپلیکیشن هوش مصنوعی که بتواند کار انجام دهد، و حوصله‌ی این‌که یک فریم را نگاه کنید و بگویید «نه، این غلط است».

### هشت واژه‌ای که لازم دارید

| واژه | یعنی چه |
|---|---|
| **پرامپت** | همان جمله‌ای که تایپ می‌کنید تا یک تصویر یا متن بگیرید |
| **صحنه** | یک نما در فیلم — یک تصویر، یک ایده، یک خط روایت |
| **تصویر ثابت** | تصویر ساخته‌شده که حرکت ندارد |
| **لایه (اورلی)** | تصویر شفافِ متن که روی صحنه می‌نشیند |
| **گفتار (VO)** | همان روایتی که می‌شنوید |
| **رندر** | تبدیل همه‌ی قطعه‌ها به یک فایل ویدیوی نهایی |
| **فریم** | یک تصویر داخل ویدیو؛ ۳۰ فریم می‌شود یک ثانیه |
| **برش** | جایی که یک صحنه تمام می‌شود و بعدی شروع |

### قدم ۱ — پیش از فکرکردن به تصویر، متن را بنویسید

یک دفترچه باز کنید و بنویسید راوی چه می‌گوید؛ جمله‌های ساده. هشت پاراگراف کوتاه برای یک دقیقه شکل خوبی است.

بلند بخوانید. هر جا طبیعی مکث کردید، همان‌جا فیلم نفس می‌کشد.

> به هوش مصنوعی بگویید: «این را با صدای بلند و آرام بخوان و بگو کدام جمله‌ها زیادی بلندند.»

**چه چیزی خراب می‌شود:** آدم‌ها مثل بروشور می‌نویسند. مثل کسی بنویسید که چیزی را که برایش مهم است توضیح می‌دهد.

### قدم ۲ — تصویر را به‌عنوان «صحنه» توصیف کنید، نه «شیء»

به‌جای «یک ققنوس»، یک *جا و یک لحظه* را توصیف کنید: نور، افق، و جای خالی برای متن.

> به هوش مصنوعی بگویید: «یک تصویر ۱۶:۹ بساز: ققنوسی بر فراز کوهی تاریک در سپیده‌دم، نور گرم از سمت چپ، یک‌سوم پایین خالی و آرام برای متن. بدون هیچ متنی در تصویر.»

بخش آخر مهم است. مدل‌های تصویر در نوشتن — خصوصاً فارسی — بد هستند. هرگز از مدل تصویر نخواهید عنوان شما را بنویسد.

**چه چیزی خراب می‌شود:** تصویر شبیه پوستری می‌شود با حروف قلابی. همیشه «بدون متن» بخواهید و کلمه‌ها را خودتان بعداً بگذارید.

### قدم ۳ — به تصویر یک حرکت آرام و واقعی بدهید

تصویری که کامل بی‌حرکت است مرده به نظر می‌رسد؛ تصویری که می‌لرزد ارزان. راه‌حل، زوم بسیار آرام است.

> به هوش مصنوعی بگویید: «یک زوم آرام از ۱۰۰٪ به ۱۰۸٪ در کل نما، با شروع و پایان نرم. نباید بلرزد.»

**چه چیزی خراب می‌شود:** ابزار راحت، لرزش می‌سازد. اگر کسی گفت «لرزان است»، قبول نکنید که «خوب است»؛ ریشه را درست کند.

### قدم ۴ — کلمه‌ها را خط‌به‌خط روی تصویر بگذارید

متن فارسی به قلم فارسی و چیدمان راست‌به‌چپ نیاز دارد. متن را به‌صورت یک *تصویر شفاف* بخواهید و روی صحنه بگذارید.

> به هوش مصنوعی بگویید: «عنوان را یک PNG شفاف ۱۹۲۰×۱۰۸۰ بساز، فارسی، راست‌چین، در یک‌سوم پایین.»

**چه چیزی خراب می‌شود:** متنی که هم بولد است، هم بزرگ، هم رنگی. برای هر کارت یک اهرم تأکید انتخاب کنید.

### قدم ۵ — صدا را مؤدب کنید

دو مسیر: گفتار و موسیقی. موسیقی وقتی صدا حرف می‌زند عقب بنشیند و وقتی ساکت شد برگردد — نرم، هرگز قطع ناگهانی.

> به هوش مصنوعی بگویید: «موسیقی را زیر روایت حدود ۴ دسی‌بل کم کن، با رهاشدن آرام، طوری که هرگز خاموش به نظر نرسد.»

**چه چیزی خراب می‌شود:** موسیقی زیر هر جمله ناپدید می‌شود. این مسئله‌ی عدد است، نه سلیقه.

### قدم ۶ — قطعه‌ها را بچینید و بشمارید

قطعه‌ها به ترتیب کنار هم می‌نشینند. فیلم باید دقیقاً به‌اندازه‌ی روایت به‌اضافه‌ی نفس‌های کوتاه باشد.

> به هوش مصنوعی بگویید: «صحنه‌ها را با روایت به ترتیب بچین و مدت دقیق را به ثانیه و فریم بگو.»

**چه چیزی خراب می‌شود:** هر قطعه کسری از ثانیه جابه‌جا می‌شود و راوی تصویر قبلی را توصیف می‌کند. تعداد فریم را بخواهید، نه فقط مدت را.

### قدم ۷ — فریم را نگاه کنید، نه فیلم را

همین یک عادت، تفاوت اصلی را ساخت. تماشای ویدیو خطاهای کوچک را پنهان می‌کند؛ فریم ثابت نشانشان می‌دهد.

> به هوش مصنوعی بگویید: «اولین فریم هر صحنه و فریمِ هر برش را خروجی بگیر. می‌خواهم نگاهشان کنم.»

بعد نگاه کنید: متن به لبه چسبیده؟ لوگو دیده نمی‌شود؟ نوار تیره پشت یک خط؟ بگویید کدام فریم و چه چیزی غلط است.

### اولین پروژه‌ی شما: سی ثانیه، یک تصویر، یک جمله

با فیلم ۸۳ ثانیه‌ای شروع نکنید. با این شروع کنید:

۱. یک تصویر ۱۶:۹ بدون متن؛
۲. یک جمله‌ی روایت؛
۳. یک عنوان به‌صورت PNG شفاف؛
۴. یک زوم آرام، یک محو شدن ورود، یک محو شدن خروج.

اگر همین چهار چیز درست به نظر رسید، ساختن نسخه‌ی ۸۳ ثانیه‌ای را هم می‌دانید: همان چهار چیز است، نُه بار، با قضاوت بهتر.