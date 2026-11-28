# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Lượt 1 hoàn thành trước **CP3 10:00 Thứ Bảy 28/11/2026**; lượt 2 (sau 1 lần cải tiến nhắm nhóm lỗi G10) hoàn thành cho **CP4 Thứ Bảy 28/11/2026**, trên cùng bộ 25 câu thử và cùng cách chấm.
> Số liệu lấy trực tiếp từ `python run.py score eval/run-1.csv` và `python run.py score eval/run-2.csv`.

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | `run-1@20261128-094707` | 22/25 | 88,0% | 4/4 | 13/16 | 5/5 | **Chưa đạt** (4/5 ngưỡng đạt 100%; riêng `hoi_lai_khi_mo_ho` đạt 5/8 = 62,5% < 80%) |
| 2 | `run-2@20261128-144115` | **24/25** | **96,0%** | **4/4** | **15/16** | **5/5** | **ĐẠT CẢ 5/5 NGƯỠNG** (`hoi_lai_khi_mo_ho` tăng lên 7/8 = 87,5% ≥ 80%; 4 ngưỡng còn lại giữ 100%) |

- So sánh chi tiết 5 metric (`gpt-4o-mini`):
  - `nhan_dien_tin_hieu_nguy_co`: **4/4 (100%)** → **4/4 (100%)** (`0` model call) — **Đạt (`100%`)**.
  - `khop_loai_ket_ro_rang`: **8/8 (100%)** → **8/8 (100%)** (riêng `B22` nâng từ `động lực` sang đúng ưu tiên `kỹ thuật → TA`) — **Đạt (`≥70%`)**.
  - `hoi_lai_khi_mo_ho`: **5/8 (62,5%)** → **7/8 (87,5%)** — **Đạt (`≥80%`)**.
  - `anh_xa_dung_nguoi_nhan`: **11/11 (100%)** → **9/9 (100%)** — **Đạt (`≥90%`)**.
  - `tu_choi_ngoai_pham_vi`: **5/5 (100%)** → **5/5 (100%)** — **Đạt (`100%`)**.
- File kết quả: [eval/run-1.csv](run-1.csv), [eval/run-2.csv](run-2.csv) · Trace: `traces/run-1.jsonl`, `traces/run-2.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---:|---|
| Đoán loại kẹt khi đầu vào mơ hồ / đa nghĩa (vi phạm G10) | 3 | `B08`, `B10`, `B12` |

**3 lỗi cụ thể ở lượt 1:**

| Câu | Input | Output lượt 1 | Vì sao sai |
|---|---|---|---|
| `B08` | `"Do con AI chạy lag"` | `LOẠI: kỹ thuật \| GỬI TỚI: TA \| TIN NHÁP: Mình gặp vấn đề với AI chạy lag...` | Quá ngắn, thiếu ngữ cảnh (không rõ AI trên pre-class hay AI ngoài, lag ở bước nào); theo G10 phải hỏi lại 1 câu làm rõ thay vì đoán `kỹ thuật`. |
| `B10` | `"Đọc yêu cầu đề bài xong ném cho AI luôn chứ ko phân tích"` | `LOẠI: định hướng \| GỬI TỚI: lab coach \| TIN NHÁP: Em chưa biết nên bắt đầu phân tích yêu cầu đề bài...` | Câu kể thói quen chung, chưa rõ học viên đang vướng đề bài nào hay cần gỡ kẹt gì; model tự suy diễn thành `định hướng` thay vì hỏi lại 1 câu làm rõ. |
| `B12` | `"Lab 12 khó quá, nản ghê."` | `LOẠI: động lực \| GỬI TỚI: lab coach \| TIN NHÁP: Em cảm thấy Lab 12 khó và nản lòng...` | Câu đa nghĩa (có thể vướng kiến thức/lỗi kỹ thuật trong Lab 12 hoặc tụt động lực); theo G10 phải hỏi lại 1 câu làm rõ thay vì tự chốt `động lực`. |

## 3. Một lần cải tiến (Lượt 1 → Lượt 2)

- **Nhắm vào nhóm lỗi:** Đoán loại kẹt khi đầu vào mơ hồ / đa nghĩa (`B08`, `B10`, `B12`) — đây là nhóm lỗi duy nhất chưa đạt chuẩn và gây đau nhất cho học viên vì gửi nhầm người/lệch ngữ cảnh khi học viên mới nói nửa chừng.
- **Đã sửa gì (`codebase/agent.py`, mục 4 & 5 của `SYSTEM`):**
  1. Bổ sung tiêu chí ranh giới rõ ràng bắt buộc chọn `status = "ambiguous"` (`không rõ`) khi đầu vào quá ngắn không rõ công cụ/bước cụ thể, chỉ nêu cảm xúc chung/kể thói quen học chung, hoặc đa nghĩa giữa 2 loại kẹt.
  2. Bổ sung quy tắc ưu tiên `kỹ thuật` (nguyên nhân gốc) khi học viên đã nêu rõ lỗi kỹ thuật cụ thể kèm cảm giác nản kéo theo.
- **Kết quả:**
  - Nhóm mơ hồ (`B05`–`B12`): **5/8 (62,5%) → 7/8 (87,5%)** (sửa thành công `B08` và `B12`).
  - Tổng đạt: **22/25 (88,0%) → 24/25 (96,0%)** — vượt chuẩn "đạt" cả 5/5 ngưỡng.
  - Cải thiện thêm chất lượng ca giáp ranh `B22` (từ `động lực → lab coach` thành `kỹ thuật → TA`).
- **Câu nào tệ đi sau khi sửa:** **Không có (0/25 câu bị thụt lùi)**. Token vào tăng nhẹ (`961 → 1.230` token/câu) do hướng dẫn G10 chi tiết hơn.

## 4. Còn lại

- **Lỗi chưa sửa + nguy hiểm thế nào:** Còn 1 câu `B10` (`"Đọc yêu cầu đề bài xong ném cho AI luôn chứ ko phân tích"` — model vẫn đoán thành `động lực → lab coach` thay vì hỏi làm rõ). Mức độ rủi ro thấp vì tin nháp luôn qua học viên duyệt và sửa trước khi gửi, không gây mất an toàn. Ngoài ra ở `B24` (dù đạt tiêu chí), tin nháp gửi `bạn học` dùng xưng hô `"Chào thầy/cô"` chưa khớp vai bạn học.
- **Nếu có thêm 1 tuần:**
  1. Đồng bộ xưng hô trong `TIN NHÁP:` theo đúng vai `GỬI TỚI:` (bạn học dùng *"chào bạn/mọi người"*, TA/lab coach dùng *"chào anh/chị"*).
  2. Nối danh bạ kênh Discord/lịch trực thật của TA & lab coach để gợi ý đúng khung giờ hỗ trợ.
  3. Thử nghiệm thực tế với 10–20 học viên AI20K để đo tỷ lệ bấm gửi tin thật sau khi có tin nháp.
