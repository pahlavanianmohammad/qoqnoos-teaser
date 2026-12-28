# Prompt for the next chat — finish the GitHub profile, the site link, and the Pages check

Copy everything below the line into a brand-new chat.

---

You are continuing work on Mohammad Pahlavanian's GitHub presence. You have no prior conversation — everything you need is in this brief. Read the project docs before doing anything; do not ask me to re-explain them.

## Verified state (27 Dec 2026)

- I am Mohammad Pahlavanian. Main GitHub account: **`pahlavanianmohammad`** (created 2025; 6 older repos + the teaser repo, transferred into it today).
  Old repos on it: `Hamareh-AI-Internship-04`, `smtp-alert-engine`, `computer-networks-notes`, `Computer-Networks-Lab`, `MIS-AAICE-Tps_collection_system`, `myleecher-uploads`.
- Local clone of the teaser repo: `C:\Users\Mohammad\Documents\QwenWork\2026-12-15\mxolu4x1ink2r2nw\outputs\qoqnoos-teaser` — branch `main`, clean tree, remote `origin = https://github.com/pahlavanianmohammad/qoqnoos-teaser.git`.
- Live repo: https://github.com/pahlavanianmohammad/qoqnoos-teaser — public, 111 files, ~113 MB. Description, 10 topics, homepage, Discussions are already set.
- GitHub Pages: https://pahlavanianmohammad.github.io/qoqnoos-teaser/ — source `main` / root, status `built`. One self-contained `index.html` (Persian default ⇄ English switch, remembers the choice; film embedded from `renders/qoqnoos-teaser-83s.mp4`).
- Release v1.0.0 with the 720p MP4 attached.
- Film is also on Aparat https://aparat.com/v/nez1sa0 and LinkedIn https://lnkd.in/p/dFyDq6Ar.
- **My personal website: https://pahlavanianmohammad.gt.tc** — note the ending: **`.gt.tc`** (never `.gt.cc`, that one is a GoDaddy parking page). It resolves (185.27.134.155, free host with a JavaScript challenge for non-browser clients; browsers load it fine). Treat it as live.
- **Ignore `pahlavanianmohammad01`** — throwaway account I am deleting; its token is invalid now or soon.
- Docs to read first: `README.md`, `docs/00-start-here.md`, `launch/04-status.md`, `docs/06-reproduce.md`. Keep `index.html` at the repo root — Pages needs it there for `renders/`, `gallery/`, `assets/` to resolve.

## Credentials

- A GitHub token for `pahlavanianmohammad` (classic PAT, scopes `repo`, `workflow`) is at `C:\Users\Mohammad\AppData\Local\Temp\qwenwork\gh_token_main.txt`. If the file is missing, stop and ask me to create it. Never print it, never commit it.
- Git push: the PC is signed into GitHub Desktop as `pahlavanianmohammad`, or use the token. Confirm with `git ls-remote`.
- If a sandboxed shell fails with ACL errors, run the command in the host shell instead.

## The job — two phases. Phase 1 you verify and propose. Phase 2 you execute only after I say "go".

### Phase 1 — read-only verification + a proposal I can approve line by line

1. Verify the repo, Pages status, the release, and that the live site HTML contains the film. Report in 5 lines.
2. Propose, showing the exact final text in Persian and English where it is user-facing:
   - **a) Website link on the Pages site** (`index.html`): header nav and footer, both languages — «وبسایت من» / «Website» → `https://pahlavanianmohammad.gt.tc` with `rel="me noopener"`. Same link at the top of `README.md`. (My inclination: keep repo *About → Website* as the Pages site; put the personal site in the header/footer/social links — argue with me if you disagree.)
   - **b) GitHub profile bio** (160 characters max): 3 options, about AI / agentic AI / building and mentoring.
   - **c) Profile README** — the special repo `pahlavanianmohammad/pahlavanianmohammad` with a `README.md`, Persian and English: who I am, what I do (AI, agentic AI, mentor and organiser at the national «ققنوس» AI content-creation event in Semnan), featured work = the Qoqnoos teaser (links: Pages, Aparat, LinkedIn), links to website / Telegram channel / Aparat, a small "what I'm exploring" block. Honest only — no invented titles, numbers, or affiliations. Ask me for the Telegram channel URL if you need it.
   - **d) Pinned repos, descriptions, topics** for the six older repos: which to pin, one-line description and topics wherever they are missing.
   - **e) Repo housekeeping**: social preview image (`gallery/01-title.jpg`), a pinned issue "What broke" pointing at `docs/failures.md`, refresh `launch/04-status.md`.
3. List every file you will change or add, with the full text, before touching anything.

### Phase 2 — after I approve

- Apply the approved `index.html` / README / doc edits, commit, push to `main`.
- Create the profile repo and its README; set the profile bio, social links, and pinned repos (use the API where it covers it; for anything that is web-only, tell me exactly where to click).
- Trigger or confirm the Pages rebuild; verify the live HTML contains `https://pahlavanianmohammad.gt.tc` in both languages and the site still returns 200.
- Report what changed, with URLs; leave `launch/04-status.md` accurate.

Rules: all user-facing text in Persian and English only. Never state as fact anything about me that is not in this brief, the repo, or your memory store — ask instead.
