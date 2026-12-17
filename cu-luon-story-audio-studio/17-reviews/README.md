# 17-reviews — Hồ sơ Nghiệm thu & Review Theo Phase

- **Mục đích:** Lưu trữ trọn gói tài liệu kiểm duyệt độc lập cho từng Phase (`P0/`, `P1/`, ...) để Creative Director và Executive Producer có thể đọc, đối chiếu và nghiệm thu mà không cần xem lịch sử chat.
- **Phạm vi trách nhiệm:** Cung cấp chỉ mục đọc (`REVIEW-INDEX.md`), tóm tắt điều hành, báo cáo Quality Gates, ma trận truy vết yêu cầu, kết quả chạy tool thật, câu hỏi mở, vấn đề tồn tại và manifest SHA-256.
- **Input:** Toàn bộ deliverables của Phase hiện tại và kết quả thực thi thực tế từ `16-tools/validate_workspace.py`.
- **Output:** Bộ hồ sơ `17-reviews/P0/` (`APPROVED`, bất biến — các gói `CLSA-P0-REVIEW-v1.0.zip`, `v1.1.zip`, `v1.2.zip`) và bộ hồ sơ `17-reviews/P1/` (`WAITING_APPROVAL` — gói `CLSA-P1-REVIEW-v1.0.zip`).
- **Phase sở hữu:** `P0`–`P12` (mỗi Phase có 1 thư mục con riêng).
- **Điều kiện được phép thay đổi:** Không sửa đè hồ sơ của Phase đã `APPROVED`; khi `REWORK` phải cập nhật phiên bản gói review và chạy lại manifest/validation.
- **Liên kết tới nguồn dữ liệu chính thức:** [P1/PRODUCER-READ-FIRST.md](P1/PRODUCER-READ-FIRST.md), [P1/REVIEW-INDEX.md](P1/REVIEW-INDEX.md), [P0/REVIEW-INDEX.md](P0/REVIEW-INDEX.md), [../PROJECT_STATUS.yaml](../PROJECT_STATUS.yaml), [../00-governance/APPROVAL_POLICY.md](../00-governance/APPROVAL_POLICY.md).
