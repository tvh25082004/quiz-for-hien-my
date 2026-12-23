# Quiz Tư tưởng Hồ Chí Minh

Quiz ôn tập môn **Tư tưởng Hồ Chí Minh** (hệ đại học không chuyên lý luận chính trị).

- **Luyện tập theo chương:** chọn 1 hoặc nhiều chương để làm trắc nghiệm A–D.
- **Đề thi tổng:** trộn câu trắc nghiệm từ cả 6 chương (cân đối theo chương), có đồng hồ đếm ngược, nộp bài mới chấm điểm thang 10.
- **300 câu trắc nghiệm** (50 câu/chương) phủ nội dung 6 chương giáo trình.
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
