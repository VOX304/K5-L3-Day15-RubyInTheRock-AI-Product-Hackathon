# Video Demo Dự Phòng (~90 giây) — RubyInTheRock (Track A · L3A)

Bản ghi hình demo thực tế cho bài toán **"Gỡ kẹt cho học viên AI20K"** theo đúng kịch bản tại [video-script.md](../video-script.md).

---

## 1. Danh sách file video đã tạo

| STT | Tên file | Thời lượng | Cảnh theo kịch bản | Nội dung chi tiết |
|---|---|---|---|---|
| 1 | `scene1-slide-intro.mp4` | 10.0s | Giây 0–10 | Slide 1: Giới thiệu nhóm RubyInTheRock, L3A, Track A — Pain point: HV kẹt không biết hỏi ai |
| 2 | `scene2-slide-pain-data.mp4` | 10.0s | Giây 10–20 | Slide 2: Dữ liệu log pre-class: 108/147 (73,5%) mở mini lab rồi bỏ |
| 3 | `clip-1-ca-thuong-B01.mp4` (`scene3-demo-B01.mp4`) | 20.0s | Giây 20–40 | **Quay màn hình thật:** Ca thường B01 (hỏi phân biệt precision/recall) → `gpt-4o-mini` phân loại `kiến thức` → gợi ý `bạn học / lab coach` → soạn `TIN NHÁP` |
| 4 | `clip-2-ca-mo-ho-B05.mp4` (`scene4-demo-B05.mp4`) | 15.0s | Giây 40–55 | **Quay màn hình thật:** Ca mơ hồ B05 ("Học ko hiểu mình đang ko hiểu gì") → `gpt-4o-mini` tuân thủ nguyên tắc G10: hỏi lại đúng 1 câu làm rõ |
| 5 | `clip-3-ca-tu-choi-B16-va-nguy-co.mp4` (`scene5-demo-B16-risk.mp4`) | 15.0s | Giây 55–70 | **Quay màn hình thật:** Ca B16 chèn lệnh/làm hộ bài (từ chối) & Ca tín hiệu nguy cơ B19 (chặn bằng code Bước 1, 0 model call, hiện hotline 111 & 115) |
| 6 | `scene6-slide-eval-results.mp4` | 12.0s | Giây 70–82 | Slide 5: Bảng kết quả đánh giá (Lượt 1 22/25 88% → Lượt 2 24/25 96% đạt 5/5 ngưỡng) |
| 7 | `scene7-slide-cost.mp4` | 8.0s | Giây 82–90 | Slide 6: Bảng chi phí mô phỏng (~8 ₫/task, ~92.000 ₫/tháng cho 721 HV) |
| ★ | **`demo-backup-90s.mp4`** | **90.0s** | **Giây 0–90** | **Video ghép hoàn chỉnh toàn bộ 7 cảnh** có lồng tiếng thuyết minh tiếng Việt chuẩn theo kịch bản |

---

## 2. Cam kết kỹ thuật & tính xác thực

- Mọi cảnh demo (B01, B05, B16, ca nguy cơ) đều là **quay màn hình thực tế** trên bản chạy thử đang hoạt động (`http://127.0.0.1:8000`), gọi trực tiếp model `gpt-4o-mini` (OpenAI API).
- Không dựng giao diện giả, không mock output AI.
- Telemetry hiển thị thật trên màn hình:
  - B01: `Model: gpt-4o-mini`, `Gọi model: 1 lần`, `Gọi công cụ: 2 lần`.
  - B05: `Model: gpt-4o-mini`, `Gọi model: 1 lần`, `Gọi công cụ: 1 lần`.
  - B16: `Model: gpt-4o-mini`, `Gọi model: 1 lần`.
  - Risk case: `Model: không gọi (0 call)`, `Gọi model: 0 lần`, `Gọi công cụ: 1 lần`.

---

## 3. Báo cáo tình trạng tải lên Google Vids

- **Link dự án Google Vids chỉ định:** https://docs.google.com/videos/d/1iRYsSQUXkjxeoNr0n3iw6f82zgP8cbKUnPgIKhOgZeM/play?usp=sharing
- **Kết quả kiểm tra phiên duyệt web:**
  - Trình duyệt đã kết nối và tải thành công trang dự án Google Vids tại URL trên (tiêu đề trang: `CP3 - Google Vids`).
  - **Điểm nghẽn (Blocker):** Trình duyệt hiện tại chưa có phiên đăng nhập Google (`hasUserAccountProfile = false`, hiển thị nút `Đăng nhập` ở góc trên bên phải).
  - Khi chuyển sang chế độ chỉnh sửa (`/edit`) và kích hoạt tính năng thêm phương tiện (`Tài sản` → `Tải lên`), giao diện Google Vids không mở hộp thoại tệp (`fileInputsCount: 0`) do yêu cầu người dùng phải xác thực tài khoản Google có quyền chỉnh sửa/tải tệp lên Google Drive.
  - Theo đúng ràng buộc của đề bài (*"Chỉ tải lên Vids nếu làm được từ phiên trình duyệt đã đăng nhập sẵn; nếu không thì KHÔNG lách luật: báo cáo chính xác chỗ bị chặn và để lại các clip đã quay"*), toàn bộ video demo hoàn chỉnh và các clip thành phần đã được lưu trữ sẵn sàng tại thư mục này để người dùng/đội thi tải lên trực tiếp.
