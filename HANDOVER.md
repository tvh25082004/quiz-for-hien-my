# Handover: Quiz Tư tưởng Hồ Chí Minh
Updated: 2026-12-23

## Goal
Single shareable HTML quiz for "Tư tưởng Hồ Chí Minh" (đại học hệ không chuyên lý luận chính trị), based on `GIÁO TRÌNH TTHCM - KHÔNG CHUYÊN.pdf` (273 pages, 6 chapters). UI is chapter-based practice + a mixed total exam. All questions are multiple-choice (A–D). Old Financial Derivatives questions removed.

## Next actions
1. Spot-check question wording/answers against the textbook (especially key definitions, dates, quotes). Edit `src/cN.json`, run `python3 -I build/build.py`, commit, push, `vercel --prod --yes`.
2. Add more questions where a chapter needs deeper coverage (build checks page coverage but not semantic completeness).

## Bugs and risks
- Questions were generated from PDF text extracted with PyMuPDF (model cannot read PDF directly). User requested accuracy; page-coverage check passes, but content should be proofread.
- Correct MCQ option is often the longest (275/300). Options are shuffled at runtime, but wording balance can be improved.
- Not browser-tested in this session; build/check passed.

## State
- Build check passes: 6 chapters, 300 MCQ total (50/chapter), no missing pages.
- Chapter counts: c1=50, c2=50, c3=50, c4=50, c5=50, c6=50.
- Output: `index.html` and `TuTuongHoChiMinh_Quiz.html` (334 KB), `version.json` updated by build.
- Data: `src/c1.json`..`src/c6.json` (mcq only).
- Live: https://quiz-for-hien-my.vercel.app (after deploy).

## Decisions
- Switched from Part 1/2A/2B structure to chapter-based practice + total exam, per user request.
- Total exam samples questions stratified across chapters with fixed seed options.
- Storage key `tthcm_quiz_history_v1`.

## Architecture
- `src/cN.json`: `{"mcq":[[pages,q,correct,w1,w2,w3,explain_vi]]}`.
- `build/build.py` validates format/duplicates/page coverage; `CHAPTERS` maps chapter -> (total_pages, exempt_pages).
- `build/template.html` renders chapter practice + total exam.

## Commands
- Build: `python3 -I build/build.py` ; validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1`
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes`
