# Prompt Log

## 2026-05-12

- **Yêu cầu khởi tạo:** Tạo cấu trúc repository cho Lab 24, chỉ thực hiện phần khung thư mục và file cần thiết, không triển khai thêm nội dung ngoài phạm vi.
- **Yêu cầu Phase A:** Triển khai đầy đủ Phase A theo rubric của lab, tập trung vào bộ test synthetic, đánh giá RAGAS và phân tích failure clusters.
- **Yêu cầu Phase B:** Triển khai đầy đủ Phase B, bao gồm pairwise judge, absolute scoring, human calibration và báo cáo Cohen's kappa.
- **Yêu cầu chuyển đổi:** Chuyển phần tính kappa từ notebook sang file `Python` có thể chạy trực tiếp và in ra kết quả rõ ràng trên terminal.
- **Yêu cầu xác minh:** Cung cấp command chuẩn để chạy test cho Phase B.
- **Yêu cầu kiểm tra dữ liệu:** Xác nhận xem `phase-b/human_labels.csv` có 10 dòng là phù hợp với yêu cầu của lab hay không.
- **Yêu cầu Phase D:** Triển khai đầy đủ Phase D, bao gồm blueprint, SLO, playbook và phân tích chi phí.
- **Yêu cầu rà soát submission:** Kiểm tra toàn bộ repo và chỉ ra những phần còn thiếu trước khi nộp bài.
- **Yêu cầu phụ thuộc:** Đối chiếu lại các package bắt buộc trong đề bài và xác nhận có bỏ sót package nào hay không.
- **Yêu cầu giải thích:** Làm rõ lý do chưa sử dụng một số package được đề xuất trong rubric nếu có.
- **Yêu cầu hoàn thiện:** Đồng bộ toàn bộ lab theo đúng yêu cầu, không cần notebook, ưu tiên chất lượng đầu ra và độ đầy đủ của từng phase.

## Implementation notes

- Phase A built as 50-question synthetic evaluation set.
- Phase B uses pairwise judge, absolute scoring, human audit, and Cohen's kappa script.
- Phase C uses input/output guard plus end-to-end benchmark.
- Phase D documents SLOs, playbook, and cost.
