"""Reproduce CP3 behavioral evidence; publishes only aggregates and five examples."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/preclass/answers.csv"
with SOURCE.open(encoding="utf-8-sig", newline="") as f:
    lines = f.read().splitlines()
rows = list(csv.DictReader(lines))
eligible = [(i + 2, r) for i, r in enumerate(rows)
            if r["lan_thu"] == "1" and r["du_doan"] == "False"
            and r["was_correct"] in ("True", "False")]
wrong = [(i, r) for i, r in eligible if r["was_correct"] == "False"]
people = {r["hv"] for _, r in eligible}
affected = {r["hv"] for _, r in wrong}
examples, seen = [], set()
for line, row in wrong:
    if row["hv"] not in seen:
        examples.append((line, row))
        seen.add(row["hv"])
    if len(examples) == 5:
        break
assert len(examples) == 5
base = "../../data/preclass/answers.csv"
text = f'''# Tổng hợp bằng chứng pain — RubyInTheRock

## 1. Nguồn đã dùng

Nguồn đào data: bộ nhật ký pre-class BTC cấp, 05–25/11/2026.
Mô tả và quy tắc dữ liệu: [README](../../data/preclass/README.md),
[từ điển cột](../../data/preclass/column_dictionary.csv).
Đã có số x/N, cách đếm chạy lại được và 5 ví dụ nguyên văn theo nhánh đào data.
Chưa có phỏng vấn ≥3 người hoặc khảo sát ≥20 người được kiểm chứng.

## 2. Số chính và cách đếm

- Tổng số dòng answers.csv: {len(rows)}.
- Chỉ lấy lần đầu (`lan_thu=1`), không phải câu dự đoán (`du_doan=False`),
  và có kết quả đúng/sai rõ ràng. Ô trống không tính là sai.
- Câu trả lời sai: **{len(wrong)}/{len(eligible)} ({len(wrong)/len(eligible):.1%})** trong tập lọc.
- Học viên có ít nhất một câu sai trong tập lọc:
  **{len(affected)}/{len(people)} ({len(affected)/len(people):.1%})**.
  Mẫu số là người có câu trả lời đủ điều kiện, không phải toàn khoá.
- Lệnh tái lập từ gốc repo: `python evidence/build_summary.py`.

## 3. Năm ví dụ dữ liệu nguyên văn đã ẩn danh

Đây là dòng dữ liệu hành vi, không phải lời nói/phỏng vấn. Mã người học
đã được BTC thay mới, không có bảng đối chiếu; giữ nguyên dòng để kiểm chứng.
Chỉ trích năm dòng từ năm mã khác nhau, không sao chép toàn bộ dataset.

Header nguyên văn:

```csv
{lines[0]}
```

'''
for n, (line, row) in enumerate(examples, 1):
    text += f"{n}. [answers.csv dòng {line}]({base}#L{line}) — lần đầu, không dự đoán, sai.\n\n```csv\n{lines[line-1]}\n```\n\n"
text += '''## 4. Các nguồn có khớp nhau không

Chỉ có một nguồn hành vi; chưa đối chiếu với người dùng. Một câu sai không
chứng minh học viên không biết nhờ ai, ngại hỏi, bị cô lập hay mất động lực.
Không suy diễn nguyên nhân tâm lý hoặc số phút mất từ dữ liệu này.

## 5. Kết luận và phần chưa xong

Dữ liệu xác nhận có câu trả lời sai ở lần đầu sau khi loại câu dự đoán.
Đây là tín hiệu cần hỗ trợ học tập, chưa xác nhận toàn bộ pain trong canvas.
Cần phỏng vấn để kiểm chứng loại kẹt và kênh nhờ giúp đỡ.

Tại thời điểm tổng hợp, code AI vẫn là khung fake, benchmark còn ba dòng mẫu,
chưa có run-1.csv thật, điểm x/N hoặc video gọi AI thật đã kiểm tra công khai.
Không dùng kết quả nhập vai AI làm bằng chứng khảo sát.
'''
out = ROOT / "starter-repo/evidence/summary.md"
out.write_text(text, encoding="utf-8")
print(f"{len(wrong)}/{len(eligible)} wrong; {len(affected)}/{len(people)} learners; 5 examples -> {out}")
