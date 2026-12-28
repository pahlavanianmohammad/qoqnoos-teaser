# Where this project stands — 28 December 2026

**وضعیت پروژه — ۷ دی ۱۴۰۵**

A one-page answer to "what is live, what is left". Update the table at the top whenever something ships.

---

## Live now / منتشرشده

| Where | Link | Language | Status |
|---|---|---|---|
| Aparat | <https://aparat.com/v/nez1sa0> | فارسی | ✅ published |
| LinkedIn | <https://lnkd.in/p/dFyDq6Ar> | English | ✅ published |
| GitHub repo | <https://github.com/pahlavanianmohammad/qoqnoos-teaser> | both | ✅ pushed — 111 files, `main` |
| GitHub Pages | <https://pahlavanianmohammad.github.io/qoqnoos-teaser/> | both | ✅ live, built from `main` / root |
| Release `v1.0.0` with the MP4 | <https://github.com/pahlavanianmohammad/qoqnoos-teaser/releases/tag/v1.0.0> | — | ✅ published, 720p MP4 attached |
| GitHub profile | <https://github.com/pahlavanianmohammad> | both | ✅ profile README, bio, website link |
| Personal website | <https://pahlavanianmohammad.gt.tc> | — | ✅ linked from the site header and footer, the top of `README.md`, and the profile |
| Telegram channel | two posts in `telegram-posts-2026-12-20.docx` | فارسی | ⬜ to post |

Both published links are already wired into the site and the README: the hero buttons, a "where the film lives" section, and the footer of `index.html`, plus the "Start where you are" bullets at the top of `README.md`.

هر دو لینک منتشرشده از قبل در سایت و README قرار گرفته‌اند: دکمه‌های بالای صفحه، بخش «این فیلم کجا زندگی می‌کند»، و فوتر `index.html`، به‌اضافه‌ی فهرست بالای `README.md`.

---

## What is left, in order

### 1. Put the repo on GitHub — ✅ done (27 December 2026)

Pushed from the local repository to `main` (111 files, 112.8 MB): code, docs, prompts, overlays, stills, audio and the 720p HandBrake render. Repository description, topics, homepage and Discussions are set; Pages is built from `main` / root and serving; release `v1.0.0` carries `qoqnoos-teaser-83s.mp4` as an asset. The manual route in `01-github.md` stays as a reference for anyone rebuilding it.

Verified live: the Pages URL returns 200 with both languages, the embedded film streams (9,056,639 bytes), and the `docs/`, `gallery/` and `assets/` links resolve.

Done on the repo (28 December 2026): the pinned "What broke" issue (#1) points at `docs/failures.md` and `docs/failures.fa.md`.

### 2. GitHub profile and personal website — ✅ done (28 December 2026)

- Profile README: <https://github.com/pahlavanianmohammad/pahlavanianmohammad> — who I am, the Qoqnoos teaser, links, and what I'm exploring, in Persian and English.
- Bio and website link set on the profile.
- The personal website <https://pahlavanianmohammad.gt.tc> is linked from the header and footer of the Pages site in both languages, from the top of `README.md`, and from the profile. Repo About → Website stays the Pages site.
- The older repos' descriptions and topics were filled in, `smtp-alert-engine`'s garbled description was fixed, and the two dead homepages (`pahlavanianazaduni.github.io`) now point at `pahlavanianmohammad.github.io`.

Two settings have no API and take one click each on GitHub:

- **Profile pins:** Profile → Customize your pins → pick `qoqnoos-teaser` first, then `Hamareh-AI-Internship-04`, `MIS-AAICE-Tps_collection_system`, `smtp-alert-engine`, `Computer-Networks-Lab`, `computer-networks-notes`.
- **Social preview:** repo → Settings → General → Social preview → Upload `gallery/01-title.jpg`.

### 3. Post the two Telegram posts

Copy from `telegram-posts-2026-12-20.docx`, not from the markdown. Video first with the short caption, then the text post, then pin the text post. Add the Aparat link under the video if you want a second door for people who prefer Aparat.

### 4. After GitHub is up — put the repo link under the existing posts

- Edit the Aparat description to add the repo and the Pages URL at the top (the copy already mentions them; make sure the URLs match the live ones).
- Edit or comment on the LinkedIn post with the repo + Pages links.

### 5. Optional, still open

- The 45-second announcement video and the 8-minute tutorial described in `03-video-plan.md`.
- The "side-by-side" clip: raw still → graded → overlay → final, same timestamp (the most portable six seconds of this project).
- Pin a Telegram post linking to the tutorial when it exists.

---

## Measured facts worth keeping visible

- Film: 83.13 s, 2494 frames, 30 fps, −15.29 LUFS. Committed render is the 720p HandBrake encode (1280×720, 9.0 MB); the 1080p master (63.8 MB) comes out of the pipeline.
- 13 documented failures with fixes: `docs/failures.md` (EN) and `docs/failures.fa.md` (FA).
- The poster, the logo, the voice and the music terms are recorded in `LICENSE.md` and `assets/ATTRIBUTION.md` / `assets/audio/MUSIC-LICENCE.md`.
