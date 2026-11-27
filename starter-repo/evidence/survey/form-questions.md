# Bộ câu hỏi khảo sát ẩn danh — Hành vi khi gặp "chỗ kẹt" trong khoá AI20K

> Mục tiêu: Thu **≥20 phản hồi thật** từ học viên ngoài nhóm (lớp L3A / L3B) trước **CP3 10:00 Thứ Bảy 28/11/2026** để kiểm chứng nguyên nhân kẹt học (bổ sung cho bằng chứng hành vi trong `evidence/data-mining.md`) và lấy đầu vào thực tế (`nguoi_dung`) cập nhật vào `eval/benchmark.csv`.
>
> **Nguyên tắc an toàn & đạo đức:**
> - **Hoàn toàn ẩn danh:** Không thu họ tên, email, mã học viên (trừ câu cuối tuỳ chọn nếu người trả lời tự nguyện để lại cách liên hệ).
> - **Chỉ hỏi hành vi đã xảy ra trong học tập:** Không hỏi "bạn có thích sản phẩm này không?" (tránh câu dẫn dắt theo Mom Test) và **tuyệt đối không hỏi tình trạng tâm lý / sức khoẻ tinh thần**.

---

## Phần giới thiệu đầu Google Form

> Chào bạn! Nhóm mình đang làm bài toán Track A về **gỡ kẹt trong quá trình học AI20K** (pre-class, mini lab, bài tập). Form này hoàn toàn ẩn danh, chỉ mất khoảng **2 phút** (8 câu ngắn) hỏi về **lần gần nhất bạn bị kẹt khi học**. Cảm ơn bạn rất nhiều!

---

## Danh sách 8 câu hỏi Google Form

| # | Câu hỏi | Kiểu trả lời | Mục đích đo |
|---|---|---|---|
| 1 | Bạn hiện đang thuộc lớp nào trong khoá AI20K? | Chọn một: `Học viên L3A` · `Học viên L3B` · `Khác (ghi rõ)` | Xác nhận đúng đối tượng người dùng chính (học viên AI20K). |
| 2 | Lần gần nhất bạn bị **kẹt khi học** (pre-class, mini lab hoặc bài trên lớp) là khi nào? | Chọn một: `Hôm nay` · `Trong tuần này` · `Tuần trước` · `Lâu hơn` · `Chưa từng bị kẹt` | Đo độ gần và mức độ phổ biến của pain. |
| 3 | Trong 1 tuần học vừa qua, bạn gặp tình huống bị chững lại / kẹt khi học khoảng mấy lần? | Chọn một: `0 lần` · `1–2 lần` · `3–5 lần` · `Trên 5 lần` | Lấy thừa số tần suất thực tế (`lần/tháng`) cho §2 Impact và §8 Chi phí. |
| 4 | Ở lần kẹt gần nhất đó, vướng mắc của bạn thuộc kiểu nào gần nhất? | Chọn nhiều: `Chưa hiểu khái niệm / nội dung bài` · `Lỗi kỹ thuật / cài đặt / chạy code` · `Chưa biết chọn hướng làm hoặc ưu tiên bước nào` · `Học một mình, chưa quen ai để hỏi` · `Đuối nhịp / khó quay lại tập trung học` · `Lúc đó mình cũng chưa rõ mình đang kẹt ở đâu` | Đối chiếu trực tiếp với 6 **Loại kẹt** trong `spec.md`. |
| 5 | Khi gặp chỗ kẹt lần đó, bạn đã làm gì đầu tiên? | Chọn nhiều: `Tua lại video / đọc lại bài` · `Hỏi trợ giảng AI trên pre-class` · `Hỏi ChatGPT / công cụ AI bên ngoài` · `Nhắn hỏi bạn học` · `Nhắn Discord hỏi TA / lab coach` · `Đóng bài / bỏ qua để lúc khác` | Kiểm chứng giải pháp thay thế hiện tại (§0, §1). |
| 6 | Lần kẹt đó khiến bạn mất khoảng bao lâu để loay hoay (tính đến lúc gỡ được hoặc quyết định bỏ qua)? | Chọn một: `Dưới 5 phút` · `5–15 phút` · `15–30 phút` · `Trên 30 phút` · `Mình bỏ dở luôn phần đó` | Lấy thừa số thời gian tốn (`phút/lần`) cho §2 Impact. |
| 7 | Nếu lần đó bạn **chưa nhắn hỏi** TA, lab coach hoặc bạn học ngay, lý do lớn nhất là gì? | Chọn nhiều: `Không biết nên hỏi ai (bạn học, TA hay lab coach)` · `Chưa rõ mình đang kẹt chính xác ở chỗ nào để đặt câu hỏi` · `Ngại làm phiền hoặc ngại hỏi câu nghe chưa rõ ràng` · `Mình đã tự giải quyết được` · `Mình đã nhắn hỏi ngay` · `Khác (ghi rõ)` | Kiểm chứng giả định cốt lõi của lát cắt (rào cản gọi tên + chọn người nhận + mở lời). |
| 8 | Bạn có thể gõ lại **1–2 câu ngắn** mô tả đúng tình huống kẹt gần nhất của bạn (giống như cách bạn sẽ nhắn cho ai đó để nhờ giúp) không? *(Không ghi tên riêng hay thông tin cá nhân)* | Đoạn văn ngắn (tuỳ chọn, khuyến khích điền) | Thu câu đầu vào thật (`nguoi_dung`) để cập nhật ≥1/3 nguồn thật cho `eval/benchmark.csv` ở CP3. |

---

## Kế hoạch triển khai & lưu kết quả (CP3)

- **Kênh gửi:** Nhóm Discord/Zalo lớp L3A & L3B (tối Thứ Sáu 27/11/2026).
- **Giờ mở / chốt:** Mở tối 27/11/2026 · Chốt trước 09:00 sáng Thứ Bảy 28/11/2026 (kịp tổng hợp cho CP3 lúc 10:00).
- **Lưu trữ:** Xuất CSV ẩn danh (đã xoá Timestamp chi tiết nếu cần, kiểm tra không có PII) vào `evidence/survey/results.csv`, tổng hợp số liệu và ≥3 trích dẫn nguyên văn vào `evidence/summary.md`.
