# Quiz Tư tưởng Hồ Chí Minh

Quiz ôn tập môn **Tư tưởng Hồ Chí Minh** (hệ đại học không chuyên lý luận chính trị).

- **Part 1 – Câu hỏi theo chương:** 300 câu trắc nghiệm A–D (50 câu/chương).
- **Part 2 – Mốc thời gian & Nhân vật lịch sử:** 78 câu mốc thời gian, 30 câu nhân vật.
- **Đề thi tổng:** Part 1 + Part 2 (khoảng 70/30) hoặc từng phần, có đồng hồ đếm ngược, nộp bài mới chấm điểm thang 10.
- Câu hỏi và giải thích tiếng Việt; đáp án chỉ hiện sau khi chọn.
- Một file HTML duy nhất (`index.html`), chạy offline.

## Chỉnh sửa câu hỏi
Dữ liệu ở `src/c1.json` … `src/c6.json` (Part 1) và `src/p2.json` (Part 2) → chạy `python3 -I build/build.py` để tạo lại `index.html`.

## Chạy local / deploy
```bash
python3 -I build/build.py --check
python3 -I build/build.py
python3 -I -m http.server 8765 --bind 127.0.0.1
# deploy (Vercel CLI, không auto-deploy từ git)
vercel --prod --yes
```
