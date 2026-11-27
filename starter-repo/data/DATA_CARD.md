# Data card — dữ liệu bản chạy thử và đào bằng chứng

> Bản khóa CP2 (27/11/2026), cập nhật bổ sung số khảo sát thật ở CP3.
> Không commit nguyên file data BTC cấp hay dữ liệu cá nhân thật; chỉ lưu số tổng hợp và mô tả xử lý.

## Dataset 1 · Nhật ký hành vi trang pre-class (`data/preclass/`)

| Trường | Thông tin |
|---|---|
| **Dùng để làm gì** | Đào bằng chứng hành vi học tập ở mức tổng hợp (`evidence/data-mining.md`) để kiểm chứng dấu hiệu "kẹt học" trên quy mô lớp AI20K. **Không** nạp vào prompt của model chạy thử. |
| **Từ đâu** | Data BTC cấp trong repo đề (`data/preclass/`), thu từ trang `preclass-online.com` của khoá AI20K Level 3–4, khoá 5. |
| **Xử lý những bước gì** | Đọc `column_dictionary.csv` và `event_types.csv`; lọc đúng mẫu số **436 học viên có hoạt động** (có ít nhất 1 sự kiện trong `events.csv`, trên tổng 721 tài khoản trong `learners.csv`); tổng hợp theo các chỉ báo hành vi kẹt học bằng script tái lập được (`evidence/count_stuck_signals.py`). Không định danh, không xếp hạng cá nhân. |
| **Số dòng / quy mô** | `learners.csv`: 721 tài khoản (**436 có hoạt động**) · `events.csv`: 107.709 dòng · `answers.csv`: 3.776 dòng · `chat.csv`: 1.260 dòng · `completed_items.csv`: 2.472 dòng · `class_events.csv`: 849 dòng · `rewards.csv`: 228 dòng. |
| **Phiên bản / ngày lấy** | Nhật ký từ `05/11/2026` đến `25/11/2026` (Day01 → Day13). |
| **Nhãn** | **Thật** (đã ẩn danh bởi BTC). |
| **Giới hạn** | **Không có câu chữ học viên viết** (chỉ có độ dài ký tự), không có dữ liệu tình trạng tinh thần hay lý do chủ quan khiến học viên kẹt; `learning_mode` và `prompt_version` chỉ có từ 25/11/2026. Do đó chỉ dùng đo *hành vi đã xảy ra* và bắt buộc kiểm chứng *lý do* bằng khảo sát ẩn danh ở CP3. |

## Dataset 2 · Tập câu đầu vào mô phỏng kiểm thử (`data/synthetic_stuck_inputs.csv`)

| Trường | Thông tin |
|---|---|
| **Dùng để làm gì** | Chỉ dùng để **kiểm thử kỹ thuật** (smoke test / thử định dạng luồng 3 bước `answer(text)`). **Tuyệt đối không** đưa vào `evidence/`, **không** dùng làm bằng chứng pain, và **không** tính vào tỷ lệ `≥1/3` câu từ người dùng/data thật trong `eval/benchmark.csv`. |
| **Từ đâu** | Nhóm tự viết / mô phỏng theo 6 loại kẹt và các tình huống biên của khoá AI20K (`source = tu_viet`). *(Lưu ý đồng bộ: file được tạo cục bộ ở phiên trước và chưa commit vào git; cần chép vào `starter-repo/data/` nếu dùng chạy thử cục bộ).* |
| **Xử lý những bước gì** | Viết tay 20 câu đầu vào đại diện cho các loại kẹt học tập, không chứa tên thật hay PII, gắn nhãn rõ `synthetic`. |
| **Số dòng / quy mô** | 20 dòng đầu vào mô phỏng. |
| **Phiên bản / ngày lấy** | Tạo ngày 27/11/2026 (trước CP2). |
| **Nhãn** | **`synthetic`** (dữ liệu tự dựng để kiểm thử). |
| **Giới hạn** | Không phản ánh phân bố ngôn ngữ hay tần suất kẹt thật của học viên AI20K; chỉ có giá trị kiểm thử luồng phần mềm. |

## Dataset 3 · Bộ câu thử đánh giá (`eval/benchmark.csv`) & Khảo sát CP3 *(dự kiến)*

| Trường | Thông tin |
|---|---|
| **Dùng để làm gì** | Đánh giá định lượng hệ thống theo 5 ngưỡng chuẩn "đạt" đã khóa tại `spec.md §7` và `eval/metric_spec.yaml`. |
| **Từ đâu** | Tại mốc CP2: 25 câu bao phủ 4 lớp chỗ khó, gồm **7 câu nguyên văn từ khảo sát sơ bộ học viên L3A** (`nguoi_dung: survey-L3A`) và **18 câu `tu_viet`** (4 nguồn sự thật, 8 mơ hồ, 5 ngoài phạm vi/tấn công, 8 đặc thù lĩnh vực). Tại mốc CP3: bổ sung thêm ≥2 câu từ phản hồi ngoài nhóm (lọc bỏ câu tự điền của thành viên nhóm) để đạt tỷ lệ `≥1/3` nguồn thật. |
| **Nhãn** | Mốc CP2: `nguoi_dung` (7/25) + `tu_viet` (18/25) · Mốc CP3: `nguoi_dung` (≥1/3) + `tu_viet`. |
| **Giới hạn** | Ở thời điểm khóa CP2 chưa có câu chữ thật từ học viên (do `data/preclass/` không lưu nội dung text và khảo sát lớp được phát tối 27/11). |
