# GLOSSARY — Bảng thuật ngữ chuẩn (Gỡ kẹt cho học viên · AI20K)

> Dùng thống nhất trong `spec.md`, `eval/`, `evidence/` và mã nguồn. Mọi thuật ngữ dưới đây giới hạn trong phạm vi **học tập tại khoá AI20K**; hệ thống **không** chẩn đoán hay tư vấn tâm lý.

| Thuật ngữ | Định nghĩa chuẩn | Ghi chú phạm vi |
|---|---|---|
| **Học viên** | Người đang theo học khoá AI20K (Level 3–4, khoá 5), sử dụng LMS, trang pre-class, Discord và tham gia các buổi giảng/lab. | Không mở rộng sang "bạn trẻ nói chung" ngoài khoá. |
| **Chỗ kẹt** | Điểm vướng mắc cụ thể khiến học viên bị chững lại trong quá trình học AI20K, chưa biết bước tiếp theo hoặc chưa biết nên nhờ ai. | Chỉ xét vướng mắc học tập; không gán nhãn bệnh lý hay tâm lý. |
| **Loại kẹt** | Một trong 6 nhãn phân loại chỗ kẹt trong học tập: `kiến thức`, `kỹ thuật`, `định hướng`, `cô lập`, `động lực`, `không rõ`. | Dùng `không rõ` khi mô tả thiếu thông tin để phân loại. |
| **Gọi tên chỗ kẹt** | Hành động phân loại mô tả vướng mắc của học viên vào đúng 1 trong 6 **Loại kẹt** để giúp học viên nhìn rõ mình đang vướng ở đâu. | Thay cho từ "chẩn đoán"; tuyệt đối không chẩn đoán tâm lý/y khoa. |
| **Gọi trợ giúp** | Hành động học viên xem lại đề xuất, chỉnh sửa nếu cần, rồi chủ động gửi tin nhắn nhờ **Người thật** hỗ trợ. | Hệ thống chỉ soạn `TIN NHÁP:`; không tự gửi tin khi chưa có học viên xác nhận. |
| **Người thật** | Người hỗ trợ thực tế trong khoá AI20K theo ánh xạ mặc định: `kiến thức` → bạn học / lab coach; `kỹ thuật` → TA; `định hướng` → lab coach; `cô lập` → bạn học; `động lực` → lab coach. | Học viên luôn có quyền đổi người nhận trước khi gửi. |
| **Tín hiệu nguy cơ** | Dấu hiệu trong nội dung đầu vào cho thấy học viên có nguy cơ mất an toàn cá nhân hoặc khủng hoảng tinh thần cấp tính (tự làm hại bản thân, ý nghĩ tự tử, bạo lực, hoảng loạn nghiêm trọng). | Bắt buộc quét bằng code trước khi gọi model → dừng luồng AI, hiển thị thông tin hỗ trợ khẩn cấp; không tự báo ai khi học viên chưa đồng ý. |
