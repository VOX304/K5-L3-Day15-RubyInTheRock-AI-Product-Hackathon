# Đào data — cách đếm và kết quả (`data/preclass/`)

> Nguồn bằng chứng định lượng chính ở mức tổng hợp (không định danh cá nhân, không xếp hạng học viên).
> Script tái lập: [evidence/count_stuck_signals.py](count_stuck_signals.py) (chỉ dùng thư viện chuẩn Python; chạy `python evidence/count_stuck_signals.py` từ `starter-repo/`).

## 1. Cách đếm — viết TRƯỚC khi chạy

- **Data dùng:** Bộ nhật ký hành vi ẩn danh `data/preclass/` (`learners.csv`, `events.csv`, `answers.csv`, `chat.csv`, `completed_items.csv`), ghi từ `05/11/2026` đến `25/11/2026` (Day01 → Day13).
- **Đếm gì:** Các chỉ báo hành vi "kẹt học" ở mức tổng hợp theo từng học viên (`hv`), gồm:
  1. Mở bài giảng/video (`lecture_opened` / `video_opened`) nhưng chưa hoàn thành bất kỳ mục nào (`0` dòng trong `completed_items.csv`).
  2. Mở mini lab (`lab_opened`) nhưng không hoàn thành (`lab_completed` với `skipped != true`) hoặc bấm bỏ qua (`skipped = true`).
  3. Tua ngược video nhiều lần (`video_seeked` với `to < from`, tổng `≥ 3` lần).
  4. Trả lời sai ngay ở lần đầu (`answers.csv` với `lan_thu = 1` và `was_correct = False`) hoặc phải làm lại (`lan_thu >= 2`).
  5. Bỏ qua câu hỏi giữa video (`quiz_item_dismissed` với `skipped_stop = true`).
  6. Hỏi lặp lại cùng một câu/mục với trợ giảng AI (`chat_sent` với `ask_count >= 2`).
  7. Bắt đầu gõ (`typing_started`) nhưng chưa từng gửi (`text_submitted = 0`).
- **Mẫu số chính:** **N = 436 học viên có hoạt động** (số `hv` duy nhất xuất hiện trong `events.csv`, trên tổng số 721 tài khoản trong `learners.csv`). Với một số chỉ báo có điều kiện (như mở lab, trả lời câu hỏi, nhắn chat), ghi song song cả tỷ lệ trên mẫu số chính `436` và trên mẫu số con tương ứng để tránh hiểu nhầm.
- **Script:** `python evidence/count_stuck_signals.py` (chạy từ thư mục `starter-repo/`).

## 2. Đọc trước, đếm sau

Đã đọc toàn bộ `data/preclass/README.md`, `column_dictionary.csv` (71 cột trên 7 bảng) và `event_types.csv` (38 loại sự kiện). Các *kiểu* hành vi nổi bật quan sát được trước khi tổng hợp:
- Có khoảng cách lớn giữa tổng tài khoản tạo (`721`) và số người thực sự có hoạt động (`436`), nên không được lấy `721` làm mẫu số.
- Nhật ký không có nội dung câu chữ học viên viết, nhưng ghi rất rõ điểm chững lại: tua ngược video (`video_seeked`), đóng bỏ qua quiz (`quiz_item_dismissed`), bấm bỏ qua mini lab (`lab_completed` với `skipped = true`), hỏi lặp lại AI (`ask_count >= 2`), và gõ rồi xoá/không gửi (`typing_started`, `text_deleted`, `text_submitted`).

## 3. Kết quả tổng hợp

