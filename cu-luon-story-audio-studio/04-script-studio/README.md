# 04-script-studio — Hệ thống Viết & Kiểm định Kịch bản

- **Mục đích:** Chuẩn hóa quy tắc viết (`rules/`), cấu trúc truyện (`structures/`), kỹ thuật thoại & ping-pong (`dialogue/`), thư viện nguyên tắc Hook (`hooks/`), Twist/Callback (`twists/`) và kiểm định 6 cổng `SC-G0`..`SC-G5` (`verification/`).
- **Phạm vi trách nhiệm:** Thiết lập bộ máy viết và phản biện kịch bản hài bựa tiếng Việt chống AI slop trước khi bước vào sản xuất âm thanh.
- **Input:** `01-creative-dna/`, `02-universe/`, `03-story-engine/`, kiến trúc Script QA & Originality 3 lớp trong [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md), dữ liệu lịch sử tham khảo tại [../12-analytics/historical-baseline/BASELINE-COMPARISON.md](../12-analytics/historical-baseline/BASELINE-COMPARISON.md).
- **Output:** Quy chuẩn Script Engine (P4) và bộ tiêu chí/cổng kiểm định `SC-G0`..`SC-G5` (P5).
- **Phase sở hữu:** `P4` (Script Engine) và `P5` (Script QA).
- **Điều kiện được phép thay đổi:** Chỉ triển khai sau khi `P3 = APPROVED` (cho P4) và `P4 = APPROVED` (cho P5); tuân thủ nghiêm quy tắc không tự chấm điểm cao thiếu bằng chứng.
- **Liên kết tới nguồn dữ liệu chính thức:** [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md), [../00-governance/APPROVAL_POLICY.md](../00-governance/APPROVAL_POLICY.md), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).
