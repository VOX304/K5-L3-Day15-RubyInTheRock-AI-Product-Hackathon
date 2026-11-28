# Chi phí khi dùng thật

> Hoàn thành cho **CP4 Thứ Bảy 28/11/2026** (Rubric R6). Toàn bộ số liệu đo thật từ `python run.py simulate --rate-from eval/run-2.csv` (`cost/simulate-1.csv`, `cost/simulate-1-summary.md`, `traces/simulate-1.jsonl`).

## 1. Đầu vào

- **Persona ([cost/personas.yaml](personas.yaml)):** 3 kiểu người dùng suy từ khảo sát lớp L3A (`n = 22`, `evidence/survey/results.csv`):
  - `it_ket` (`41%`, 6 phiên/tháng, 1 lượt/phiên) · `ket_vua` (`23%`, 16 phiên/tháng, 1 lượt/phiên) · `ket_nhieu` (`36%`, 24 phiên/tháng, 2 lượt/phiên).
- **Số người dùng thật (3 kịch bản):** thấp **436** (HV có hoạt động trong `data/preclass/`) · cơ sở **721** (tổng tài khoản lớp L3 trong `data/preclass/learners.csv`) · cao **1.000** (quy mô toàn khoá AI20K K5 theo `tracks/track-a-edtech.md`).
- **Giá 3 mức model** (từ `further-reading/model-prices.md`, trang giá OpenAI `https://developers.openai.com/api/docs/pricing`, ngày xem **25/11/2026**):
  - `gpt-4o-mini` (Tầng Nhỏ): vào `$0.15` / ra `$0.60` trên 1M token.
  - `gpt-6.1-terra` (Tầng Vừa): vào `$1.00` / ra `$5.00` trên 1M token.
  - `gpt-6.2-sol` (Tầng Lớn): vào `$2.00` / ra `$10.00` trên 1M token.
- **Tỉ lệ đạt dùng để tính:** **24/25 (96%)** — lượt 2 `run-2@20261128-144115` (`eval/run-2.csv`).
- **Đo token trên model:** `gpt-4o-mini` (50 phiên thật, `0/50` lỗi), tính giá cho `gpt-4o-mini`, `gpt-6.1-terra` và `gpt-6.2-sol`.

## 2. Kết quả mô phỏng

- Lượt mô phỏng: [cost/simulate-1.csv](simulate-1.csv) · **50 phiên** · `seed = 42` · `0/50` lỗi · tỷ giá quy đổi tham khảo `1 USD = 25.400 ₫` *(tự ước tính)*.

| Model (giá $/1M token) | Chi phí / phiên | Chi phí / task thành công (÷ 96%) | / tháng — thấp (436 HV) | / tháng — cơ sở (721 HV) | / tháng — cao (1.000 HV) | / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|
| **`gpt-4o-mini`** (0.15 / 0.60) | **$0.00029** (≈ 7 ₫) | **$0.00030** (≈ 8 ₫) | **$2.19** (≈ 55.655 ₫) | **$3.62** (≈ 92.035 ₫) | **$5.03** (≈ 127.649 ₫) | **$0.0050** (≈ 128 ₫) |
| `gpt-6.1-terra` (1.00 / 5.00) | $0.0020 (≈ 51 ₫) | $0.0021 (≈ 53 ₫) | $15.23 (≈ 386.763 ₫) | $25.18 (≈ 639.579 ₫) | $34.92 (≈ 887.072 ₫) | $0.0349 (≈ 887 ₫) |
| `gpt-6.2-sol` (2.00 / 10.00) | $0.0040 (≈ 102 ₫) | $0.0042 (≈ 106 ₫) | $30.45 (≈ 773.526 ₫) | $50.36 (≈ 1.279.157 ₫) | $69.85 (≈ 1.774.143 ₫) | $0.0698 (≈ 1.774 ₫) |

*(Chi phí / task thành công = chi phí trung bình mỗi phiên ÷ tỉ lệ đạt `96%`; các ca tín hiệu nguy cơ dừng ngay ở Bước 1 với `0` token model.)*

## 3. So với impact

- **Impact / người / tháng (`spec.md` §2):** Tiết kiệm ước tính `8 lần × 15 phút = 120 phút` (**2 giờ/học viên/tháng**, tương đương **~872 giờ/tháng** trên 436 HV hoạt động).
- **Chi phí / người / tháng (cơ sở, model `gpt-4o-mini`):** **$0.0050 (≈ 128 ₫/học viên/tháng)** — tổng cộng chỉ **$3.62/tháng (≈ 92.000 ₫/tháng)** cho toàn bộ 721 học viên lớp L3.
- **Kết luận một dòng — đáng làm không:** **RẤT ĐÁNG LÀM (GO)** — chi phí vận hành dưới 100.000 ₫/tháng cho cả khoá L3 với `gpt-4o-mini` đã đạt chuẩn `96%`, quá rẻ so với 2 giờ loay hoay tiết kiệm được cho mỗi học viên mỗi tháng (kể cả nâng lên `gpt-6.1-terra` cũng chỉ ~$25/tháng).
