# Handover: International Investment quiz (Hà Hiền My)
Updated: 2026-12-17

## Goal
Web quiz (single shareable HTML) from the 246-page PDF "Slide - International Investment". Questions in English, explanations in Vietnamese, correct answer revealed only after the user picks. Two parts: Part 1 theory MCQ, Part 2 problem MCQ. Hard questions, every content slide covered. Branded "Quiz của Hà Hiền My".

## Next actions
1. Ask the user whether to host it (GitHub Pages / Netlify Drop) or just send the HTML file; nothing has been uploaded.
2. Optional: user proofreads questions; fix in `src/*.json` then run `python3 -I build/build.py`.
3. Optional: add more Part 2 problems (currently 47; only slide exercises + ~12 variants).

## Bugs and risks
- Slide ambiguities handled by stating assumptions in the question text: Le Roi exemption (rate bracket applied to all taxable income, p170), Dung Nguyen example (slide text says US 30% but computes 35%; 35% used, p158), An Bien indirect credit (p178), LHT quarterly/mid-year payback assumes flows at period end (p125).
- Case questions (p42-45, p75-76) are "best supported" judgments, not slide-given answers.
- Not verified on a real phone; only desktop Chromium (Playwright) tested.

## State
- Output works: `HaHienMy_Quiz_International_Investment.html` (also copied to `index.html`), 223 KB, no external resources, works offline.
- 376 questions: Part 1 = 329 (Topic1 27, T2 58, T3 42, T4 29, T5 49, T6 58, T7 44, T8 22); Part 2 = 47 (T5 19, T6 13, T7 10, T8 5).
- Build script checks: 7/8-field format, 4 unique options, page numbers, coverage. Result: all 228 content pages (246 minus 18 cover/thank-you/section-title pages) covered; no errors.
- Answer-length bias fixed: correct option was longest in 306/373 questions, now 164/376 (~44%).
- All numeric answers computed with Python (NPV, IRR, payback, PI, WACC, CAPM, FTC, transfer pricing) and match the explanations.
- Browser test (Playwright, local http server): feedback hidden before choosing, correct/wrong colouring, next, result, retry-wrong all work. Only console error: missing favicon (harmless).
- Features: choose Part, topics, count, random/sequential order, options shuffled each run, keyboard A-D/Enter, results by topic, review of wrong answers, last 8 scores in localStorage.

## Decisions
- Single HTML with data embedded (shareable by sending the file); rejected a multi-file/server app.
- Source format: correct answer is always field 3 in the JSON, shuffled at runtime.
- Distractors rewritten via `src/fix*.json` (key `t3#12` replaces wrong option 1, `t3#12@2` replaces option 2) so source files keep the original text.

## Architecture
- `src/t1..t8.json`: Part 1, rows `[pages, question, correct, w1, w2, w3, explanation_vi]`.
- `src/p.json`: Part 2, rows `[topic, pages, question, correct, w1, w2, w3, explanation_vi]`.
- `src/fix1-4.json`: distractor overrides applied by `build/build.py`.
- `build/template.html` (UI/JS/CSS) + `build/build.py` → output HTML. `--check` validates only.
- PDF text/images were extracted to a temp dir (PyMuPDF in a temp venv); not kept.

## Files changed
- Created: `src/*.json`, `build/build.py`, `build/template.html`, `HaHienMy_Quiz_International_Investment.html`, `index.html`, `HANDOVER.md`.
- `.playwright-mcp/` (browser logs/screenshot) was created in the project folder by the test tool; safe to delete.

## Commands
- Rebuild: `cd /Users/tranvanhuy/Desktop/quiz && python3 -I build/build.py`
- Validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1` then open http://127.0.0.1:8765/index.html
