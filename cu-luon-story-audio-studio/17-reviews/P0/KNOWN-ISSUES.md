# KNOWN ISSUES — VẤN ĐỀ TỒN TẠI & HẠNG MỤC CHƯA KIỂM CHỨNG (P0)

Ghi nhận trung thực mọi giới hạn, xung đột ngoại vi và hạng mục chưa kiểm chứng tại thời điểm bàn giao P0 (0 lỗi `P0 Critical`, 0 lỗi `P1 Major` trong phạm vi P0).

---

| Mã | Mức độ | Mô tả | Nguồn gốc | Kế hoạch xử lý |
| :--- | :---: | :--- | :--- | :--- |
| `KI-P0-01` | `P2 — Minor` | **Hợp đồng bàn giao Animation (`META.timeline` / `META.events`) chưa có integration test thực tế:** Hiện mới đánh giá ở mức phân tích tĩnh (xác nhận 7 mã `cast.js`, phát hiện lệch schema giữa `lines`/`cues`, `timeline`/`events` và `words.json`/`phrases.json`). Không tuyên bố tương thích hoàn toàn. | [../../00-governance/ARCHITECTURE.md](../../00-governance/ARCHITECTURE.md), [../../00-governance/SOURCE_AUDIT.md](../../00-governance/SOURCE_AUDIT.md) (`C7`) | Xây dựng JSON Schema chính thức ở P9 và chạy integration test thực tế trên tập Pilot ở P10. |
| `KI-P0-02` | `P2 — Minor` | **Xung đột nội bộ trong gói tham chiếu `vn-shorts-studio-pro-v1.0.0.zip` và độ lệch với bản cài cục bộ (16/12):** Các xung đột `C1`–`C6` tồn tại sẵn trong tài liệu gốc (chưa sửa do quy tắc read-only). Định hướng xử lý `Q1`–`Q5` đã được Executive Producer chốt tại P0.1. | [../../00-governance/SOURCE_AUDIT.md](../../00-governance/SOURCE_AUDIT.md), [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md) | Kiểm chứng từng quy tắc theo đúng Phase `P1`, `P6`, `P9`, `P10`. |
| `KI-P0-03` | `P3 — Improvement` | **Chưa có kiểm tra JSON Schema tự động bằng thư viện `jsonschema`:** `16-tools/validate_workspace.py` hiện dùng Python chuẩn + `PyYAML` để giữ nhẹ dependency ở P0; các validator chuyên môn `P1`–`P12` đang báo rõ `NOT_IMPLEMENTED`. | [../../16-tools/validate_workspace.py](../../16-tools/validate_workspace.py) | Triển khai validator chuyên môn và kiểm định JSON Schema đầy đủ khi mở từng Phase `P1`–`P12`. |

---

## Các vấn đề kỹ thuật đã được khắc phục trong P0.2 (`v1.2`)
- **Đã đóng (`FIX 01`):** Lỗi `build_review_package.py` ở `v1.1` cho phép build ZIP cho phase `NOT_STARTED` (`P1`) khi `P0` chưa `APPROVED` -> đã khóa cứng bằng Phase/Approval Guard (kiểm chứng bởi `T08`).
- **Đã đóng (`FIX 02`):** Lỗi `build_review_package.py` ở `v1.1` ghi manifest vào workspace trước khi hoàn tất kiểm tra phase/version -> đã chuyển sang luồng staging nguyên tử 9 bước (kiểm chứng bởi `T09`, `T10`, `T11`, `T12`).
- **Đã đóng (`FIX 03`):** Đính chính trạng thái `Retention graph: AVAILABLE_IN_SCREENSHOT` cho *Bựa Bank* trong khi giữ `Exact per-second retention data: UNKNOWN`.
