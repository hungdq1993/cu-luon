# APPROVAL POLICY — CHÍNH SÁCH QUẢN TRỊ & PHÊ DUYỆT

- **Document Version:** `1.0`
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION`

---

## 1. Phân tách 3 hệ thống Cổng (Gate Namespaces)

Để tránh nhầm lẫn giữa tiến độ xây dựng hệ thống, tiến độ sản xuất tập phim và kiểm định kịch bản, CLSA tách biệt tuyệt đối 3 hệ thống mã sau (**cấm dùng chung mã Gate**):

| Hệ thống | Mã chuẩn | Phạm vi áp dụng | Ghi chú |
| :--- | :--- | :--- | :--- |
| **A. Project Phase** | `P0`, `P1`, ..., `P12` | Vòng đời xây dựng và nâng cấp toàn bộ Studio | Quản lý tại `PROJECT_STATUS.yaml` |
| **B. Episode Production Gate** | `EP-G0`, `EP-G1`, ... | Vòng đời sản xuất từng tập phim (`CL-EP-*`) từ ý tưởng đến gói bàn giao audio/handoff | Chi tiết hóa tại P10–P11 |
| **C. Script Verification Gate** | `SC-G0` .. `SC-G5` | 6 cổng kiểm định chất lượng kịch bản (`Idea`, `Hook`, `Structure`, `Dialogue`, `Comedy/Twist`, `Full Script`) | Chi tiết hóa tại P5 |

> **Ghi chú đối chiếu nguồn cũ:** Hệ thống `Gate 1..5` trong plugin `vn-shorts-studio-pro` thuộc phạm vi hệ thống animation downstream và bị đánh dấu `DEPRECATED` cho mục đích quản trị nội bộ CLSA (xem [SOURCE_AUDIT.md](SOURCE_AUDIT.md)).

---

## 2. Bộ 10 Trạng thái Quản lý Chính thức

Chỉ 10 trạng thái sau đây là hợp lệ trong `PROJECT_STATUS.yaml` và toàn bộ sổ đăng ký `13-registry/*.yaml`:

| Trạng thái | Ý nghĩa | Áp dụng cho Phase | Áp dụng cho Episode | Áp dụng cho Asset |
| :--- | :--- | :---: | :---: | :---: |
| `NOT_STARTED` | Chưa bắt đầu triển khai | Có | Có | Có |
| `IN_PROGRESS` | Đang thực hiện | Có | Có | Có |
| `INTERNAL_REVIEW` | Đang tự QA/QC nội bộ | Có | Có | Có |
| `WAITING_APPROVAL` | Đã xong QA nội bộ, chờ Executive Producer duyệt | Có | Có | Có |
| `REWORK` | Bị trả lại yêu cầu sửa sau review | Có | Có | Có |
| `BLOCKED` | Bị chặn bởi thiếu dữ liệu, phụ thuộc hoặc quyết định | Có | Có | Có |
| `APPROVED` | Đã được Executive Producer phê duyệt chính thức | Có | Có | Có |
| `LOCKED` | Đã chốt cứng làm chuẩn sản xuất; mọi sửa đổi phải qua Change Request | Có | Có | Có |
| `DEPRECATED` | Đã bị thay thế bởi phiên bản hoặc quyết định mới | Không | Không | Có |
| `ARCHIVED` | Đã lưu trữ, ngừng sử dụng chủ động | Không | Có | Có |

---

## 3. Ma trận chuyển trạng thái hợp lệ & Phân quyền

| Chuyển trạng thái | Quyền thực hiện | Điều kiện bắt buộc |
| :--- | :--- | :--- |
| `NOT_STARTED` → `IN_PROGRESS` | Production AI | Phase/tiền đề trước đã `APPROVED` (hoặc P0 theo lệnh khởi tạo) |
| `IN_PROGRESS` → `INTERNAL_REVIEW` | Production AI | Hoàn tất deliverable trong phạm vi |
| `INTERNAL_REVIEW` → `WAITING_APPROVAL` | Production AI | Đã chạy đủ QA nội bộ, không còn lỗi `P0 Critical` hoặc `P1 Major` |
| `IN_PROGRESS` / `INTERNAL_REVIEW` → `BLOCKED` | Production AI | Có blocker thực tế được ghi nhận rõ trong `KNOWN-ISSUES.md` / `PROJECT_STATUS.yaml` |
| `BLOCKED` → `IN_PROGRESS` | Production AI | Blocker đã được tháo gỡ và có bằng chứng |
| `WAITING_APPROVAL` → `REWORK` | Executive Producer / Creative Director | Có danh sách lỗi/yêu cầu sửa cụ thể |
| `REWORK` → `INTERNAL_REVIEW` | Production AI | Đã sửa và chạy lại kiểm tra kỹ thuật |
| `WAITING_APPROVAL` → `APPROVED` | **Chỉ Executive Producer** | Có quyết định phê duyệt rõ ràng được ghi vào `approval_evidence` |
| `APPROVED` → `LOCKED` | **Chỉ Executive Producer** | Có quyết định khóa tài sản/chuẩn chính thức |
| `LOCKED` → `DEPRECATED` (tạo bản mới) | **Chỉ Executive Producer** | Thực hiện đầy đủ quy trình trong [CHANGE_POLICY.md](CHANGE_POLICY.md) |
| `APPROVED` / `DEPRECATED` → `ARCHIVED` | Executive Producer | Chuyển lưu trữ vào `99-archive/` hoặc `09-episodes/archived/` |

---

## 4. Quy tắc cứng chống vượt quyền

1. **`INTERNAL_QA_PASS` KHÔNG PHẢI LÀ `APPROVED`:** Kết quả tự kiểm định nội bộ chỉ cho phép chuyển sang `WAITING_APPROVAL`, tuyệt đối không được dùng làm trạng thái quản trị thay cho `APPROVED`.
2. **Không tự phê duyệt & Không tự khóa:** Production AI bị cấm ghi `APPROVED` hoặc `LOCKED` khi `approval_evidence` rỗng hoặc chưa có xác nhận rõ ràng của Executive Producer.
3. **Hard Stop giữa các Phase:** Không tự triển khai Phase `P(n+1)` khi Phase `P(n)` chưa đạt trạng thái `APPROVED` trong [../PROJECT_STATUS.yaml](../PROJECT_STATUS.yaml).
4. **Phân loại mức độ lỗi QA:**
   - `P0 — Critical` *(chặn bàn giao ngay lập tức)*
   - `P1 — Major` *(chặn bàn giao cho đến khi khắc phục)*
   - `P2 — Minor` *(được phép ghi nhận rõ trong `KNOWN-ISSUES.md` nếu không ảnh hưởng cốt lõi)*
   - `P3 — Improvement` *(đề xuất cải tiến cho phiên bản hoặc Phase sau)*
   - Không được công bố QA nội bộ đạt (`PASS`) nếu còn bất kỳ lỗi `P0` hoặc `P1` nào chưa được giải quyết.
