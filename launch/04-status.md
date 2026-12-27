# Where this project stands — 22 December 2026

**وضعیت پروژه — ۲ دی ۱۴۰۵**

A one-page answer to "what is live, what is left". Update the table at the top whenever something ships.

---

## Live now / منتشرشده

| Where | Link | Language | Status |
|---|---|---|---|
| Aparat | <https://aparat.com/v/nez1sa0> | فارسی | ✅ published |
| LinkedIn | <https://lnkd.in/p/dFyDq6Ar> | English | ✅ published |
| GitHub repo | <https://github.com/pahlavanianmohammad/qoqnoos-teaser> | both | ⬜ not pushed yet — see `01-github.md` |
| GitHub Pages | <https://pahlavanianmohammad.github.io/qoqnoos-teaser/> | both | ⬜ after the repo is public |
| Telegram channel | two posts in `telegram-posts-2026-12-20.docx` | فارسی | ⬜ to post |
| Release `v1.0.0` with the MP4 | repo → Releases | — | ⬜ after push |

Both published links are already wired into the site and the README: the hero buttons, a "where the film lives" section, and the footer of `index.html`, plus the "Start where you are" bullets at the top of `README.md`.

هر دو لینک منتشرشده از قبل در سایت و README قرار گرفته‌اند: دکمه‌های بالای صفحه، بخش «این فیلم کجا زندگی می‌کند»، و فوتر `index.html`، به‌اضافه‌ی فهرست بالای `README.md`.

---

## What is left, in order

### 1. Put the repo on GitHub

The exact steps are in `01-github.md` (GitHub Desktop route, plus a terminal route and a troubleshooting table). The short version:

1. GitHub Desktop → **File ▸ Add local repository…** → this folder → **create a repository here instead** → name `qoqnoos-teaser`, *Initialize with a README* **unchecked** → **Create repository**.
2. Commit (summary is suggested in `01-github.md`), then **Publish repository** with *Keep this code private* **unchecked**.
3. On the repo page: **About ▸ ⚙️** → description from `01-github.md`, topics, social preview `gallery/01-title.jpg`.
4. **Releases ▸ Draft a new release** → tag `v1.0.0`, attach `renders/qoqnoos-teaser-83s.mp4`, publish.
5. **Settings ▸ Pages** → Deploy from a branch → `main` / `/ (root)` → Save. Wait a minute, then put `https://pahlavanianmohammad.github.io/qoqnoos-teaser/` in **About ▸ ⚙️ ▸ Website**.
6. **Issues ▸ New issue** → "What broke, and what I would do differently" → link `docs/failures.md` → **Pin issue**.

Check: open the Pages URL in a private window; press play once; switch to English and refresh (the choice should stick).

### 2. Post the two Telegram posts

Copy from `telegram-posts-2026-12-20.docx`, not from the markdown. Video first with the short caption, then the text post, then pin the text post. Add the Aparat link under the video if you want a second door for people who prefer Aparat.

### 3. After GitHub is up — put the repo link under the existing posts

- Edit the Aparat description to add the repo and the Pages URL at the top (the copy already mentions them; make sure the URLs match the live ones).
- Edit or comment on the LinkedIn post with the repo + Pages links.

### 4. Optional, still open

- The 45-second announcement video and the 8-minute tutorial described in `03-video-plan.md`.
- The "side-by-side" clip: raw still → graded → overlay → final, same timestamp (the most portable six seconds of this project).
- Pin a Telegram post linking to the tutorial when it exists.

---

## Measured facts worth keeping visible

- Film: 83.13 s, 2494 frames, 30 fps, −15.29 LUFS. Committed render is the 720p HandBrake encode (1280×720, 9.0 MB); the 1080p master (63.8 MB) comes out of the pipeline.
- 13 documented failures with fixes: `docs/failures.md` (EN) and `docs/failures.fa.md` (FA).
- The poster, the logo, the voice and the music terms are recorded in `LICENSE.md` and `assets/ATTRIBUTION.md` / `assets/audio/MUSIC-LICENCE.md`.
