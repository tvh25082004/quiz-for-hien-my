# Handover: Quiz Tư tưởng Hồ Chí Minh
Updated: 2026-12-23

## Goal
Single shareable HTML quiz for the course "Tư tưởng Hồ Chí Minh" (đại học hệ không chuyên lý luận chính trị), based on `GIÁO TRÌNH TTHCM - KHÔNG CHUYÊN.pdf` (273 pages, 6 chapters). Questions/explanations in Vietnamese. Answer shown only after choosing. Part 1 = multiple choice, Part 2A = Agree/Disagree, Part 2B = short answer worth 1 point (4 marking points x 0.25, self-marked). Old Financial Derivatives (Hà Hiền My) questions replaced.

## Next actions
1. Proofread questions against the PDF; edit `src/cN.json`, run `python3 -I build/build.py`, commit, push, `vercel --prod --yes` (Vercel not linked to Git).
2. Consider adding more questions per chapter or refining any wording after user review.
3. If user wants a different domain/name, update Vercel project.

## Bugs and risks
- Questions were generated from extracted PDF text (PyMuPDF) by AI; user requested "tự tạo câu hỏi" and "thật chính xác" — content should be spot-checked against the textbook, especially chapter 2 end pages and chapter 4 page 46 coverage.
- MCQ "correct option strictly longest" is high (115/131) because correct options are intentionally explicit; shuffling happens at runtime so this is not visible as a fixed-position bias, but options could be balanced further.
- PDF has OCR/noise artifacts in extracted text; generation used cleaned understanding of chapter content.
- Not browser-tested in this session (only build/check). Prior template behavior was tested earlier (per previous handover) but text/labels changed.
- `HaHienMy_Quiz_Financial_Derivatives.html` is legacy local artifact (kept in working tree? removed in this session if deleted) — index.html is the deployed file.

## State
- Build check passes: 6 chapters, 131 MCQ + 55 Agree/Disagree (40/15) + 20 short answer; no missing pages.
- Output: `index.html` and `TuTuongHoChiMinh_Quiz.html` (304 KB), `version.json` updated by build.
- Data: `src/c1.json`..`src/c6.json`. Old c1-c5 Financial Derivatives content removed.
- Git/Vercel state after this session: see commit/deploy commands run.

## Decisions
- Kept 3-part structure (MCQ + Agree/Disagree + short answer) because it matches existing working template and supports practice + mock exam.
- Page numbers shown as chapter-local pages (1..N per chapter) to match build coverage checks.
- Storage key changed to `tthcm_quiz_history_v1` to avoid mixing with old quiz history.
- Template labels switched to Vietnamese/TTHCM (Trang instead of Slide, Tư tưởng Hồ Chí Minh branding).

## Architecture
- `src/c1.json`..`c6.json`: `{"mcq":[[pages,q,correct,w1,w2,w3,explain_vi]],"tf":[[pages,statement,agree_bool,short_answer_en,explain_vi]],"sa":[[pages,question,model_answer,[4 marking points],explain_vi]]}`.
- `build/build.py` validates format/duplicates/page coverage; `CHAPTERS` maps chapter -> (total_pages, exempt_pages).
- `build/template.html` -> builds `TuTuongHoChiMinh_Quiz.html` + `index.html` + `version.json`.

## Commands
- Build: `python3 -I build/build.py` ; validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1`
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes`
- PDF extract: PyMuPDF (`fitz`) available in system python.
