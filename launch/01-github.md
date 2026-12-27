# Put this repository on GitHub — exact steps

**گذاشتن این مخزن روی گیت‌هاب — قدم‌به‌قدم**

Your machine: **git 2.47.1** installed, identity set (`pahlavanianmohammad` / `pahlavanianmohammad@gmail.com`), **GitHub Desktop** installed, and `gh` (the CLI) is **not** installed. So the shortest path is Desktop. The terminal path is below it, and needs no new software.

**روی این سیستم: git نصب است و هویت تنظیم شده، GitHub Desktop هم نصب است، اما `gh` نصب نیست. کوتاه‌ترین راه، Desktop است؛ راه ترمینال هم پایین‌تر آمده و نرم‌افزار جدیدی نمی‌خواهد.**

---

## Path A — GitHub Desktop (recommended, about six clicks)

### 1. Add the folder as a repository

GitHub Desktop → **File ▸ Add local repository…** → **Choose…** → select

```
C:\Users\Mohammad\Documents\QwenWork\2026-12-15\mxolu4x1ink2r2nw\outputs\qoqnoos-teaser
```

Desktop will say *"This directory does not appear to be a Git repository. Would you like to create a repository here instead?"* → click that link.

- **Name:** `qoqnoos-teaser`
- **Local path:** leave as is (`…\outputs`)
- **Description:** the line from `docs/08-publish.md`
- Leave *Initialize with a README* **unchecked** — the folder already has one, and a second would collide.

Click **Create repository**. Desktop now shows ~101 files as untracked.

> If the file list looks like **more than 101** or includes `build/`, stop: the `.gitignore` is not being read. Delete the repo entry in Desktop (it does not delete files), and use Path B, where you can see exactly what is staged.

### 2. First commit

- **Summary:** `Qoqnoos teaser: 2494-frame build, pipeline, and production record`
- **Description** (optional): `83 s national event teaser, a five-stage ffmpeg pipeline, the audio graph, and thirteen documented failures.`
- Click **Commit to main**.

This writes ~113 MB into `.git` and takes a minute or two on a laptop. That is normal: the stills, the overlays and the transparency layers are PNG, and the video is 9 MB.

### 3. Publish

Click **Publish repository** (top bar).

- **Name:** `qoqnoos-teaser`
- **Description:** `Agentic AI Video Mastering — an 83-second event teaser, built end-to-end by an agentic AI, with every prompt and failure written down.`
- **Uncheck** *Keep this code private* if you want it public.
- **Publish repository**.

Done. The repo is live at `https://github.com/pahlavanianmohammad/qoqnoos-teaser`.

### 4. Five minutes of settings that decide whether anyone finds it

On the repo page, in this order:

| where | what |
|---|---|
| ⚙️ next to **About** | paste the description above; **Topics:** `ffmpeg` `video-production` `agentic-ai` `text-to-speech` `persian` `motion-graphics` `deepseek` `gemini-tts` |
| **About ▸ ⚙️ ▸ Social preview** | upload `gallery/01-title.jpg` (1280×720) |
| **Releases ▸ Draft a new release** | tag `v1.0.0`, title `The film`, attach `renders/qoqnoos-teaser-83s.mp4`, publish |
| **Issues ▸ New issue** | title *"What broke, and what I would do differently"*, body: link `docs/failures.md`; then **Pin issue** |
| **Settings ▸ General ▸ Features** | keep **Discussions** on — it gives people a place to ask without opening issues |

The release asset is the important one. Someone who wants to *watch* should not have to clone 113 MB; someone who wants to *build* will clone anyway.

### 5. Turn on GitHub Pages — the page for non-technical visitors

This is the door for the person who will never clone anything. `index.html` is already at the repository root, in Persian and English, with a language switch.

**Settings ▸ Pages** → *Build and deployment* → **Source: Deploy from a branch** → **Branch: `main`**, folder **`/ (root)`** → **Save**.

Wait a minute or two, then open:

```
https://pahlavanianmohammad.github.io/qoqnoos-teaser/
```

Paste that address into the repo's **Website** field (About ▸ ⚙️), and into your Telegram and Aparat copy — it is shorter and friendlier than a GitHub URL.

Three things to know about the page:

- The film is embedded with `preload="none"`, so the page loads fast and the 9 MB video only downloads when someone presses play.
- The language choice is remembered in the visitor's browser; Persian is the default.
- If you rename the repository, the Pages address changes with it — update the links in `launch/02-publish-video.md` at the same time.

