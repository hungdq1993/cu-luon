# 14-schemas — JSON Schema & Hợp đồng Dữ liệu

- **Mục đích:** Lưu trữ các JSON Schema chính thức để chuẩn hóa cấu trúc metadata tài sản, file manifest review và hợp đồng bàn giao sang Animation Studio.
- **Phạm vi trách nhiệm:** Đảm bảo dữ liệu giữa con người, nhiều AI agent và hệ thống downstream tuân thủ đúng kiểu dữ liệu và trường bắt buộc.
- **Input:** Quy chuẩn định danh tại [../00-governance/NAMING_VERSIONING.md](../00-governance/NAMING_VERSIONING.md) và yêu cầu bàn giao tại [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md).
- **Output:** [registry-entry-base.schema.json](registry-entry-base.schema.json), [file-manifest.schema.json](file-manifest.schema.json) (P0) và các schema hợp đồng handoff/script (P4–P9).
- **Phase sở hữu:** `P0` (schema nền tảng), mở rộng ở `P4`, `P9`.
- **Điều kiện được phép thay đổi:** Mọi file `.json` phải hợp lệ cú pháp và vượt qua kiểm tra của [../16-tools/validate_workspace.py](../16-tools/validate_workspace.py); thay đổi breaking phải tăng phiên bản schema.
- **Liên kết tới nguồn dữ liệu chính thức:** [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md), [../00-governance/NAMING_VERSIONING.md](../00-governance/NAMING_VERSIONING.md).
