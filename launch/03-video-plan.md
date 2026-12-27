# The video plan — and where else this can go

**نقشهٔ ویدیو — و جاهای دیگری که این کار می‌تواند برود**

Do not make one video that tries to be both an announcement and a tutorial. They have different jobs, different lengths, and different audiences. Make two, in this order.

**یک ویدیو نسازید که هم اعلام باشد هم آموزش. دو ویدیو بسازید، به همین ترتیب.**

---

## Video A — the 45-second announcement

**Job:** stop the scroll and send people to the repo.
**Where:** Telegram (as a second, later post), Aparat as a short, Instagram/Shorts if you re-render vertical.
**Format:** 1920×1080, 45 s, Persian VO or no VO with on-screen type. Music: the same bed, low.

| time | picture | sound / type |
|---|---|---|
| 0:00–0:03 | black, a cursor blinking in a terminal | silence |
| 0:03–0:07 | the title card from the film (master 0:00–0:06) | «این تیزر را هیچ‌کس تدوین نکرد» |
| 0:07–0:15 | three hard cuts: phoenix (0:18), five axes (0:38), end card (1:19) | the film's own audio, no narration |
| 0:15–0:24 | screen capture: `data/timeline.json` scrolled at speed, the 2494 numbers flying past | keystrokes |
| 0:24–0:33 | split screen: `zoompan` jitter left, float-crop smooth right | «همین یک تفاوت» |
| 0:33–0:40 | the strips bug, then the fix, one second each | a single low hit |
| 0:40–0:45 | end card: repo URL + «آموزش کوتاه، به‌زودی» | bed fades |

Capture notes: record the terminal at 1080p with the font at ~18 pt, window maximised, and a clean prompt. If your Windows username is visible and you would rather it were not, use a plain `PS>` prompt in a fresh window rather than blurring.

---

## Video B — the tutorial, 8 minutes

**Job:** teach the method well enough that someone can rebuild it.
**Where:** Aparat (primary), YouTube, and a link from the repo README.
**Shape:** screen recording + Persian VO. No face needed. No music under technical sections — it competes with the numbers.

| chapter | what is on screen | what you say |
|---|---|---|
| 0:00 cold open | 8 seconds of the finished film, then freeze on the title card | "هیچ تدوینگری، هیچ دوربینی، هیچ آرشیوی." |
| 0:35 the constraint | the poster, the brief, a blank timeline | why the film had to be built, not shot |
| 1:20 the five stages | `docs/01-pipeline.md` diagram, then `pipeline/` in the editor | one sentence per stage, no code yet |
| 2:10 the voice | run `s1_split_vo.py`; show the 105 s WAV, then eight blocks appearing | one take, split by silence, 105 → 71 s |
| 3:20 the move | the jitter A/B, then `frame_at()` and the `box=` call | the single most useful minute in the video |
| 4:40 the type | `assets/overlays/`, then the six-layer topics card | full-frame canvas, one composite, lower third at 584 |
| 5:50 the mix | the duck numbers, then `s4_mix.py --stem` running | 9.3 → 4.3 dB, measured not felt |
| 6:50 the failures | a fast roll of the thirteen headlines; stop on two | "همه‌شان با یک فریم پیدا شدند" |
| 7:30 the repo | README, the release, the skill panel screenshot | how to run it; what the agent proposed next |
| 8:10 close | end card, repo URL | what you would do differently |

**Assets to capture before you record** (10 minutes of prep that saves an hour of editing):

- [ ] `data/timeline.json` open, scrolled top-to-bottom once, slowly, then again fast.
- [ ] Terminal run of `python pipeline/s1_split_vo.py` — the eight blocks printing.
- [ ] The jitter A/B: render two 3-second clips of the same still, one with `zoompan`, one with the float crop, and put them side by side. This is the clip people will share.
- [ ] The strips bug: the old card, then the six-layer card, at 2× zoom on the seam.
- [ ] `before-after/01-still-then-frame.jpg` full screen.
- [ ] `assets/skills/skill-evolution-suggestions.png` full screen.
- [ ] The 480p phone playback, filmed with a phone, for the "it survives compression" beat.

**What not to do:** do not call it "magic"; do not claim the AI did it alone (it did not — you decided every wrong frame); do not put music under the numbers; do not exceed 10 minutes. The value is density, not length.

---

## Where else this can go

Ordered by payoff per hour of work, not by how impressive it sounds.

