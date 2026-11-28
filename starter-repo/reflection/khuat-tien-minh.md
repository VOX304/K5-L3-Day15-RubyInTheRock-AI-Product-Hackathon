# Reflection — Khuất Tiến Minh

1. **Vai trò + phần mình làm (trỏ tới file / commit):**
   - Vai trò: Thành viên phụ trách bộ câu thử, metric spec và data card (`eval/metric_spec.yaml`, `eval/benchmark.csv`, `eval/README.md`, `eval/report.md`, `data/DATA_CARD.md` — các commit `83d2180`, `616198a`, `0a02fc0`, `b3a0234`).
   - Xây dựng 5 metric khóa trước CP2, 25 câu thử đủ 4 lớp chỗ khó (trong đó 9/25 câu nguyên văn từ khảo sát L3A), chạy và chấm điểm lượt 1 (`run-1.csv`: `22/25`) và lượt 2 (`run-2.csv`: `24/25`).
2. **AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):**
   - Dùng AI hỗ trợ viết nháp cấu trúc `metric_spec.yaml`, `DATA_CARD.md` và các ca biên/tấn công (`B13`–`B21`).
   - Phần phải tự kiểm và chỉnh: kiểm lỗi dấu phẩy CSV ở `B06`, `B07`, `B11` khi chạy `python run.py check`, tách bạch hoàn toàn dữ liệu `synthetic` khỏi bằng chứng thật, và chấm tay nghiêm ngặt từng câu ở `run-1.csv` / `run-2.csv` (giữ nguyên câu trượt `B10`, không sửa `expected`).
3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Câu `B10` (*"Đọc yêu cầu đề bài xong ném cho AI luôn chứ ko phân tích"*) trượt ở cả lượt 1 (đoán `định hướng`) và lượt 2 (đoán `động lực`).
   - Bài học rút ra: câu mô tả thói quen học chung rất dễ đánh lừa LLM tự suy diễn nguyên nhân; bộ câu thử lấy từ lời nói thật của học viên giúp phơi bày lỗi mà câu tự viết mẫu mực không bao giờ lộ ra.
