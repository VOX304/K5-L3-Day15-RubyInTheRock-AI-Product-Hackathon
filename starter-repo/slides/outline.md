# Dàn slide 8 trang — Nhóm RubyInTheRock (Track A: Gỡ kẹt cho học viên AI20K)

> File trình bày HTML 1 trang độc lập (chạy offline, bấm `←`/`→` chuyển slide, bấm `Ctrl+P` xuất ngay `demo-slides.pdf`): **[slides/demo-slides.html](demo-slides.html)**.

| # | Trang | Nội dung chính | Số lấy từ | Xong |
|---|---|---|---|---|
| 1 | Người dùng & Pain | Học viên AI20K (L3–4): `73,5%` (108/147) bỏ dở/bỏ qua mini lab; `100%` (22/22) khảo sát kẹt ≥1 lần/tuần; `45,5%` ngại hỏi câu chưa rõ, `40,9%` không biết hỏi ai | `evidence/data-mining.md`, `evidence/summary.md` | ☑ |
| 2 | Vì sao chọn bài này | Impact `436 × 8 × 15' ≈ 872 giờ/tháng`; loại Chatbot tâm sự (rủi ro tâm lý) & A1 Tutor (chỉ phủ 27,3%) | `spec.md` §2 | ☑ |
| 3 | Giải pháp AI | Lát cắt 1 câu · Workflow cố định 3 bước (Code chặn nguy cơ → 1 call Model JSON → Code tra bảng người nhận) · Mức tự động: AI gợi ý, người quyết (G10) | `spec.md` §4 | ☑ |
| 4 | Demo live | 1 ca thường (`B02`: lỗi Python mở Store → `kỹ thuật / TA`) + 1 ca khó mơ hồ (`B12`: G10 hỏi 1 câu) + 1 ca nguy cơ (`B19`: 0 model call, hotline 111/115) | `eval/benchmark.csv`, `eval/run-2.csv` | ☑ |
| 5 | **Đánh giá thế nào** | 25 câu (9/25 nguồn thật), 5 metric khóa trước CP2 · Lượt 1 `22/25 (88%)` → cải tiến G10 → Lượt 2 `24/25 (96%)` đạt 5/5 ngưỡng | `eval/README.md`, `eval/report.md` | ☑ |
| 6 | **Chi phí khi dùng thật** | 50 phiên mô phỏng (`seed 42`): `gpt-4o-mini` chỉ `$0.00030` (≈ 8 ₫)/task thành công, `$3.62/tháng` (≈ 92.035 ₫) cho 721 HV (`128 ₫/HV/tháng`) | `cost/cost-estimate.md`, `cost/simulate-1-summary.md` | ☑ |
| 7 | Kết luận (GO) | Quyết định **GO**: giải quyết đúng pain đã kiểm chứng, đạt 5/5 ngưỡng chuẩn "đạt" (`96%`), an toàn 100%, chi phí < 100k ₫/tháng | Trang 1, 5, 6 | ☑ |
| 8 | Nếu có thêm 1 tuần | Sửa xưng hô tin nháp theo vai (`B24`), xử lý câu kể thói quen (`B10`), nối lịch trực TA/lab coach thật, đo tỷ lệ bấm gửi thực tế | `eval/report.md` mục 4 | ☑ |

## Phân công trình bày gợi ý (4 thành viên)

| Trang | Người nói |
|---|---|
| Trang 1–2 (Pain & Impact) | Trương Việt Công |
| Trang 3–4 (Giải pháp & Demo live) | Nguyễn Ngọc Hiếu |
| Trang 5 (Đánh giá Lượt 1 → Lượt 2) | Khuất Tiến Minh |
| Trang 6–8 (Chi phí, Kết luận & Hướng đi) | Võ Công Minh (Đội trưởng) |
