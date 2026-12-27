# Visual language

**زبان بصری**

There was no art director. The look had to be decided by rule, written down, and then obeyed by code — otherwise every scene would drift.

**کارگردان هنری نبود. ظاهر فیلم باید با قاعده تصمیم گرفته می‌شد، نوشته می‌شد، و بعد کد به آن گردن می‌گذاشت — وگرنه هر صحنه جایی دیگر می‌رفت.**

---

## English

### Type

Everything is set in **Noto Naskh Arabic** — Bold for the name and card headings, Regular for body lines. It is a text face, not a display face, and that is the point: at 1080p, in motion, a naskh that is *readable* beats a display face that is *dramatic*. It also has complete Persian coverage, correct joining, and diacritic positioning that survives being rasterised at 44 px.

Hierarchy is three levels wide, not five:

| level | what it does | where |
|---|---|---|
| the name | fills the frame, once | «ققنوس», title card |
| the claim | one line, no sub-clause | «رویداد ملی تولید محتوا با هوش مصنوعی» |
| the detail | a list, a date, a number | five axes, prize, deadline |

Nothing in the film is bold *and* large *and* coloured. Emphasis is one lever at a time.

### Geometry, measured

Every overlay is a **full 1920 × 1080 RGBA canvas**, never a crop. That is not a style choice, it is the fix for the worst bug in the build: a pre-cropped strip carries its origin with it, and if you paste it at the animation offset instead of its real `y`, five lines land on top of each other at the top of the frame (`failures.md#9`).

Measured from the committed cards:

| card | content box | note |
|---|---|---|
| `01-title.png` | x 33 → 1887, y 175 → 948 | name + framing band |
| `02-tagline.png` | y 584 → 1080 | lower third, full width |
| `05-open.png` | y 584 → 1080 | lower third |
| `04-prize.png` | y 584 → 1080 | lower third |
| `07-bootcamp.png` | y 563 → 1080 | lower third, slightly taller |
| `topics-layers/06-txt1.png` | x 1168 → 1772, y 338 → 383 | one axis line: 604 × 45 px |

The lower third starts at **y = 584** on four of the seven cards. That constant is why the film feels typeset rather than decorated: the eye learns where the words live and stops hunting for them.

The five axes are the exception — they sit on the right, in the upper half, because the shot behind them has its subject low and left. Type follows the picture; the picture is never moved to make room for type.

### Colour

Three colours, and the third one is almost black:

```
gold        rgb(255, 196, 118)     the name, the rule, the highlight
amber       rgb(255, 168, 92)      bloom and warm grade only
near-black  rgb( 11,  11,  12)     panels, at 253/255 alpha
```

The gold is sampled from the poster's phoenix, not invented. It appears at full strength exactly twice: on the name, and on the deadline. Everything else is white, at 100 % or 78 % alpha.

Semi-transparent panel: **alpha 253, composited once.** Any surface that is less than opaque is not idempotent; composite it twice and it darkens. This is the entire cause of the "strips" bug, and the reason the five-axes card is six layers (one panel, five text sprites) instead of one animated crop.

### Movement

One move, used six times: a slow push or pull, 1.03 → 1.20 zoom, eased with a smoothstep so it starts and stops at zero velocity.

| scene | zoom | why |
|---|---|---|
| s1a ash | 1.03 → 1.08 | barely there; the title does the work |
| s1b ignition | 1.12 → 1.04 | pull back as the line lands |
| s3 creator | 1.09 → 1.02 | settle on the face |
| s4 axes | 1.05 → 1.13 | the longest push, 23 s, to keep a static card alive |
| s5 open | 1.20 → 1.10 | tightest start, releases on «بال‌هایتان را باز کنید» |
| s8 end card | 1.00 → 1.035 | almost still; it is a poster, not a shot |

The push is computed with float crop boxes in Pillow. `zoompan` would quantise it per frame and the result reads as camera shake — this was the first note that came back from review, and the fix is the one thing in this build most worth copying.

No parallax, no particles, no light leaks, no glitch. The one exception is the whip at the phoenix cut: 70 px smear across 45 frames, with a warm grade on the incoming shot so the orange-to-cyan jump is bridged rather than hidden.

### The mark

The logo is the organiser's monogram — an angular M/P with circular nodes, drawn to sit on a dark ground.

- **White only**, 96 px tall, at `(52, H − 140)`.
- **A 5 px, 55 % shadow**, offset 2 px, so it holds on mid-tones as well as darks.
- **Never chosen from average luminance.** The one scene that starts dark and ends bright made the black mark vanish; the rule is now *pick the colour from the darkest frame of the shot*.

The black file stays in `assets/brand/` for genuinely light frames. It is not used in this film.

---

## فارسی، در یک نگاه

**قلم.** همه‌چیز با **Noto Naskh Arabic** نشسته است: بولد برای نام و تیتر کارت‌ها، رگولار برای متن. یک قلم متنی است، نه نمایشی — و همین مقصود است: در ۱۰۸۰p و در حرکت، نسخِ *خوانا* از نمایشیِ *پرطمطراق* بهتر است. پوشش کامل فارسی، اتصال درست حروف، و اعرابی که در ۴۴ پیکسل هم سر جایش می‌ماند.

**هندسه.** هر لایه یک بوم کامل ۱۹۲۰×۱۰۸۰ است، هرگز یک برش. این انتخاب سلیقه‌ای نیست؛ راه‌حل بدترین باگ پروژه است: برشِ آماده، مبدأ خودش را با خود می‌آورد و اگر در جای انیمیشن چسبانده شود، پنج خط روی هم در بالای کادر می‌افتند.

سه‌چهارم کارت‌ها یک ثابت دارند: یک‌سوم پایین از **y = ۵۸۴** شروع می‌شود. همین ثابت است که فیلم را «صفحه‌آرایی‌شده» نشان می‌دهد، نه «تزئین‌شده». پنج محور استثناست و در راست و نیمه‌ی بالا می‌نشیند، چون سوژه‌ی تصویر پایین و چپ است. متن از تصویر تبعیت می‌کند؛ تصویر برای متن جابه‌جا نمی‌شود.

**رنگ.** سه رنگ: طلایی ‎rgb(255,196,118) که از ققنوسِ پوستر برداشته شده، کهربایی ‎rgb(255,168,92) فقط برای بلوم و گرید گرم، و مشکیِ نزدیک به سیاه برای پنل‌ها با آلفای ۲۵۳. پنل نیمه‌شفاف **یک بار** کامپوزیت می‌شود؛ دو بار یعنی تیره‌تر شدن، و همین دلیل شش‌لایه بودن کارت پنج محور است.

**حرکت.** یک حرکت، شش بار: زوم آرام ۱٫۰۳ تا ۱٫۲۰ با smoothstep که با سرعت صفر شروع و تمام می‌شود. بدون پارالاکس، بدون ذره، بدون نشتی نور. تنها استثنا، شلاقِ برش ققنوس است: محوشدگی افقی ۷۰ پیکسلی در ۴۵ فریم، با گرید گرم روی نمای ورودی.

**نشان.** لوگو فقط سفید، ۹۶ پیکسل ارتفاع، در ‎(52, H−140)، با سایه‌ی ۵ پیکسلی و ۵۵ درصدی. رنگش هرگز از میانگین روشنایی صحنه انتخاب نمی‌شود؛ از تاریک‌ترین فریم نما.