| # | move | effort | why it works |
|---|---|---|---|
| 1 | **Release asset + topics + social preview** | 10 min | without these the repo is invisible; with them it is findable |
| 2 | **Telegram film post + pinned story** | 30 min | your own audience, already subscribed |
| 3 | **Aparat page** | 30 min | the Persian page that search engines keep |
| 4 | **X thread: one failure per post** | 1 h | the 0.133 s drift is a genuinely shareable fact |
| 5 | **r/ffmpeg post** | 20 min | the only audience that will *use* the BOM and CFR findings |
| 6 | **LinkedIn post, English** | 20 min | proof of capability for clients and employers |
| 7 | **The 8-minute tutorial** | 1 day | converts viewers into builders, and builders into stars/forks |
| 8 | **Publish the skill on its own** | 1 h | `skills/persian-rtl-video-overlays/` as a standalone repo — discovery through a different door |
| 9 | **9:16 vertical re-render** | 3 h | Shorts/Reels reach; must be re-rendered, not cropped — the type sits in the lower third |
| 10 | **LinkedIn carousel, 8 slides** | 2 h | one failure per slide; the format people actually swipe |
| 11 | **Show HN** | 30 min | angle: "an 83-second teaser built as a deterministic pipeline", not "AI made a video" |
| 12 | **A 20-minute talk** | 1 week | university or AI meetup; the failures make the best slides |
| 13 | **Awesome-list PRs** | 30 min | `awesome-ffmpeg`, `awesome-generative-ai` — slow, permanent |
| 14 | **A retrospective post, two weeks on** | 1 h | "what I would do differently" is the post that ages best |

### A two-week calendar

| day | what goes out |
|---|---|
| **0** | repo public · Telegram film + story · Aparat page |
| **1** | LinkedIn (English) · X thread |
| **3** | one image post: before/after, from the repo |
| **5** | r/ffmpeg · Show HN |
| **7** | the tutorial |
| **10** | LinkedIn carousel · Telegram post about the tutorial |
| **14** | retrospective: what broke, what I would change |

### Three ideas worth more than they look

**Publish the skill, not just the repo.** The overlay skill is useful to anyone making Persian video, and it enters a different index than a video project does. It also proves the "it writes its own next instructions" claim with a file rather than a paragraph.

**Make the jitter comparison a standalone 6-second clip.** It is the single most portable artefact here: no context needed, no Persian, no repo. Post it wherever video people are, with one line: "left is `zoompan`, right is a float crop."

**Offer the pipeline as a template.** A `cookiecutter`-style "teaser from stills + a voice track" starter would let someone else run the five stages on their own material in an afternoon. That is how a project becomes a tool.

### What to watch

Not stars. Watch **release downloads** (someone wanted the file), **forks or clones** (someone wanted the pipeline), **Aparat retention at 60 s** (did the five-axes card hold them), and **Telegram forwards** (did the story travel). Stars are a vanity metric; a fork with a changed `config.py` is a user.

---

## فارسی، در یک نگاه

**دو ویدیو، نه یکی.** یک اعلام ۴۵ ثانیه‌ای که فقط می‌خواهد اسکرول را متوقف کند و به مخزن بفرستد؛ و یک آموزش ۸ دقیقه‌ای که روش را یاد می‌دهد. در اعلام، سه برش از خود فیلم و یک اسکرین‌کپچر از `timeline.json` کافی است. در آموزش، مهم‌ترین دقیقه، مقایسهٔ لرزش `zoompan` با برش اعشاری است — همان کلیپ کوتاه را جدا هم منتشر کنید.

**آماده‌سازی پیش از ضبط:** اسکرول `timeline.json`، اجرای `s1`، کلیپ A/B لرزش، درز کارت پنج‌محور، تصویر before/after، و اسکرین‌شات پنل مهارت‌ها. ده دقیقه آماده‌سازی، یک ساعت تدوین را صرفه‌جویی می‌کند.

**به‌ترتیب بازده:** انتشار نسخه با فایل فیلم و تاپیک‌ها، پست تلگرام، صفحهٔ آپارات، رشتهٔ توییتر (یک شکست در هر پست)، ردیت ffmpeg، لینکدین، آموزش، انتشار جداگانهٔ مهارت، نسخهٔ عمودی، کاروسل لینکدین، Show HN، یک ارائهٔ بیست‌دقیقه‌ای، و در پایان بازنگری «چه کار دیگری می‌کردم».

**چه چیزی را بشمارید:** دانلود نسخهٔ انتشار، فورک، ماندگاری آپارات در ثانیهٔ ۶۰، و فوروارد تلگرام. ستاره معیار نمایشی است؛ فورکی که `config.py` را عوض کرده، کاربر است.