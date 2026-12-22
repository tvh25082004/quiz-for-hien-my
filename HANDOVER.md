# Handover: Financial Derivatives quiz (Hà Hiền My)
Updated: 2026-12-23

## Goal
Single shareable HTML quiz from the 5 chapter PDFs in `CCPS/` (238 pages). Questions in English, explanations in Vietnamese, answer shown only after choosing. Part 1 = multiple choice, Part 2A = Agree/Disagree, Part 2B = short answer scenario worth 1 point (user's example: Trung Nguyen receives USD 1M in 3 months; what risk, how to hedge; same pattern as Ch2 slide 26). Every content page covered. Soft, light, easy-on-the-eyes design. The International Investment quiz and its slide PDF were deleted on the user's request (old questions remain only in git history).

## Next actions
1. Optional: user proofreads; edit `src/cN.json`, run `python3 -I build/build.py`, commit, push, `vercel --prod --yes` (Vercel is NOT linked to Git).
2. Optional: test on a real phone; connect Vercel to the GitHub repo for auto-deploy.

## Bugs and risks
- Slide errors, questions follow the correct theory: Ch2 slide 16 prints F0=S0·e^(r−u)T (slide 15 has r+u); Ch5 slide 26 says protective put = long stock + "short call" (its own bullets say long put); Ch5 slide 59 (short straddle) says "buying" instead of selling.
- Answers to the slides' open exercises are computed by me; the slides give none.
- Only "1 short answer question, 1 point" comes from the user. The rest of the mock-exam shape (40 MCQ + 20 Agree/Disagree = 9 points, 60 min) is an assumption; defaults are `cfg.ex` in `build/template.html`.
- Short answers are self-marked (4 marking points x 0.25); model answers were written by me from the slide theory, the school gives none.
- Not tested on a real phone or on Safari (desktop Chromium via Playwright only, 1100px and 390px).
- Repo and site are public, so the photo `src/bg.jpg` is public too.
- Local `vercel` CLI is 54.7.1 and prints an update notice; `git push` printed "No help topic for 'git-credential'" but the push succeeded (checked with `git ls-remote`).

## State
- Live: https://quiz-for-hien-my.vercel.app, identical to local `index.html` (`cmp`), `version.json` v=7d05817213. GitHub tvh25082004/quiz-for-hien-my `main`.
- Part 1: 284 MCQ (ch1 56, ch2 53, ch3 61, ch4 46, ch5 68). Part 2A: 130 Agree/Disagree (27, 25, 26, 23, 29; 62 / 68). Part 2B: 44 short answers (8, 10, 8, 9, 9). Build reports no missing content pages.
- Checked in browser: feedback hidden before choosing, keys A–D (Part 1) and A/D (Part 2A), short answer reveal + self-marking, mock exam grading (all objective right -> 9, +4 ticks -> 10), letter keys do not touch the essay, no overflow at 390px, 35-piece puzzle loops (full at ~7 s, hold 4 s, scatter, reassemble; ~13 s per cycle), stops during quiz/exam, resumes on home, tap on the finished photo restarts it, reduced-motion shows the full still photo, no horizontal overflow.

## Decisions
- Hero text is only "Chúc Hiền My thi tốt ^^" plus icons; progress bar and "Ghép lại" button were removed on the user's request. Loop pause length is `HOLD` in `const PZ`.
- 3D puzzle = one canvas per jigsaw piece animated with CSS 3D transforms (no library, works offline). Lives outside `#app` so home re-renders do not restart it.
- Dark mode removed on purpose (user wants light, gentle colours).
- History in localStorage uses new key `hhm_derivatives_history_v1`.
- `.vercelignore` excludes CCPS, `.playwright-mcp`, src, build, HANDOVER.md (`.playwright-mcp` holds screenshots with the photo).

## Architecture
- `src/c1.json`..`c5.json`: `{"mcq":[[pages,q,correct,w1,w2,w3,vi]],"tf":[[pages,statement,agree_bool,short_answer_en,vi]],"sa":[[pages,question,model_answer_en,[4 marking points],vi]]}`; pages are PDF page numbers inside that chapter.
- `build/build.py` (checks format, duplicates, page coverage; exempt cover/title pages in `CHAPTERS`) + `build/template.html` -> `HaHienMy_Quiz_Financial_Derivatives.html` and `index.html`, plus `version.json` (update banner).
- Puzzle code: `const PZ` in `build/template.html`.

## Commands
- Build: `python3 -I build/build.py` ; validate only: `python3 -I build/build.py --check`
- Local test: `python3 -I -m http.server 8765 --bind 127.0.0.1`
- Deploy: `git add -A && git commit && git push` then `vercel --prod --yes`
- PDF text/render: PyMuPDF in a temp venv. Chapter 5 has one page (38) whose gradient takes over 20 s to render, so render page by page with a timeout.
