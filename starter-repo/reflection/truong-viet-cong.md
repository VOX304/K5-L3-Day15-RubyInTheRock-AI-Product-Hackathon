# Reflection — Trương Việt Công

1. **Vai trò + phần mình làm (trỏ tới file / commit):**
   - Vai trò: Thành viên phụ trách bằng chứng (đào log `data/preclass/`, khảo sát lớp L3A) và mô phỏng chi phí (`evidence/count_stuck_signals.py`, `evidence/data-mining.md`, `evidence/survey/form-questions.md`, `evidence/survey/results.csv`, `evidence/summary.md`, `cost/personas.yaml`, `cost/simulate-1.csv`, `cost/cost-estimate.md`).
   - Tổng hợp 436 học viên hoạt động trên `data/preclass/` (`73,5%` bỏ dở/bỏ qua mini lab), triển khai khảo sát ẩn danh 22 học viên L3A và chạy mô phỏng chi phí 50 phiên (`seed = 42`).
2. **AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):**
   - Dùng AI hỗ trợ viết script Python thư viện chuẩn `count_stuck_signals.py` để đếm chỉ báo kẹt học trên 107.709 dòng `events.csv` và rút gọn bộ câu hỏi khảo sát xuống 6 câu (~30 giây).
   - Phần phải tự kiểm và chỉnh: kiểm tra đúng mẫu số `436` học viên có hoạt động (không lấy nhầm `721` tài khoản), kiểm tra file `results.csv` không dính PII trước khi lưu vào repo, và đối chiếu giá 3 model với đúng bảng giá ngày 25/11/2026 trong `further-reading/model-prices.md`.
3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Nhìn từ lỗi lượt 1 (`B08`, `B10`, `B12` — đều thuộc nhóm đầu vào mơ hồ/cụt lủn), ta thấy câu chữ thực tế của học viên L3A trong khảo sát (như `"Do con AI chạy lag"`, `"Toi quen r"`) ngắn và thiếu ngữ cảnh hơn rất nhiều so với suy đoán ban đầu.
   - Bài học rút ra: dữ liệu hành vi (`data/preclass/`) kết hợp khảo sát thật giúp định hình cả persona chi phí lẫn độ khó thực tế của bộ câu thử; mô phỏng thật cho thấy `gpt-4o-mini` chỉ tốn ~128 ₫/HV/tháng nên rất khả thi.
