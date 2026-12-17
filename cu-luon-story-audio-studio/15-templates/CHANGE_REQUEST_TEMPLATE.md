# CHANGE REQUEST — PHIẾU YÊU CẦU THAY ĐỔI TÀI SẢN ĐÃ KHÓA (`LOCKED`)

- **Change Request ID:** `CL-CR-XXXX`
- **Ngày tạo:** `YYYY-MM-DD`
- **Người đề xuất:** `[Executive Producer | Creative Director | Production AI]`
- **Trạng thái:** `[IN_PROGRESS | WAITING_APPROVAL | APPROVED | REWORK | BLOCKED]`

---

## 1. Tài sản mục tiêu
- **Asset ID / Tài liệu:** `<ví dụ: CL-CHR-002 hoặc 01-creative-dna/...>`
- **Phiên bản hiện tại (`LOCKED`):** `<ví dụ: 1.0.0>`
- **Phiên bản đề xuất mới:** `<ví dụ: 1.1.0 hoặc 2.0.0>`

## 2. Lý do & Mô tả thay đổi
- Nêu rõ vấn đề hoặc yêu cầu mới cần thay đổi.
- Mô tả chính xác phần thay đổi so với bản `LOCKED`.

## 3. Phân tích phạm vi ảnh hưởng (Impact Analysis)
- Ảnh hưởng đến kịch bản đang phát triển (`09-episodes/development/`, `production/`):
- Ảnh hưởng đến tập đã hoàn thành (`09-episodes/completed/`): *(Mặc định KHÔNG sửa ngược tập đã hoàn thành trừ khi có chỉ đạo riêng)*
- Ảnh hưởng đến Voice / Music / SFX / Handoff Contract:

## 4. Danh sách tài sản phụ thuộc (Dependencies)
- Liệt kê tất cả ID và file dẫn chiếu từ `13-registry/*.yaml` và `00-governance/SOURCE_OF_TRUTH.md`.

## 5. Kế hoạch Regression QA
- Các bài kiểm tra tự động (`python3 16-tools/validate_workspace.py`) và kiểm tra hồi quy (`10-quality-assurance/regression/`) cần chạy trước khi duyệt.

## 6. Phê duyệt của Executive Producer
- **Quyết định:** `[CHỜ DUYỆT | APPROVED | REJECTED]`
- **Bằng chứng phê duyệt (`approval_evidence`):** `<ghi rõ ngày và xác nhận>`
