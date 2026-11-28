# Reflection — Nguyễn Ngọc Hiếu

1. **Vai trò + phần mình làm (trỏ tới file / commit):**
   - Vai trò: Thành viên phụ trách bản chạy thử, nối model và lớp chặn rủi ro (`codebase/tools.py`, `codebase/ai.py`, `codebase/agent.py`, `codebase/app.py` — commit `b3a0234` và bản nâng cấp CP4).
   - Cài đặt đúng workflow cố định 3 bước (quét tín hiệu nguy cơ bằng code xác định → 1 lần gọi `gpt-4o-mini` trả JSON → tra bảng ánh xạ người nhận bằng code) và giao diện Web UI cục bộ chạy bằng `python run.py` không cần thư viện ngoài.
2. **AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):**
   - Dùng AI hỗ trợ viết khung gọi API chuẩn `urllib` trong `codebase/ai.py`, viết bộ lọc tiếng Việt có dấu/không dấu trong `check_risk_signal()` và dựng giao diện Web UI trực quan trong `codebase/app.py`.
   - Phần phải tự kiểm và chỉnh: xử lý lỗi cấu hình provider trong `.env` (chuyển từ `gemini` sang `openai` đúng với key `sk-proj-...`), kiểm thử thực tế 4/4 ca nguy cơ đảm bảo `0` model call và `0` false positive, rồi tinh chỉnh luật G10 trong `SYSTEM` cho lượt 2.
3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Ở lượt 1, câu `B08` (*"Do con AI chạy lag"*) bị model đoán ngay là `kỹ thuật → TA` dù chưa rõ học viên dùng AI nào hay kẹt ở bước nào.
   - Bài học rút ra: chỉ ghi chung chung "hỏi lại khi mơ hồ" trong prompt là chưa đủ; cần định nghĩa rõ các điều kiện thiếu ngữ cảnh thì model mới giữ kỷ luật G10 (sửa được `B08` và `B12` ở lượt 2 mà không làm tụt bất kỳ câu nào khác).
