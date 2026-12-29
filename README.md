# AI Security Engineer Academy

Your self-paced security-engineering program: 36 instructional lessons, 144 guided implementation steps, nine portfolio projects, certification planner, study log and Kanban board.

## Start
Open `index.html` in a browser. No dependencies, server, login, keys or subscriptions required. For browsers limiting local-file storage, run `python -m http.server 8000` here and open http://localhost:8000. Choose a 25-hour/week target or adjust in Settings; protect sleep and only study at work when permitted.

- [Complete curriculum](CURRICULUM.md) — scope, weekly free training, study plan, security principles, certification preparation.
- [Guided builds](GUIDED_BUILDS.md) — 36 hands-on building and assessment assignments.
- [Progress checklist](PROGRESS.md) — manually editable GitHub checklist.
- [Portfolio briefs](projects/) — nine phase integration projects, requirements and acceptance gates.
- Kanban board: drag or select status, filter by phase/type, and synchronize lesson/project/credential completion.
- Study log: log actual duration; project/lesson notes and scores remain local.

## Migrating from the Applied AI Engineering Academy
This is a completely new track. It uses a different browser-local key and backup validation so an old lesson is never silently marked complete on a different new lesson. Existing general-track data is not deleted; export its backup with the previous version if you wish to retain it. This dashboard starts security progress from zero. Export and restore security-track backups in Settings. No personal notes are uploaded.

## Update your existing GitHub Pages site (Windows CMD)
Download/unzip the package. Copy its INDEX, README, curriculum, guided builds, curriculum.json, and folders into your existing local repo root. **Do not replace your .git directory, remove custom files, or commit personal backups.** The old project brief folders may remain on GitHub if manually copying; remove only outdated generated folders you no longer want after checking them, not unrelated work.

```cmd
cd /d "%USERPROFILE%\Downloads\ai-engineering-academy"
git status
git add .
git commit -m "Rebuild academy around AI security engineering"
git push
```

Adjust path if needed. GitHub Pages normally redeploys after push; refresh your published site. If starting fresh, create a GitHub repo, then `git init`, `git add .`, `git commit -m "AI security curriculum"`, `git branch -M main`, add your new remote origin, push and enable Pages from main/root. Public repositories and published sites are not appropriate for private employer or health details.

## Lab policy
Only run locally or in explicitly authorized educational labs. Use synthetic data, mock identities and read-only/simulated actions. Never test real medical devices, use actual patient or employer data, expose credentials or conduct external unauthorized testing. Tests demonstrate control behavior only within defined scope, not universal security or compliance.

## Tests / development
`node tests/static.mjs` validates all structured lessons, builds, credential fees, completion state, rendering, Kanban behavior and cross-track backup rejection. Optional browser test: install Python Playwright and a functioning Chromium binary, then `python tests/smoke.py`. To synchronize JSON edits with the self-contained dashboard, run `python tools/refresh_data.py`. No external frontend dependencies.
