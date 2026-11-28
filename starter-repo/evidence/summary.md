# Tổng hợp bằng chứng pain (CP3)

> Hoàn thành cho **CP3 (10:00 Thứ Bảy 28/11/2026)**. Kết hợp 2 nguồn độc lập đạt ngưỡng: **đào dữ liệu hành vi thật (`data/preclass/`)** và **khảo sát ẩn danh học viên AI20K (`n = 22`)**.

## 1. Nguồn đã dùng

| Nguồn | Đạt ngưỡng? | File |
|---|---|---|
| Đào data (x/N, %, cách đếm chạy lại được, ≥5 ví dụ) | ☑ Đạt (436 HV hoạt động, script tái lập) | [evidence/data-mining.md](data-mining.md) · [count_stuck_signals.py](count_stuck_signals.py) |
| Phỏng vấn (≥3 người ngoài nhóm, đúng người dùng) | ☐ Không dùng (bỏ theo kế hoạch CP1) | — |
| Khảo sát (≥20 người, đúng người dùng AI20K) | ☑ Đạt (`n = 22` phản hồi lớp L3A) | [evidence/survey/form-questions.md](survey/form-questions.md) · [results.csv](survey/results.csv) |

*\*Lưu ý minh bạch:* Form thu được 22 phản hồi từ lớp L3A tối 27/11/2026 (nhóm cần xuất `evidence/survey/results.csv` ẩn danh và lọc bỏ bất kỳ lượt điền thử nào của thành viên nhóm nếu có để đảm bảo toàn bộ là phản hồi ngoài nhóm).

---

## 2. Số chính

### A. Đào dữ liệu hành vi (`data/preclass/`, mẫu số `N = 436` học viên có hoạt động)
- **108/147 (73,5%)** học viên mở mini lab bị bỏ dở hoặc bấm bỏ qua (`108/436 = 24,8%`); trong đó bấm bỏ qua (`skipped = true`) là **63/147 (42,9%)**.
- **114/436 (26,1%)** học viên hoạt động phải tua ngược video `≥ 3` lần (`video_seeked`, `to < from`).
- **73/173 (42,2%)** học viên có trả lời câu hỏi bị sai ngay lần đầu (`lan_thu = 1`, `was_correct = False`).
- **107/436 (24,5%)** học viên hoạt động xuất hiện đồng thời **≥ 2 chỉ báo kẹt học** (**394/436 = 90,4%** có ≥ 1 chỉ báo).
- **17/141 (12,1%)** học viên bắt đầu gõ (`typing_started`) nhưng không gửi (`text_submitted = 0`).

### B. Khảo sát ẩn danh học viên lớp L3A (`n = 22`, Google Form tối 27/11/2026)
- **Tần suất kẹt trong 1 tuần qua:**
  - `0 lần`: **0/22 (0%)**
  - `1–2 lần`: **9/22 (40,9%)**
  - `3–5 lần`: **5/22 (22,7%)**
  - `Trên 5 lần`: **8/22 (36,4%)**
  - → **22/22 (100%)** có kẹt ít nhất 1 lần/tuần; **13/22 (59,1%)** kẹt từ **3 lần/tuần trở lên**.
- **Kiểu kẹt gặp ở lần gần nhất *(chọn nhiều)*:**
  - Lỗi kỹ thuật / cài đặt / chạy code: **13/22 (59,1%)**
  - Chưa hiểu khái niệm / nội dung bài: **10/22 (45,5%)**
  - Học một mình, chưa quen ai để trao đổi (`cô lập`): **9/22 (40,9%)**
  - Lúc đó cũng chưa rõ mình đang kẹt ở đâu (`không rõ`): **6/22 (27,3%)**
  - Đuối nhịp / khó quay lại tập trung học (`động lực`): **5/22 (22,7%)**
  - Chưa biết chọn hướng làm hoặc ưu tiên bước nào (`định hướng`): **4/22 (18,2%)**
- **Cách xử lý đầu tiên khi kẹt *(chọn nhiều)*:**
  - Hỏi ChatGPT/Claude/Gemini/Deepseek ngoài: **14/22 (63,6%)**
  - Tua lại video / đọc lại bài: **10/22 (45,5%)**
  - Hỏi trợ giảng AI trên pre-class: **6/22 (27,3%)**
  - Nhắn bạn học: **5/22 (22,7%)**
  - Đóng bài / bỏ qua: **3/22 (13,6%)**
  - Nhắn Discord hỏi TA / lab coach: **2/22 (9,1%)**
