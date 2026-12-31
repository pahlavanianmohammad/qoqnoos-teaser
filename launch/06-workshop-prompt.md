# New-chat brief — the 3-hour Qoqnoos workshop (syllabus, lesson plan, slides)

Copy everything inside the block into a fresh chat. No prior conversation is needed — the brief points at the repo.

```text
You are building a 3-hour in-person workshop for Mohammad Pahlavanian. You have no prior conversation; everything you need is in this brief and in the repository. Read the docs before doing anything. Do not ask me to re-explain them.

## Who and what

I am Mohammad Pahlavanian (GitHub `pahlavanianmohammad`, website https://pahlavanianmohammad.gt.tc). I mentor and organise at the national «ققنوس» AI content-creation event in Semnan, Iran. I am teaching the accepted participants — content creators, artists, students, non-engineers, zero coding background — how to work with agentic AI in content creation.

The workshop's spine: **you are the director, the agent is the crew.** The running case study is the Qoqnoos teaser I made with QwenWork — an 83-second film, 2494 frames, 9 scenes, 8 voiceover lines, music mix, end card — and the public repo that documents it including everything that broke.

- Repo (local, branch `main`, clean tree, remote `origin` = https://github.com/pahlavanianmohammad/qoqnoos-teaser.git):
  `C:\Users\Mohammad\Documents\QwenWork\2026-12-15\mxolu4x1ink2r2nw\outputs\qoqnoos-teaser`
- Live repo: https://github.com/pahlavanianmohammad/qoqnoos-teaser
- Live site (GitHub Pages, `index.html` at repo root): https://pahlavanianmohammad.github.io/qoqnoos-teaser/
- Film: https://aparat.com/v/nez1sa0 · LinkedIn: https://lnkd.in/p/dFyDq6Ar
- Read these first: `README.md`, `docs/00-start-here.md`, `docs/01-pipeline.md`, `docs/04-decisions.md`, `docs/05-toolchain.md`, `docs/failures.md`, `docs/10-prompts.md`, `docs/11-qwen.md`, `launch/03-video-plan.md`.
- Assets you may reuse in slides: `gallery/` (7 finished frames), `assets/stills/` (10 stills), `assets/overlays/` (cards), `assets/brand/` (logo in white/black/gold/colour), `renders/transitions/` (three transition candidates), `assets/skills/skill-evolution-suggestions.png`.
- Docs are bilingual (English + Persian). All user-facing workshop material must be **Persian-first** with English technical terms in parentheses.

## Hard requirements for the 3-hour session (180 minutes)

1. Total = 180 minutes, laid out as a **general run of show**: 6–9 blocks of roughly 10–30 minutes each, with start–end time ranges (not per-minute scripting). Solid teaching = 120 minutes minimum. State the sum.
2. **Two Q&A sections**: one mid-session (~10 min) and one closing (~15 min).
3. **At least four short exercises**, each completable by a student inside QwenWork in **≤10 minutes**, and each exercise block (instructions + do + check) ≤12 minutes. No long-running tasks: no video renders, no multi-minute image batches, no paid media credits. Everything the students run must be free and local: ffmpeg, Python + Pillow, a text file, `edge-tts` at most.
4. Each exercise comes with the **exact prompt to paste** into QwenWork, the expected result, a 2-minute verification step, and a "if this fails, say this" recovery line.
5. Teaching must start from zero and include, in this order:
   - What agentic AI is versus a chat window (director vs crew; plain language; tools and files; verification).
   - Installing QwenWork on Windows, creating the account, and the **web version with no laptop** — then a side-by-side comparison (install cost, file access, speed, privacy, what each can and cannot do). Verify claims against `docs/11-qwen.md`; no invented pricing or limits; phrase time-sensitive facts as "as of December 2026".
   - Installing the tools the agent will use: Python, ffmpeg, the Persian fonts (Vazirmatn / Digi Hamishe Bold), pip packages, PATH, permissions — and *why* the agent needs them to be installed rather than described.
   - How to prompt an agent: the pattern from the repo (goal, inputs, constraints, verification), plus the "director's notes" habit — I say "the second line sits too close to the rule", the agent measures and fixes.
   - The honest part: what agentic AI gets wrong and how the repo caught it (0.13 s drift, double-composited panel, `zoompan` jitter, a poster that arrived as an 8-page worksheet, `MEDIA_SUBMISSION_UNKNOWN`). Use `docs/failures.md` as the teaching text.
   - The ending: the repo as a reusable memory; skills the agent proposes for itself (`docs/09-skills.md`); how a student can make the agent better next time.
6. Content must lean on QwenWork throughout — this is a QwenWork class, not a generic "AI tools" talk.

## Deliverables — Phase 1 is a proposal, Phase 2 is the build

### Phase 1 (do this first, in this reply): the plan for my approval

Return, in Persian with English headings where natural:
   a) A general run-of-show table — 6–9 blocks, each with a start–end time range (time range · block · what happens in one line · who leads · materials). Check that it sums to 180 and state the sum. No per-minute breakdown; I want the shape, not a teleprompter.
   b) The slide list, numbered, one line each (title + what is on it). Aim for 30–40 slides; no wall-of-text slides.
   c) The four (or more) exercises, each with its exact prompt and expected output.
   d) The two Q&A blocks: the question I should ask to open each one.
   e) Anything you need from me (photos, a logo file, a room/projector detail, the participants' level).

### Phase 2 (only after I say "go"): build it inside the repo

Create `workshop/` in the repo with:
- `syllabus.md` — the approved run-of-show.
- `lesson-plan.md` — per segment: goal, what I say (short), what I show, timing, materials, what to do if it breaks.
- `slides.pptx` — 16:9, Persian RTL, dark-and-gold matching the film (`#0d1220` ground, gold `#e8b96b`, white text; fonts Vazirmatn + Digi Hamishe Bold for the «ققنوس» logotype), speaker notes on every slide with the spoken line and the time budget.
- `exercises.md` — the exercises as above, plus a one-page student handout version.
- `cheatsheet.md` — one printable A4 page: the 8 words, the install steps, three prompt patterns, the verification habit.
- `facilitator-script.md` — my opening 90 seconds verbatim; the running example script; offline fallback if the internet dies (what to demo from local files, what to skip).
- Update `README.md` repo map and `launch/04-status.md`; commit in small commits and push to `main`.

## Coordination and safety

- Another chat may be editing this repo at the same time. Before any push: `git pull --rebase --autostash origin main`. Keep commits small. Host shell works better than a sandbox here (sandbox runs into ACL errors on this machine): use the host shell, e.g.
  `export GIT_ASKPASS="/c/Users/Mohammad/AppData/Local/Temp/qwenwork/askpass_main.sh" GIT_TERMINAL_PROMPT=0` then `git push`.
- A GitHub token for `pahlavanianmohammad` sits at `C:\Users\Mohammad\AppData\Local\Temp\qwenwork\gh_token_main.txt`. Never print it, never commit it.
- Never invent facts about me (titles, numbers, affiliations). Ask or omit.
- Never claim something is built/verified unless you checked it. Render slides to a PDF or PNG and look at them before saying the deck is ready.

## Start now with Phase 1 only.
```
