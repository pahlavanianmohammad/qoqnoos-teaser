# Eight decisions

**هشت تصمیم**

Each entry: what was chosen, what was rejected, and the test that settled it. If a decision cannot be tested, it is not written here.

**هر مورد: چه انتخاب شد، چه رد شد، و چه چیزی تصمیم را قطعی کرد. تصمیمی که آزمون‌پذیر نباشد، اینجا نیست.**

---

## English

### 1. 83 seconds, not 57

**Chosen:** nine scenes, 2494 frames.
**Rejected:** the first cut, 57 s, which "felt like a teaser".
**Test:** the arithmetic. The narration, trimmed to its natural pauses, is **71.14 seconds**. A 57-second cut cannot hold it without deleting lines — and the lines it would have to delete are the axes, the prize, or the deadline.
**Rule:** a teaser is short because it withholds *explanation*, not *information*. Name, claim, five axes, prize, bootcamp, deadline. That is the minimum that lets someone decide — and here it measures 83 seconds, not 60.

### 2. Stills with a real camera move, not more generated video

**Chosen:** nine generated stills, pushed and pulled in Python; one five-second clip.
**Rejected:** generating nine video shots.
**Test:** two video jobs were submitted and both returned `MEDIA_SUBMISSION_UNKNOWN` — transport failure, no task ID. Not retried (see decision 8). The stills path was already proven and, crucially, frame-exact.
**Rule:** when the expensive path is unavailable, the cheap path must already be good enough to ship. Here it was — because the move is real motion, not a slideshow.

### 3. A five-axes card instead of a montage

**Chosen:** one 23.77-second card, five lines revealed on the narrator's pauses.
**Rejected:** five quick cuts, one per axis.
**Test:** contact sheets of both. The montage needed five more images that did not exist and read as a list of unrelated pictures; the card put the event's actual content on screen, in the order the narrator says it.
**Rule:** the longest scene in a one-minute film can be the one with no picture in it, if the words are the content.

### 4. Cut the oil-derricks scene

**Chosen:** nothing on screen for the "black gold" axis.
**Rejected:** a generated scene of derricks and a falling oil droplet.
**Test:** the axis appears in narration at 00:44. Every visual metaphor tried for it was either a stock cliché or a political statement the film does not make. It was cut, and the prizes scene was moved up.
**Rule:** if a metaphor needs explaining, it is not a metaphor. Cut it and let the voice carry it.

### 5. Transition C, the whip

**Chosen:** 70 px horizontal smear over 45 frames, warm grade on the incoming shot.
**Rejected:** A (gold bloom) and B (light wipe).
**Test:** all three rendered at full length and watched back to back. A was beautiful and dissolved the phoenix into haze. B read as a slide change. C had a direction and hid the orange-to-cyan clash.
**Rule:** a transition is judged on what it does to the *next* shot, not on how it looks alone.

### 6. White logo, with a shadow

**Chosen:** white mark everywhere, 5 px / 55 % shadow.
**Rejected:** black on light scenes, white on dark — the "correct" approach.
**Test:** luminance sampling at the logo's corner across all nine scenes. One scene measured 10–57: black mark on near-black. The average-based choice had picked black for it.
**Rule:** pick a logo colour from the darkest frame of the shot, never the average — and give a white mark a shadow, which buys every background for one composite.

### 7. −15 LUFS, and a duck you can measure

**Chosen:** −15 LUFS integrated, duck median 4.3 dB, worst 13.6 dB.
**Rejected:** −14 LUFS (louder, but it eats the headroom the roar needs at the cut) and −18 (below what a phone speaker reproduces at all).
**Test:** the destination. This film is watched on a phone, in a feed, before it is watched anywhere else; −15 is the common target for that, and it left the roar intact. The shipped master measures −15.29.
**Rule:** loudness is a delivery decision, not an artistic one — pick the number the destination implies, then hit it exactly.

### 8. Do not retry an unknown

**Chosen:** record the failure, close the branch, change the plan.
**Rejected:** resubmitting the video jobs "to see if it works this time".
**Test:** none is possible — that is the point. `MEDIA_SUBMISSION_UNKNOWN` with `http_status: 0` and no task ID may mean "never queued" or "queued and billing now". A blind retry risks two jobs, two charges, and two assets that do not match.
**Rule:** distinguish *failed* from *unknown*. Failures are retried; unknowns are escalated to a human. A pipeline that treats them the same will eventually double-charge someone.

---

## فارسی، در یک نگاه

۱. **۸۳ ثانیه، نه ۵۷.** حساب، تصمیم را گرفت: روایتِ با مکث‌های طبیعی ۷۱٫۱۴ ثانیه است و در ۵۷ ثانیه جا نمی‌شود، مگر با حذف خط‌ها — و خطی که حذف می‌شود یا محورهاست یا جایزه یا مهلت. تیزر کوتاه است چون *توضیح* را نگه می‌دارد، نه *اطلاعات* را.

۲. **تصاویر ثابت با حرکت واقعی، نه ویدیوی بیشتر.** دو کار تولید ویدیو با خطای انتقال برنگشتند و دوباره فرستاده نشدند. مسیر تصاویر ثابت از قبل اثبات شده و — مهم‌تر — فریم‌دقیق بود.

۳. **کارت پنج محور، نه مونتاژ.** ۲۳٫۷۷ ثانیه، پنج خط روی مکث‌های راوی. طولانی‌ترین صحنه‌ی یک فیلم یک‌دقیقه‌ای می‌تواند صحنه‌ای باشد که تصویری در آن نیست، اگر کلمه‌ها خودِ محتوا باشند.

۴. **صحنه‌ی دکل‌های نفت حذف شد.** هر استعاره‌ای برای «طلای سیاه» یا کلیشه بود یا موضع‌گیری‌ای که فیلم نمی‌کند. محور در روایت می‌ماند؛ تصویر لازم ندارد.

۵. **انتقال C، شلاق.** A (بلوم طلایی) ققنوس را در مه حل می‌کرد؛ B (وایپ نوری) مثل عوض کردن اسلاید بود؛ C جهت داشت و تضاد نارنجی‌به‌فیروزه‌ای را می‌پوشاند.

۶. **لوگوی سفید با سایه.** انتخاب سیاه/سفید بر پایه‌ی میانگین روشنایی، روی صحنه‌ای که تاریک شروع می‌شد شکست خورد (روشنایی ۱۰ تا ۵۷). قاعده: از تاریک‌ترین فریم.

۷. **‎−۱۵ LUFS.** مقصد، تصمیم را گرفت: این فیلم اول روی گوشی و در فید دیده می‌شود. ‎−۱۴ هدفرومِ غرش را می‌خورد و ‎−۱۸ زیر بلندگوی گوشی گم می‌شود. مستر منتشرشده ‎−۱۵٫۲۹ اندازه می‌گیرد.

۸. **کار نامعلوم را دوباره نفرست.** «ناموفق» با «نامعلوم» یکی نیست. اولی را می‌شود دوباره فرستاد؛ دومی باید به آدم برسد.
