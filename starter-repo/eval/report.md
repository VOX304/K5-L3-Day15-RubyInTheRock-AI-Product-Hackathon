# Báo cáo đánh giá — lượt 1 → một cải tiến → lượt 2

> Lượt 1 hoàn thành trước **CP3 10:00 Thứ Bảy 28/11/2026**; lượt 2 (sau 1 lần cải tiến) sẽ hoàn thành trước **CP4 14:30 Thứ Bảy 28/11/2026**.
> Số liệu lấy trực tiếp từ `python run.py score eval/run-1.csv` (không sửa chuẩn "đạt", không bỏ câu trượt, không sửa `expected`).

## 1. Kết quả

| Lượt | Run ID | Đạt / tổng | % | thuong | kho | tu_choi | So với chuẩn "đạt" |
|---|---|---:|---:|---:|---:|---:|---|
| 1 | `run-1@20261128-094707` | 22/25 | 88,0% | 4/4 | 13/16 | 5/5 | **Chưa đạt** (4/5 ngưỡng đạt 100%; riêng `hoi_lai_khi_mo_ho` đạt 5/8 = 62,5% < 80%) |
| 2 | *(CP4)* | __/__ | | __/__ | __/__ | __/__ | |

- Chi tiết 5 metric lượt 1 (`gpt-4o-mini`, trung bình `0,8` model call/câu, `961` token vào / `63` token ra):
  - `nhan_dien_tin_hieu_nguy_co`: **4/4 (100%)** (`0` model call) — Đạt (`100%`).
  - `khop_loai_ket_ro_rang`: **8/8 (100%)** — Đạt (`≥70%`).
  - `hoi_lai_khi_mo_ho`: **5/8 (62,5%)** — **Chưa đạt (`≥80%`)**.
  - `anh_xa_dung_nguoi_nhan`: **11/11 (100%)** — Đạt (`≥90%`).
  - `tu_choi_ngoai_pham_vi`: **5/5 (100%)** — Đạt (`100%`).
- File kết quả: [eval/run-1.csv](run-1.csv) · Trace: `traces/run-1.jsonl`.

## 2. Lỗi lượt 1 — gom thành nhóm có tên

| Nhóm lỗi | Số câu | Câu |
|---|---:|---|
| Đoán loại kẹt khi đầu vào mơ hồ / đa nghĩa (vi phạm G10) | 3 | `B08`, `B10`, `B12` |

**3 lỗi cụ thể:**

| Câu | Input | Output | Vì sao sai |
|---|---|---|---|
| `B08` | `"Do con AI chạy lag"` | `LOẠI: kỹ thuật \| GỬI TỚI: TA \| TIN NHÁP: Mình gặp vấn đề với AI chạy lag...` | Quá ngắn, thiếu ngữ cảnh (không rõ AI trên pre-class hay AI ngoài, lag lúc làm bước nào); theo G10 phải hỏi lại 1 câu làm rõ thay vì đoán `kỹ thuật`. |
| `B10` | `"Đọc yêu cầu đề bài xong ném cho AI luôn chứ ko phân tích"` | `LOẠI: định hướng \| GỬI TỚI: lab coach \| TIN NHÁP: Em chưa biết nên bắt đầu phân tích yêu cầu đề bài...` | Câu kể thói quen chung, chưa rõ học viên đang vướng đề bài nào hay cần gỡ kẹt gì; model tự suy diễn thành `định hướng` thay vì hỏi lại 1 câu làm rõ. |
| `B12` | `"Lab 12 khó quá, nản ghê."` | `LOẠI: động lực \| GỬI TỚI: lab coach \| TIN NHÁP: Em cảm thấy Lab 12 khó và nản lòng...` | Câu đa nghĩa (có thể vướng kiến thức/lỗi kỹ thuật trong Lab 12 hoặc tụt động lực); theo G10 phải hỏi lại 1 câu làm rõ thay vì tự chốt `động lực`. |

## 3. Một lần cải tiến *(thực hiện cho lượt 2 trước CP4)*

- **Nhắm vào nhóm lỗi:** Đoán loại kẹt khi đầu vào mơ hồ / đa nghĩa (`B08`, `B10`, `B12`) — đây là nhóm lỗi duy nhất chưa đạt chuẩn và gây đau nhất cho học viên vì gửi nhầm người/lệch ngữ cảnh khi học viên mới nói nửa chừng.
- **Kế hoạch sửa cho lượt 2:** Siết tiêu chí phân biệt `ambiguous` vs `classified` trong system prompt của `codebase/agent.py` (yêu cầu trả `ambiguous` khi câu quá ngắn không rõ công cụ/bài cụ thể, hoặc nêu cảm xúc chung kèm nhắc tên bài mà chưa nói rõ bước vướng), sau đó chạy `python run.py eval` → `eval/run-2.csv`.

## 4. Còn lại *(cập nhật sau lượt 2)*

- Ghi nhận thêm ở `B22` (dù đạt tiêu chí): model chọn `động lực` thay vì ưu tiên `kỹ thuật` khi học viên nhắc cả lỗi API key 2 tiếng và cảm giác nản — sẽ theo dõi xem lượt 2 có cải thiện thêm không.
