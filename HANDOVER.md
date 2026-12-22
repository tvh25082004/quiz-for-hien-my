# Handover: Financial Derivatives quiz (Hà Hiền My)
Updated: 2026-12-22

## Goal
Single shareable HTML quiz from the 5 chapter PDFs in `CCPS/` (238 pages). Questions in English, explanations in Vietnamese, answer shown only after choosing. Part 1 = multiple choice, Part 2 = True/False short questions. Every content page covered. Soft, light, easy-on-the-eyes design. The International Investment quiz and its slide PDF were deleted on the user's request (old questions remain only in git history).

## Next actions
1. Optional: user proofreads; edit `src/cN.json`, run `python3 -I build/build.py`, commit, push, `vercel --prod --yes` (Vercel is NOT linked to Git).
2. Optional: test on a real phone; connect Vercel to the GitHub repo for auto-deploy.

## Bugs and risks
- Slide errors, questions follow the correct theory: Ch2 slide 16 prints F0=S0·e^(r−u)T (slide 15 has r+u); Ch5 slide 26 says protective put = long stock + "short call" (its own bullets say long put); Ch5 slide 59 (short straddle) says "buying" instead of selling.
- Answers to the slides' open exercises are computed by me; the slides give none.
- Mock-exam shape (40 MCQ + 20 T/F, 60 min) is an assumption, not the school's real format; defaults are `cfg.ex` in `build/template.html`.
- Not tested on a real phone or on Safari (desktop Chromium via Playwright only, 1100px and 390px).
- Repo and site are public, so the photo `src/bg.jpg` is public too.
- Local `vercel` CLI is 54.7.1 and prints an update notice; `git push` printed "No help topic for 'git-credential'" but the push succeeded (checked with `git ls-remote`).

## State
- Live: https://quiz-for-hien-my.vercel.app, identical to local `index.html` (`cmp`), `version.json` v=9ec630af45. GitHub tvh25082004/quiz-for-hien-my `main`.
- Part 1: 284 MCQ (ch1 56, ch2 53, ch3 61, ch4 46, ch5 68). Part 2: 100 T/F (21, 19, 20, 17, 23; 46 True / 54 False). Build reports no missing content pages.
- Checked in browser: feedback hidden before choosing, keys A–D and T/F, results page, mock exam grading (30/60 -> 5/10) and same paper per "Đề số", 35-piece puzzle loops (full at ~7 s, hold 4 s, scatter, reassemble; ~13 s per cycle), stops during quiz/exam, resumes on home, tap on the finished photo restarts it, reduced-motion shows the full still photo, no horizontal overflow.

## Decisions
- Hero text is only "Chúc Hiền My thi tốt ^^" plus icons; progress bar and "Ghép lại" button were removed on the user's request. Loop pause length is `HOLD` in `const PZ`.
- 3D puzzle = one canvas per jigsaw piece animated with CSS 3D transforms (no library, works offline). Lives outside `#app` so home re-renders do not restart it.
- Dark mode removed on purpose (user wants light, gentle colours).
- History in localStorage uses new key `hhm_derivatives_history_v1`.
- `.vercelignore` excludes CCPS, `.playwright-mcp`, src, build, HANDOVER.md (`.playwright-mcp` holds screenshots with the photo).

## Architecture
- `src/c1.json`..`c5.json`: `{"mcq":[[pages,q,correct,w1,w2,w3,vi]],"tf":[[pages,statement,bool,short_answer_en,vi]]}`; pages are PDF page numbers inside that chapter.
- `build/build.py` (checks format, duplicates, page coverage; exempt cover/title pages in `CHAPTERS`) + `build/template.html` -> `HaHienMy_Quiz_Financial_Derivatives.html` and `index.html`, plus `version.json` (update banner).
- Puzzle code: `const PZ` in `build/template.html`.

## Commands
- Build: `python3 -I build/build.py` ; validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1`
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes`
- PDF text/render: PyMuPDF in a temp venv. Chapter 5 has one page (38) whose gradient takes over 20 s to render, so render page by page with a timeout.