- **Lý do lớn nhất khiến chưa nhắn hỏi TA / lab coach / bạn học ngay *(chọn nhiều)*:**
  - Ngại làm phiền hoặc ngại hỏi câu nghe chưa rõ: **10/22 (45,5%)**
  - Không biết nên hỏi ai (bạn học, TA hay lab coach): **9/22 (40,9%)**
  - Chưa rõ mình kẹt chính xác ở đâu để đặt câu hỏi: **7/22 (31,8%)**
  - Tự giải quyết được: **3/22 (13,6%)** · Đã nhắn hỏi ngay: **2/22 (9,1%)**

---

## 3. ≥5 trích dẫn & ví dụ nguyên văn (đã ẩn danh)

1. *"Học ko hiểu mình đang ko hiểu gì"* — Phiếu khảo sát L3A (câu mô tả chỗ kẹt).
2. *"Kiến thức quá nhiều ko biết nên vá chỗ nào trước"* — Phiếu khảo sát L3A.
3. *"sos ong co hieu phan nay ko???"* — Phiếu khảo sát L3A.
4. *"Đọc yêu cầu đề bài xong ném cho AI luôn chứ ko phân tích"* — Phiếu khảo sát L3A.
5. *"Em cài Python xong rồi mà gõ python ở terminal nó lại mở Store. Em thiếu bước nào vậy ạ?"* — Phiếu khảo sát L3A.
6. `L0287` & `L0665` — Dữ liệu `data/preclass/events.csv`: mở mini lab `d01-lab-ban-la-llm`, dừng ở `1/2` bước rồi bấm bỏ qua (`skipped = true`).
7. `L0708` — Dữ liệu `data/preclass/events.csv` (`ref_id = C00747`): phải hỏi lặp lại trợ giảng AI lần thứ 2 (`ask_count = 2`) trên cùng một câu.

---

## 4. Các nguồn có khớp nhau không

- **Khớp rất chặt:**
  - `data/preclass/` cho thấy **73,5%** học viên mở mini lab bỏ dở/bỏ qua và **26,1%** tua ngược video ≥3 lần → khớp với khảo sát khi **59,1%** báo gặp lỗi kỹ thuật/cài đặt/chạy code, **45,5%** chưa hiểu khái niệm và **45,5%** chọn tua lại video/đọc lại bài đầu tiên.
  - `data/preclass/` cho thấy chỉ **33,3%** nhắn trợ giảng AI pre-class và **12,1%** người bắt đầu gõ nhưng bỏ không gửi → khớp với khảo sát khi chỉ **27,3%** hỏi trợ giảng AI pre-class và chỉ **9,1%** nhắn Discord hỏi TA/lab coach, trong khi rào cản lớn nhất là **ngại hỏi câu chưa rõ (45,5%)**, **không biết hỏi ai (40,9%)** và **chưa rõ mình kẹt ở đâu (31,8%)**.
- **Điểm mới rút ra từ khảo sát (data log không thấy được):** **63,6%** học viên chạy ra hỏi AI bên ngoài (ChatGPT/Claude/Gemini/Deepseek) và **40,9%** cảm thấy học một mình, chưa quen ai để trao đổi (`cô lập`) — củng cố trực tiếp nhu cầu gọi tên chỗ kẹt + gợi ý người thật + soạn sẵn tin nháp.

---

## 5. Kết luận

- **Giả thuyết ở [evidence/hypothesis.md](hypothesis.md): ĐÚNG.** Cả hai ngưỡng kiểm chứng đặt ra trước khi đào data và khảo sát đều vượt rõ rệt (`73,5%` lab bỏ dở/bỏ qua > `40%`; `24,5%` có ≥2 chỉ báo kẹt học > `20%`; `100%` khảo sát kẹt ≥1 lần/tuần; `45,5%` ngại hỏi câu chưa rõ, `40,9%` không biết hỏi ai, `31,8%` chưa rõ kẹt ở đâu).
- **Điều vẫn chưa biết:** Thời gian trung bình mỗi lần loay hoay (`phút/lần`) cần xuất thêm từ CSV khảo sát hoặc đo thêm; hiệu quả thực tế của tin nháp trong việc tăng tỷ lệ bấm gửi tới người thật sẽ kiểm chứng tiếp ở giai đoạn chạy thử (CP4).
