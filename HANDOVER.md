# Handover: Quiz Tư tưởng Hồ Chí Minh
Updated: 2026-12-25

## Goal
Single shareable HTML quiz for "Tư tưởng Hồ Chí Minh" (hệ không chuyên), from `GIÁO TRÌNH TTHCM - KHÔNG CHUYÊN.pdf` (273 pages, 6 chapters, gitignored). Part 1 = chapter questions, Part 2 = dates and historical figures (user request), plus a mixed exam. All MCQ A–D, Vietnamese. Old Financial Derivatives subject is gone (CCPS folder no longer on disk).

## Next actions
1. Proofread Part 1 (`src/cN.json`): only the suspicious items were checked against the textbook, not all 300.
2. Optional: rebalance Part 1 options (see risk below).
3. After edits: `python3 -I build/build.py`, commit, push, `vercel --prod --yes`.

## Bugs and risks
- Part 1 correct option is very often the longest, so it can be guessed without knowing (build prints the count, 282/408 over both parts).
- Part 1 page labels "~N" are text-similarity estimates, not verified. Part 2 and the 9 rewritten questions carry hand-checked printed pages.
- Earlier Part 1 had unsupported or wrong items (e.g. "năm trụ cột đời sống mới", "Ba Son", "Vô sản hóa", "quốc sách hàng đầu"); 9 questions were replaced or reworded. Others like them may remain.
- Textbook gives 1791 for the French Declaration (historically 1789); the question follows the textbook and says so.
- Not tested on a real phone or Safari.

## State
- Part 1: 300 MCQ (50 per chapter). Part 2: 108 MCQ (78 dates, 30 people). Build passes.
- Browser-checked (Playwright, 1100px and 390px): part switch, group filter, answer hidden until chosen, keys, exam 28+12 and scope options, grading 10/10, no overflow.
- Live: https://quiz-for-hien-my.vercel.app, version v=96bf124b77.

## Decisions
- Printed textbook page = PDF page + 1.
- Exam default "Part 1 + Part 2" with about 70/30 split (my choice, not given by the user).
- Storage key `tthcm_quiz_history_v1`.

## Architecture
- `src/cN.json`: `{"mcq":[[page,q,correct,w1,w2,w3,explain_vi]]}`; `src/p2.json`: `{"time":[...],"person":[...]}` same row shape.
- `build/build.py` checks format, duplicates, page inside chapter (`CHAPTERS` = printed page ranges); `build/template.html` renders.

## Commands
- Build: `python3 -I build/build.py` ; validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1`
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes`
- PDF text: PyMuPDF in a temp venv.
