# Reflection — Võ Công Minh

1. **Vai trò + phần mình làm (trỏ tới file / commit):**
   - Vai trò: Đội trưởng nhóm **RubyInTheRock** (`L3A`, Track A — A6: Gỡ kẹt cho học viên AI20K).
   - Phần việc chính: Điều phối tiến độ 4 mốc CP1–CP4, chốt lát cắt 1 câu và phạm vi an toàn (không chẩn đoán tâm lý, không làm hộ bài, không tự gửi tin) trong `TEAMS.md`, `canvas.md` (`ace5e88`), `spec.md` (`83d2180`, `0a02fc0`), tổng hợp bảng chi phí (`cost/cost-estimate.md`) và dàn bài thuyết trình (`slides/outline.md`, `slides/demo-slides.html`).
2. **AI hỗ trợ mình thế nào (việc gì, công cụ gì, chỗ nào phải sửa lại output AI):**
   - Dùng AI (Antigravity / Claude) để cấu trúc hoá `spec.md`, rà soát sự đồng bộ giữa 5 metric và 25 câu thử, và dựng nhanh bản slide HTML 8 trang.
   - Phần phải tự kiểm và chỉnh: ép giữ đúng format máy quét `TEAMS.md`, không dùng dữ liệu chưa kiểm chứng, và đối chiếu từng con số trên slide về đúng file `eval/report.md` và `cost/simulate-1-summary.md`.
3. **Một câu thử trượt của nhóm và mình học được gì từ nó:**
   - Ở lượt 1 (`run-1@20261128-094707`), câu `B12` (*"Lab 12 khó quá, nản ghê."*) bị model đoán thành `động lực → lab coach` thay vì hỏi lại 1 câu làm rõ.
   - Bài học rút ra: khi người học nói câu đa nghĩa, việc AI "nhiệt tình đoán hộ" rất dễ đẩy sai người nhận; áp dụng chặt nguyên tắc **G10** (thu hẹp phạm vi bằng 1 câu hỏi làm rõ) giúp lượt 2 tăng từ `88%` lên `96%` và đạt trọn 5/5 ngưỡng.
