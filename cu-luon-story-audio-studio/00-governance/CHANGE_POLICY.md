# CHANGE POLICY — CHÍNH SÁCH KIỂM SOÁT THAY ĐỔI

- **Document Version:** `1.0`
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION`

---

## 1. Nguyên tắc bất biến phiên bản đã duyệt

1. **Không ghi đè mất phiên bản đã duyệt (`APPROVED` / `LOCKED`):** Mọi bản đã phê duyệt phải được giữ lại khả năng truy vết và khôi phục (thông qua Git history hoặc lưu bản cũ vào `99-archive/`).
2. **Bảo vệ tập phim đã hoàn thành:** Không tự động thay đổi kịch bản, voice, bản mix hoặc manifest của các tập trong `09-episodes/completed/` khi cập nhật giọng nói (`05-voice-studio/`) hoặc Character Bible (`02-universe/`). Mọi bản cập nhật mới chỉ áp dụng cho các tập mới hoặc tập được mở lại có chủ đích bằng Change Request.

---

## 2. Quy trình 6 bước thay đổi tài sản đã `LOCKED`

Bất kỳ đề xuất thay đổi nào tác động đến tài liệu quản trị, Creative DNA, Character Bible, Voice Profile, chuẩn âm thanh hoặc hợp đồng bàn giao đã ở trạng thái `LOCKED` **bắt buộc** đi qua đúng 6 bước:

1. **Ghi nhận Change Request (CR):** Tạo phiếu yêu cầu thay đổi dựa trên biểu mẫu [../15-templates/CHANGE_REQUEST_TEMPLATE.md](../15-templates/CHANGE_REQUEST_TEMPLATE.md), nêu rõ lý do, phạm vi và tài sản mục tiêu.
2. **Phân tích phạm vi ảnh hưởng (Impact Analysis):** Đánh giá tác động lên kịch bản đang viết, giọng nói, nhạc/SFX, hợp đồng bàn giao animation và công cụ kiểm tra.
3. **Liệt kê tài sản phụ thuộc (Dependency Enumeration):** Rà soát `dependencies` trong `13-registry/*.yaml` và [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) để liệt kê đầy đủ các thực thể bị ảnh hưởng.
4. **Tạo phiên bản mới (Version Increment):** Sinh phiên bản kế tiếp theo [NAMING_VERSIONING.md](NAMING_VERSIONING.md); đánh dấu phiên bản cũ là `DEPRECATED` chỉ sau khi bản mới được duyệt.
5. **Thực hiện Regression QA phù hợp:** Chạy lại kiểm tra kỹ thuật (`16-tools/validate_workspace.py`) và các bài kiểm định hồi quy tương ứng trong `10-quality-assurance/regression/`.
6. **Chờ Executive Producer phê duyệt:** Cập nhật trạng thái sang `WAITING_APPROVAL`, ghi nhận quyết định phê duyệt vào [DECISION_LOG.md](DECISION_LOG.md) và `approval_evidence` trước khi chuyển sang `APPROVED`/`LOCKED`.

---

## 3. Thay đổi nhanh đối với tài liệu chưa khóa (`IN_PROGRESS` / `REWORK`)

- Với tài liệu chưa `LOCKED`, Production AI được phép chỉnh sửa trực tiếp trong phạm vi Phase hiện tại, nhưng vẫn phải cập nhật [../CHANGELOG.md](../CHANGELOG.md) nếu có thay đổi đáng kể và chạy lại `16-tools/validate_workspace.py` trước khi gửi duyệt.
- Mọi thay đổi về **phạm vi dự án (IN/OUT OF SCOPE)** hoặc **ngân sách** luôn cần quyết định trực tiếp từ Executive Producer, kể cả khi chưa `LOCKED`.