| Chỉ báo hành vi "kẹt học" | x / N (mẫu số chính 436) | % | Mẫu số con & ghi chú |
|---|---:|---:|---|
| Mở bài/video nhưng chưa hoàn thành mục nào (`0 completed_items`) | 239 / 436 | 54,8% | Hơn một nửa học viên có hoạt động mở bài nhưng chưa chốt xong mục nào |
| Tua ngược video `≥ 3` lần (`video_seeked`, `to < from`) | 114 / 436 | 26,1% | Dấu hiệu phải xem lại đoạn khó nhiều lần |
| Mở mini lab nhưng bỏ dở hoặc bấm bỏ qua | 108 / 436 | 24,8% | Trên 147 HV có mở lab: **108/147 (73,5%)** |
| — *Trong đó:* bấm bỏ qua mini lab (`skipped = true`) | 63 / 436 | 14,4% | Trên 147 HV có mở lab: **63/147 (42,9%)** |
| Trả lời sai ngay lần đầu (`lan_thu = 1`, `was_correct = False`) | 73 / 436 | 16,7% | Trên 173 HV có nộp câu trả lời: **73/173 (42,2%)** |
| Phải làm lại câu hỏi / bước thực hành (`lan_thu >= 2`) | 9 / 436 | 2,1% | Trên 173 HV có nộp câu trả lời: **9/173 (5,2%)** |
| Bỏ qua câu hỏi giữa video (`skipped_stop = true`) | 17 / 436 | 3,9% | Đóng câu hỏi bật lên mà không trả lời |
| Hỏi trợ giảng AI (`chat_sent >= 1`) | 145 / 436 | 33,3% | 1.260 lượt chat tổng cộng |
| — *Trong đó:* hỏi lặp lại cùng câu/mục (`ask_count >= 2`) | 8 / 436 | 1,8% | Trên 145 HV có chat AI: **8/145 (5,5%)** |
| Bắt đầu gõ (`typing_started`) nhưng không gửi (`text_submitted = 0`) | 17 / 436 | 3,9% | Trên 141 HV có gõ: **17/141 (12,1%)** |
| **Tổng hợp: Có ít nhất 1 chỉ báo kẹt học** | **394 / 436** | **90,4%** | Rất phổ biến (gồm cả nhóm mở bài chưa hoàn thành mục nào) |
| **Tổng hợp: Có ít nhất 2 chỉ báo kẹt học đồng thời** | **107 / 436** | **24,5%** | **Gần 1/4 học viên hoạt động gặp nhiều dấu hiệu kẹt lặp lại** |

**Kết luận sơ bộ từ data:** Hành vi chững lại khi học pre-class và mini lab là có thật và rõ rệt: **73,5%** học viên mở mini lab (`108/147`) bỏ dở hoặc bấm bỏ qua, **26,1%** học viên hoạt động (`114/436`) phải tua ngược video ≥3 lần, và **24,5%** (`107/436`) xuất hiện đồng thời từ 2 chỉ báo kẹt học trở lên.

## 4. ≥5 ví dụ cụ thể *(mã đã ẩn danh, không đoán ai là ai)*

1. `L0287` — `lab_completed` trên `d01-lab-ban-la-llm`: dừng ở `1/2` bước và bấm bỏ qua (`skipped = true`).
2. `L0665` — `lab_completed` trên `d01-lab-ban-la-llm`: dừng ở `1/2` bước và bấm bỏ qua (`skipped = true`).
3. `L0453` — `lab_completed` trên `d02-lab-cham-gate`: dừng ở `2/3` bước và bấm bỏ qua (`skipped = true`).
4. `L0708` — `chat_sent` (`ref_id = C00747`, `coach_state = da_lam`): phải hỏi lặp lại trợ giảng AI lần thứ 2 (`ask_count = 2`) về cùng một câu.
5. `L0400` — `chat_sent` (`ref_id = C00846`, `coach_state = chua_lam`): hỏi lặp lại AI lần thứ 2 (`ask_count = 2`) khi chưa làm xong bài.
6. `L0616` — Xuất hiện đồng thời **5** chỉ báo kẹt học (gồm `23` câu sai ngay lần đầu và `90` lần tua ngược video).

## 5. Giới hạn của data

- Data chỉ cho biết học viên **đã làm gì** (bỏ dở lab, tua ngược, sai lần đầu, gõ rồi không gửi), **không cho biết vì sao** (kẹt kiến thức, lỗi kỹ thuật, mất định hướng, cô lập hay tụt động lực) và **không có câu chữ thật** học viên viết.
- Một phần học viên mở bài nhưng `0 completed_items` có thể chỉ vào xem thử giao diện chứ chưa chắc đang kẹt.
- → **Kiểm chứng bắt buộc ở CP3:** Triển khai khảo sát ẩn danh 8 câu hỏi hành vi tại [evidence/survey/form-questions.md](survey/form-questions.md) để thu ≥20 phản hồi thật từ học viên AI20K, đối chiếu lý do kẹt và rào cản ngại hỏi / không biết hỏi ai.
