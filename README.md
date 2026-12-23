# Quiz Tư tưởng Hồ Chí Minh

Quiz ôn tập môn **Tư tưởng Hồ Chí Minh** (hệ đại học không chuyên lý luận chính trị).

- **Part 1:** 131 câu trắc nghiệm A–D, 6 chương.
- **Part 2A:** 55 câu Đúng / Sai (Agree/Disagree), có giải thích.
- **Part 2B:** 20 câu trả lời ngắn (1 điểm), có đáp án mẫu và tự chấm 4 ý.
- **Thi thử** Part 1 + 2A (9 điểm) + 1 câu short answer (1 điểm): đồng hồ đếm ngược, nộp bài mới chấm điểm thang 10, 5 đề cố định + đề ngẫu nhiên.
- Câu hỏi và giải thích tiếng Việt; đáp án chỉ hiện sau khi chọn.
- Một file HTML duy nhất (`index.html`), chạy offline.

## Chỉnh sửa câu hỏi
Dữ liệu ở `src/c1.json` … `src/c6.json` → chạy `python3 -I build/build.py` để tạo lại `index.html`.

## Chạy local / deploy
```bash
python3 -I build/build.py --check
python3 -I build/build.py
python3 -I -m http.server 8765 --bind 127.0.0.1
# deploy (Vercel CLI, không auto-deploy từ git)
vercel --prod --yes
```
