# Khai báo dùng AI — Nhóm RubyInTheRock (L3A · Track A)

> Luật của đề: dùng AI thoải mái, nhưng **ai không giải thích được phần có tên mình thì phần đó nhận 0 điểm**. Khai báo trung thực mọi việc có sự hỗ trợ của AI và phần người đã tự kiểm/sửa.

| Việc | Công cụ AI | AI làm gì | Người kiểm/sửa gì | Ai phụ trách |
|---|---|---|---|---|
| Code bản chạy thử | Antigravity | Hỗ trợ cài đặt workflow 3 bước (`codebase/tools.py`, `ai.py`, `agent.py`) và giao diện Web UI (`codebase/app.py`) bằng thư viện chuẩn Python | Chạy thử trực tiếp bằng API key thật (`gpt-4o-mini`), kiểm tra `0` model call ở ca nguy cơ và xác minh output thực tế | Nguyễn Ngọc Hiếu |
| Prompt / thiết kế lời gọi mô hình | Antigravity | Soạn `SYSTEM` prompt JSON có cấu trúc và bản nâng cấp luật G10 cho lượt 2 | Đối chiếu lỗi lượt 1 (`B08`, `B10`, `B12`), chốt thay đổi G10 và kiểm kết quả lượt 2 (`22/25 → 24/25`) | Nguyễn Ngọc Hiếu · Võ Công Minh |
| Đào data (viết script đếm) | Antigravity | Viết script thư viện chuẩn `evidence/count_stuck_signals.py` theo từ điển cột `data/preclass/` | Chạy lại script trên máy, đối chiếu mẫu số 436 HV hoạt động và các ví dụ ẩn danh (`L0287`, `L0708`, `L0616`...) | Trương Việt Công |
| Rà câu hỏi khảo sát | Antigravity | Rà câu dẫn dắt và rút gọn form 6 câu ẩn danh (~30 giây) | Tự tạo Google Form, gửi lớp L3A thu 22 phản hồi thật, xuất `evidence/survey/results.csv` không PII | Trương Việt Công · Khuất Tiến Minh |
| Viết câu thử (benchmark) | Antigravity | Gợi ý phân bổ 25 câu theo 4 lớp chỗ khó và viết các câu `tu_viet` (nguy cơ, tấn công, giáp ranh) | Thay 9/25 câu bằng câu nguyên văn từ khảo sát L3A (`nguoi_dung`), chạy `python run.py check` đạt 0 cảnh báo | Khuất Tiến Minh |
| Chấm cột `pass` | Thủ công + kiểm chéo | Không dùng LLM tự chấm; nhóm đối chiếu từng output với `pass_criterion` | Chấm nghiêm 25/25 câu ở `run-1.csv` và `run-2.csv`, chạy `python run.py score` xác nhận 0 `trace_mismatch` | Khuất Tiến Minh · Võ Công Minh |
| Slide, văn bản (`spec.md`, `demo-slides.html`) | Antigravity | Hỗ trợ trình bày `spec.md`, `eval/report.md`, `cost/cost-estimate.md` và xuất 1 file HTML 8 slide | Duyệt lát cắt, khóa chuẩn "đạt" CP2, kiểm mọi con số trong slide khớp 100% với file trong repo | Võ Công Minh |

**Cam kết không dùng AI để:** bịa người phỏng vấn/khảo sát/trích dẫn; sửa chuẩn "đạt" sau CP2; sửa kết quả hay trace các lượt đã chạy (`eval/run-*.csv`, `cost/simulate-*.csv`, `traces/`).
