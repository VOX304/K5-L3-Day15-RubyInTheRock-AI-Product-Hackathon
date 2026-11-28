# Tóm tắt mô phỏng simulate-1@20261128-144235

Do `python run.py simulate` sinh ra — không sửa tay. Chép bảng sang `cost/cost-estimate.md`.

| Persona | Số phiên mô phỏng | Lượt hỏi / phiên | Token vào / phiên | Token ra / phiên | Gọi model / phiên | Gọi công cụ / phiên |
|---|---:|---:|---:|---:|---:|---:|
| it_ket | 23 | 1 | 1203 | 56 | 0.8 | 1.3 |
| ket_vua | 10 | 1 | 1321 | 76 | 0.9 | 1.8 |
| ket_nhieu | 17 | 2 | 2315 | 116 | 1.6 | 2.8 |

Tỉ lệ đạt dùng để tính: 24/25 (96%) — lượt run-2@20261128-144115

- Tỉ lệ đạt lấy từ lượt nhóm chọn: eval/run-2.csv (--rate-from).

| Model (giá) | Chi phí / phiên | Chi phí / task thành công | Chi phí / câu hỏi đạt | Chi phí / tháng — thấp (436 người) | Chi phí / tháng — cơ sở (721 người) | Chi phí / tháng — cao (1.000 người) | Chi phí / người / tháng (cơ sở) |
|---|---:|---:|---:|---:|---:|---:|---:|
| gpt-4o-mini (vào 0.15 · ra 0.6 $/1M) | $0.00029 (≈ 7 ₫) | $0.00030 (≈ 8 ₫) | $0.00022 (≈ 6 ₫) | $2.19 (≈ 55.655 ₫) | $3.62 (≈ 92.035 ₫) | $5.03 (≈ 127.649 ₫) | $0.0050 (≈ 128 ₫) |
| gpt-6.1-terra (vào 1.0 · ra 5.0 $/1M) | $0.0020 (≈ 51 ₫) | $0.0021 (≈ 53 ₫) | $0.0016 (≈ 40 ₫) | $15.23 (≈ 386.763 ₫) | $25.18 (≈ 639.579 ₫) | $34.92 (≈ 887.072 ₫) | $0.0349 (≈ 887 ₫) |
| gpt-6.2-sol (vào 2.0 · ra 10.0 $/1M) | $0.0040 (≈ 102 ₫) | $0.0042 (≈ 106 ₫) | $0.0031 (≈ 79 ₫) | $30.45 (≈ 773.526 ₫) | $50.36 (≈ 1.279.157 ₫) | $69.85 (≈ 1.774.143 ₫) | $0.0698 (≈ 1.774 ₫) |

- Chi phí / task thành công = chi phí / phiên ÷ tỉ lệ đạt. Chi phí / câu hỏi đạt = chi phí / phiên ÷ số lượt hỏi trung bình mỗi phiên (1.3) ÷ tỉ lệ đạt — tỉ lệ đạt đo theo từng câu thử.
- Token đo trên model: gpt-4o-mini. Giá tính theo từng model trong bảng — model khác bộ tách token thì số token thật có thể lệch; ghi rõ "đo trên model X, tính giá model Y" trong cost/cost-estimate.md.
- Phiên lỗi (không tính vào trung bình): 0/50.
- Tỷ giá: 1 USD = 25.400 ₫ (Tỷ giá tham khảo quy đổi hiển thị USD/VND ~25.400đ (tự ước tính)).