### Release notes you can paste

```markdown
The film: 2494 frames, 83.133 s, 1920×1080, −15 LUFS.

Built from nine generated stills, one repaired five-second clip,
one synthetic narration take, seven typographic cards, and a
five-stage Python/ffmpeg pipeline. No editor, no camera, no keyframes.

This release is the master file plus the record:
- `docs/failures.md` — thirteen things that broke, and the fix for each
- `docs/01-pipeline.md` — the five stages, with the code
- `docs/05-toolchain.md` — what each model actually did

Persian documentation: `README.md` § فارسی
```

---

## Path B — terminal (git is already installed)

You need an **empty** repository on github.com first: **New repository** → name `qoqnoos-teaser` → **do not** add README, .gitignore or licence → Create.

Then, in PowerShell:

```powershell
cd C:\Users\Mohammad\Documents\QwenWork\2026-12-15\mxolu4x1ink2r2nw\outputs\qoqnoos-teaser

git init -b main
git add .
git status --short | Measure-Object -Line        # should be ~101, and no build/
git commit -m "Qoqnoos teaser: 2494-frame build, pipeline, and production record"

git remote add origin https://github.com/pahlavanianmohammad/qoqnoos-teaser.git
git push -u origin main
```

On the first push, Windows opens a browser window for GitHub sign-in (Git Credential Manager). Approve it once; the credential is stored.

**Check the file count before committing.** `git status --short | Measure-Object -Line` should be around 101. If it is 140+, `build/` slipped in — run `git rm -r --cached build` before the commit.

---

## If something goes wrong

| symptom | cause | fix |
|---|---|---|
| `remote: Repository not found` | repo was never created, or the URL has a typo | create it on the web, copy the HTTPS URL from the green **Code** button |
| `failed to push some refs` / `non-fast-forward` | you created the web repo *with* a README | `git pull --rebase origin main` then push again |
| push hangs or dies at "Writing objects" | large files over a slow link | `git config --global http.postBuffer 524288000`, retry; or push from a wired connection |
| Desktop says *"repository is too large"* | it is not; GitHub's per-file limit is 100 MB and the largest file is 9 MB | ignore, it is a warning about the 1 GB guidance |
| a Persian filename looks garbled in the web UI | the web UI's font, not the file | check `git ls-files` locally; the bytes are fine |
| you want LFS later | media grows past ~500 MB | `git lfs install` and the lines commented in `.gitattributes` |

## What not to do

- **Do not** upload the folder through the github.com drag-and-drop. The browser caps files at 25 MB, so the master MP4 would be rejected or silently skipped.
- **Do not** add a second README from the web UI; your README is the front page and it is bilingual.
- **Do not** push `build/`. It is reproducible from the scripts and it is already git-ignored — that is the whole reason the pipeline is in the repo.

---

## فارسی، در یک نگاه

**راه A — GitHub Desktop.** File ▸ Add local repository ▸ پوشه‌ی `…\outputs\qoqnoos-teaser` را انتخاب کنید. پیام «این پوشه مخزن گیت نیست» می‌آید؛ روی همان لینک «ساخت مخزن در اینجا» بزنید. نام: `qoqnoos-teaser`. گزینه‌ی «Initialize with a README» را **تیک نزنید**. بعد Commit to main، بعد Publish repository و تیک «Keep this code private» را بردارید.

**راه B — ترمینال.** اول یک مخزن خالی در گیت‌هاب بسازید (بدون README). بعد: `git init -b main`، `git add .`، `git status --short` را چک کنید (باید حدود ۱۰۱ فایل باشد و `build/` نباشد)، `git commit`، `git remote add origin …`، `git push -u origin main`.

**پنج دقیقه تنظیمات که دیده‌شدن را تعیین می‌کند:** توضیح و تاپیک‌ها، تصویر اجتماعی (`gallery/01-title.jpg`)، انتشار نسخه‌ی `v1.0.0` با پیوست فایل فیلم، و یک ایشوی پین‌شده با لینک `docs/failures.md`.

**نکنید:** آپلود از طریق کشیدن‌و‌رهاکردن در سایت (سقف ۲۵ مگابایت دارد و فیلم رد می‌شود)، ساخت README دوم از رابط وب، و پوش‌کردن `build/`.