# New-chat brief — the video batch: 45 s announcement, 2-minute tutorial (code + TTS), 6 s side-by-side

Copy everything inside the block into a fresh chat. No prior conversation is needed.

```text
You are producing three short videos for Mohammad Pahlavanian. You have no prior conversation; everything you need is in this brief and in the repository. Read the docs first. Do not ask me to re-explain them.

## Where things are

- Repo (local, branch `main`, remote `origin` = https://github.com/pahlavanianmohammad/qoqnoos-teaser.git):
  `C:\Users\Mohammad\Documents\QwenWork\2026-12-15\mxolu4x1ink2r2nw\outputs\qoqnoos-teaser`
- Live: https://github.com/pahlavanianmohammad/qoqnoos-teaser · https://pahlavanianmohammad.github.io/qoqnoos-teaser/
- Film on Aparat https://aparat.com/v/nez1sa0 · LinkedIn https://lnkd.in/p/dFyDq6Ar · website https://pahlavanianmohammad.gt.tc
- Read first: `README.md`, `docs/01-pipeline.md`, `docs/02-audio.md`, `docs/03-visual-language.md`, `docs/04-decisions.md`, `docs/failures.md`, `docs/10-prompts.md`, `launch/03-video-plan.md`, `launch/04-status.md`.
- Assets on disk: `renders/qoqnoos-teaser-83s.mp4` (1280×720, 83.136 s, 30 fps), `renders/transitions/transition-{A,B,C}*.mp4`, `assets/video/phoenix-5s-720p.mp4`, `assets/stills/*.png` (01-ash, 02-ignition, 03-rise, 03b-phoenix-first-frame, 04-black-gold-CUT, 05-hope, 05b-participation-open, 06-creator, 07-prize, 08-bootcamp), `assets/overlays/*.png` and `assets/overlays/topics-layers/`, `assets/audio/music-bed.mp3` (royalty-free, cleared), `music-ducked-stem.m4a`, `vo-b01..b08.mp3`, `phoenix-roar.wav`, `assets/brand/logo-white.png` / `logo-black.png` / `logo-gold.png` / `logo-colour.png`, `gallery/*.jpg` (7 finished frames), `transcripts/`.
- Fonts: Vazirmatn (Regular/Bold/ExtraBold) in `C:\Users\Mohammad\AppData\Local\Microsoft\Windows\Fonts`, Digi Hamishe Bold for the «ققنوس» logotype, Edge headless is available for HarfBuzz-quality Persian shaping (`msedge.exe --headless`).
- Design language: dark ground `#0d1220`, gold `#e8b96b`, white; 1920×1080 master; Persian RTL; the film's end card is `assets/poster/endcard-1920x1080.png` and `gallery/07-endcard.jpg`.

## What to make — three deliverables, all code-rendered, no new paid media generations

You render everything with ffmpeg + Python (PIL/numpy) from the repo's own assets. Do **not** call any image or video generation model — the film, stills, transitions and music are already there. Motion is built from frames you draw (terminal, timeline, bars, labels) and from sub-pixel float-box crops of stills (never `zoompan`; it jitters — that is the point of one of the clips).

### 1 · `renders/announcement-45s.mp4` — 45.0 s, 1920×1080, 30 fps, H.264 + AAC

The "how this got made" clip, aimed at creators, not engineers. Rough beats (refine them, keep the total at 45 s):
- 0–5 s: hook on the film's title card with the numbers (83 s · 2494 frames · 0 hands on the edit).
- 5–18 s: a dark terminal where a cursor types **real commands from the repo** (the pipeline stages, e.g. `python pipeline/s2_timeline.py`, `python pipeline/s3_render.py`), output lines scrolling.
- 18–28 s: split-screen proof — the `zoompan` jitter (jitter coefficient 0.55–0.76) against the float-box crop (0.10–0.17), with the numbers on screen.
- 28–38 s: the three transitions A / B / C played back-to-back with their names, so people see the choice.
- 38–45 s: end card — repo, Pages URL, Aparat, my logo + name «Mohammad Pahlavanian», «QwenWork» credit.
Audio: the cleared music bed, shaped (fade in 1 s, out 3 s), a soft keyboard tick under the typing if it can be synthesised cleanly; no voiceover unless it genuinely helps — if you add a line, it must pass the same STT check as the tutorial. Persian primary text, small English subline.

### 2 · `renders/tutorial-2min.mp4` — 2:00 max, 1920×1080, 30 fps, H.264 + AAC 48 kHz

The narrated mini-tutorial, replacing the 10-minute screen recording I was going to film. Voiceover is synthesised **on my machine**, not by you:
- Use `edge-tts` (already installed in Python; it is Microsoft's neural read-aloud service). Persian voices available: `fa-IR-DilaraNeural` (female) and `fa-IR-FaridNeural` (male) — pick one and keep it for the whole clip. The Windows SAPI desktop voices on this machine are English/French/Russian only (no Persian) — do not use them. `edge-tts` needs internet; if it fails, retry, and if it still fails tell me instead of shipping a robotic voice.
- Write the narration yourself in Persian (~280–320 words for 2 minutes, conversational, not a spec sheet). Chapters: what this is → the 6 stages of the pipeline (split VO → timeline → render → mix → concat/mux) → the failures cameo (drift, double composite, jitter) → the repo as the memory → call to action (repo, Pages, Aparat). Short sentences; no technical jargon without a plain-language gloss; ZWNJ correct.
- Synthesize at a natural rate, keep each chapter as its own audio file, place them at the planned times, duck the music bed under them (median ~4 dB, never below −14 dB), mix and master to **−16 LUFS integrated, true peak ≤ −1.5 dBTP**.
- **Verify the audio you made**: transcribe the final mixed audio with my local speech-to-text model (I have one, ~90 % accurate) and compare to the script — report word-error-rate and the misheard words; if a word is consistently misheard, fix the script spelling or the TTS pronunciation and re-render. If you cannot find the local STT (it is not in the default Python — no whisper/vosk package there), first search the machine (other Python envs, `*.gguf` models, whisper.cpp, `C:\Users\Mohammad\AppData\Local\Programs`), and if it is still not found, ask me where it is or fall back to QwenWork's own `qwenwork_media_read` transcription of the audio.
- Subtitles: a sidecar `renders/tutorial-2min.fa.srt` and burned-in Persian captions (bottom band, above the logo, max 2 lines, not clipped).
- Picture: code-drawn motion graphics — the terminal typing, a pipeline diagram lighting stage by stage, the real stills and transitions, overlay layers stacking, the waveform of my voice, the 0.13 s drift visualised, end card. Keep the logo bottom-left (60 px, 48 px margins, white version) and my name «Mohammad Pahlavanian» on the end card; never stamp the logo over other text.

### 3 · `renders/side-by-side-6s.mp4` — 6 s, 1920×1080, 30 fps, silent

One frame, four panes, same moment: raw still (`assets/stills/03-rise.png`) → with the overlay applied → graded/finished → the final film frame at the matching timestamp. Labels in Persian + English, a thin gold divider, small logo + name. This is the portable explainer for social; it must read at phone size.

## How to work

- Put the build scripts in `pipeline/` next to the existing stages (`pipeline/tutorial/`, `pipeline/announcement/`), relative paths only, deterministic, re-runnable, and add `make announcement`, `make tutorial`, `make side-by-side` targets.
- Verify before you say it is done: `ffprobe` each file (duration, frames, fps, codecs), inspect at least three frames of each with vision, confirm the SRT timing against the audio, and report measured loudness. Do not report a check you did not run.
- Then add to `renders/`, a short "Watch" block in `README.md` (both languages), update `launch/04-status.md`, commit small and push to `main` from the host shell (sandbox shell hits ACL errors on this machine): `export GIT_ASKPASS="/c/Users/Mohammad/AppData/Local/Temp/qwenwork/askpass_main.sh" GIT_TERMINAL_PROMPT=0`, and `git pull --rebase --autostash origin main` first — another chat may be editing the repo.
- Token at `C:\Users\Mohammad\AppData\Local\Temp\qwenwork\gh_token_main.txt`; never print it, never commit it.
- Ask me before any change of direction, any new paid generation, or anything that needs a claim about me that is not in the repo.

## Order

Start with the side-by-side (smallest), then the tutorial, then the announcement — and show me each one's key frames + numbers before moving on, so I can course-correct early.

## Start now.
```
