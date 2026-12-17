# Handover: International Investment quiz (Hà Hiền My)
Updated: 2026-12-17

## Goal
Web quiz (single shareable HTML) from the 246-page PDF "Slide - International Investment". Questions in English, explanations in Vietnamese, correct answer revealed only after the user picks. Two parts: Part 1 theory MCQ, Part 2 problem MCQ. Hard questions, every content slide covered. Branded "Quiz của Hà Hiền My".

## Next actions
1. Optional: user proofreads questions (esp. new `src/p14.json`); fix in `src/*.json` then `python3 -I build/build.py`, commit, push, and redeploy (`vercel --prod --yes`; Vercel is NOT linked to Git, so pushes do not auto-deploy).
2. Optional: connect the Vercel project to the GitHub repo for auto-deploys; test on a real phone.
3. Mock-exam structure (40 + 20 questions, 60 min) is my own assumption, not the school's real format; adjust the defaults in `cfg.ex` (`build/template.html`) if the user gives the real exam structure.

## Bugs and risks
- Slide ambiguities handled by stating assumptions in the question text: Le Roi exemption (rate bracket applied to all taxable income, p170), Dung Nguyen example (slide text says US 30% but computes 35%; 35% used, p158), An Bien indirect credit (p178), LHT quarterly/mid-year payback assumes flows at period end (p125).
- Topics 1-4 slides contain no calculations: Part 2 for T1-4 (`src/p14.json`) is scenario/classification problems plus simple arithmetic (ODA grant 25%, ownership/valuation, BOP and trade effects) written by me; entry-mode cases (p75-76) are 'best supported' judgments.
- Case questions (p42-45, p75-76) are "best supported" judgments, not slide-given answers.
- Not verified on a real phone; only desktop Chromium (Playwright) tested.

## State
- Output works: `HaHienMy_Quiz_International_Investment.html` (also copied to `index.html`), 223 KB, no external resources, works offline.
- 421 questions: Part 1 = 329 (Topic1 27, T2 58, T3 42, T4 29, T5 49, T6 58, T7 44, T8 22); Part 2 = 92 (T1 8, T2 12, T3 14, T4 11 from `p14.json`; T5 19, T6 13, T7 10, T8 5 from `p.json`).
- Mock exam (home screen card 'Thi thử'): Part 1 + Part 2 stratified by topic, seeded (Đề 1-5 fixed, or random), countdown timer, free navigation + flag, no feedback until submit (or time out), grade /10, per part/topic table, review of wrong/blank. Tested in Playwright over http (determinism, scoring 30/60 -> 5/10, redo-wrong).
- Background: Hiền My's photo (`src/bg.jpg`, 900px JPEG, embedded as base64 in the HTML by build.py via `--bgimg` CSS variable) is the page background on every screen with a soft pastel overlay (dark-mode variant too); home also has a photo hero banner. NOTE: the repo is public, so the photo is public too.
- Update notice: the HTML embeds `BUILD_ID`; build writes `version.json` ({"v": hash}); the page polls `version.json` (every 60 s and on tab focus, http/https only) and shows a yellow banner asking Hiền My to reload when the ids differ. Tested with a faked newer version (banner shown; hidden when equal).
- Deployed: GitHub https://github.com/tvh25082004/quiz-for-hien-my (public, PDF excluded by .gitignore), Vercel https://quiz-for-hien-my.vercel.app (project quiz-for-hien-my, account tvh25082004).
- Build script checks: 7/8-field format, 4 unique options, page numbers, coverage. Result: all 228 content pages (246 minus 18 cover/thank-you/section-title pages) covered; no errors.
- Answer-length bias fixed: correct option was longest in 306/373 questions, now ~174/421 (~41%; p14 only ~22% after `fix5.json`).
- All numeric answers computed with Python (NPV, IRR, payback, PI, WACC, CAPM, FTC, transfer pricing) and match the explanations.
- Browser test (Playwright, local http server): feedback hidden before choosing, correct/wrong colouring, next, result, retry-wrong all work. Only console error: missing favicon (harmless).
- Features: choose Part, topics, count, random/sequential order, options shuffled each run, keyboard A-D/Enter, results by topic, review of wrong answers, last 8 scores in localStorage.

## Decisions
- Single HTML with data embedded (shareable by sending the file); rejected a multi-file/server app.
- Source format: correct answer is always field 3 in the JSON, shuffled at runtime.
- Distractors rewritten via `src/fix*.json` (key `t3#12` replaces wrong option 1, `t3#12@2` replaces option 2) so source files keep the original text.

## Architecture
- `src/t1..t8.json`: Part 1, rows `[pages, question, correct, w1, w2, w3, explanation_vi]`.
- `src/p14.json` (Topic 1-4) and `src/p.json` (Topic 5-8): Part 2, rows `[topic, pages, question, correct, w1, w2, w3, explanation_vi]`; ids `p14#N` / `p#N`.
- `src/fix1-5.json`: distractor overrides applied by `build/build.py` (`@0` overrides the correct option too; fix5 targets `p14#N`).
- `build/template.html` (UI/JS/CSS) + `build/build.py` → output HTML. `--check` validates only.
- PDF text/images were extracted to a temp dir (PyMuPDF in a temp venv); not kept.

## Files changed
- Created: `src/*.json`, `build/build.py`, `build/template.html`, `HaHienMy_Quiz_International_Investment.html`, `index.html`, `HANDOVER.md`.
- `.playwright-mcp/` (browser logs/screenshot) was created in the project folder by the test tool; safe to delete.

## Files changed (2026-12-17 session)
- Added `src/p14.json` (45 Part 2 questions for T1-4), `src/fix5.json`; `build/build.py` loads p14.json; `build/template.html` got the mock exam, 'Chỉ Topic 1-4 / 5-8' presets and new Part 2 description; README updated; `.gitignore`, `.vercelignore` added earlier.

## Commands
- shadcn skill (React/Tailwind) was evaluated and NOT applied: the quiz is a single vanilla HTML file. Installed at `~/.claude/skills/shadcn` with `disable-model-invocation: true`, so it only loads when the user types `/shadcn`.
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes` (run from the project folder).
- Rebuild: `cd /Users/tranvanhuy/Desktop/quiz && python3 -I build/build.py`
- Validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1` then open http://127.0.0.1:8765/index.html
