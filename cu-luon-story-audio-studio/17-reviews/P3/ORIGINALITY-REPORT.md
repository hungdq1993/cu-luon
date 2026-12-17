# ORIGINALITY REPORT — BÁO CÁO INTERNAL & EXTERNAL ORIGINALITY (CẬP NHẬT P3.1)

- **Nguồn chi tiết:** [ORIGINALITY-EVIDENCE-RECHECK.md](ORIGINALITY-EVIDENCE-RECHECK.md), [../../03-story-engine/originality/ORIGINALITY_ENGINE.md](../../03-story-engine/originality/ORIGINALITY_ENGINE.md) và [STORY-ENGINE-REGRESSION-REPORT.md](STORY-ENGINE-REGRESSION-REPORT.md).
- **Khắc phục P3.1:**
  1. **External Originality:** Áp dụng thang `R0`–`R5`; loại bỏ hoàn toàn việc dùng video `R0` làm bằng chứng và cấm kết luận `LOW_RISK` khi chỉ có `R0`/`R1` hoặc `METADATA_ONLY`. Cả 10/10 ý tưởng Top 10 V2 hiện ghi trung thực `INSUFFICIENT_RELEVANT_EVIDENCE` + `NEEDS_HUMAN_REVIEW` (riêng `CL-IDEA-0045` gắn thêm cảnh báo biên tập về mô-típ khai giảm giá đồ câu).
  2. **Internal Originality:** Nâng cấp `16-tools/story_engine_checks.py` chuẩn hóa `CM-ID`, xử lý tường minh `LEVEL_2_SAME_SITUATION` & `LEVEL_3_SAME_MECHANISM`, không coi `twist: null` trùng `twist: null`, và trả về `EDITORIAL_REVIEW_REQUIRED` khi Jaccard không đủ năng lực ngữ nghĩa (ghi rõ giới hạn, không tuyên bố semantic detection).
