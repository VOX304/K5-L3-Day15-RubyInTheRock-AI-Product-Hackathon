# Tổng hợp bằng chứng pain — RubyInTheRock

## 1. Nguồn đã dùng

Nguồn đào data: bộ nhật ký pre-class BTC cấp, 05–25/11/2026.
Mô tả và quy tắc dữ liệu: [README](../../data/preclass/README.md),
[từ điển cột](../../data/preclass/column_dictionary.csv).
Đã có số x/N, cách đếm chạy lại được và 5 ví dụ nguyên văn theo nhánh đào data.
Chưa có phỏng vấn ≥3 người hoặc khảo sát ≥20 người được kiểm chứng.

## 2. Số chính và cách đếm

- Tổng số dòng answers.csv: 3776.
- Chỉ lấy lần đầu (`lan_thu=1`), không phải câu dự đoán (`du_doan=False`),
  và có kết quả đúng/sai rõ ràng. Ô trống không tính là sai.
- Câu trả lời sai: **424/2259 (18.8%)** trong tập lọc.
- Học viên có ít nhất một câu sai trong tập lọc:
  **73/115 (63.5%)**.
  Mẫu số là người có câu trả lời đủ điều kiện, không phải toàn khoá.
- Lệnh tái lập từ gốc repo: `python evidence/build_summary.py`.

## 3. Năm ví dụ dữ liệu nguyên văn đã ẩn danh

Đây là dòng dữ liệu hành vi, không phải lời nói/phỏng vấn. Mã người học
đã được BTC thay mới, không có bảng đối chiếu; giữ nguyên dòng để kiểm chứng.
Chỉ trích năm dòng từ năm mã khác nhau, không sao chép toàn bộ dataset.

Header nguyên văn:

```csv
id,hv,nguon,lesson_id,module_code,kc_code,ref,lan_thu,was_correct,du_doan,co_feedback,la_reply_that,trang_thai_cham,intervention_id,learning_mode,rubric_bam_bai,rubric_y_moi,rubric_dung_ngu_canh,do_dai_noi_dung,created_at
```

1. [answers.csv dòng 3](../../data/preclass/answers.csv#L3) — lần đầu, không dự đoán, sai.

```csv
A00611,L0213,pre_post_post,program-day01:ai-llm-foundation,program-day01:ai-llm-foundation:module-1,chatbot_is_app_around_model,d01-on-chatbot-la-ung-dung,1,False,False,True,False,khong_can,,,,,,0,2026-11-05T13:11:24.689563+00:00
```

2. [answers.csv dòng 50](../../data/preclass/answers.csv#L50) — lần đầu, không dự đoán, sai.

```csv
A00288,L0510,pre_post_post,program-day01:ai-llm-foundation,program-day01:ai-llm-foundation:module-1,model_tier_selection,d01-on-chon-tang-model,1,False,False,True,False,khong_can,,,,,,0,2026-11-06T00:32:58.842730+00:00
```

3. [answers.csv dòng 57](../../data/preclass/answers.csv#L57) — lần đầu, không dự đoán, sai.

```csv
A02467,L0057,pre_post_post,program-day01:ai-llm-foundation,program-day01:ai-llm-foundation:module-1,chatbot_is_app_around_model,d01-on-chatbot-la-ung-dung,1,False,False,True,False,khong_can,,,,,,0,2026-11-06T03:51:36.066935+00:00
```

4. [answers.csv dòng 64](../../data/preclass/answers.csv#L64) — lần đầu, không dự đoán, sai.

```csv
A01706,L0453,thuc_hanh,program-day02:ai-problem-definition,program-day02:ai-problem-definition:module-6,make_go_not_yet_no_go_decision,lab:d02-lab-cham-gate:cham,1,False,False,True,False,khong_can,,,,,,0,2026-11-08T01:55:35.723099+00:00
```

5. [answers.csv dòng 66](../../data/preclass/answers.csv#L66) — lần đầu, không dự đoán, sai.

```csv
A01030,L0010,pre_post_post,program-day01:ai-llm-foundation,program-day01:ai-llm-foundation:module-1,chatbot_is_app_around_model,d01-on-chatbot-la-ung-dung,1,False,False,True,False,khong_can,,,,,,0,2026-11-08T14:57:25.563349+00:00
```

## 4. Các nguồn có khớp nhau không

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
