# 13-registry — Sổ Đăng ký Tài sản Chính thức (YAML Registries)

- **Mục đích:** Lưu trữ danh mục định danh ổn định (`CL-*`) cho 6 loại tài sản cốt lõi: nhân vật (`characters.yaml`), series & arc (`series.yaml`), tập phim (`episodes.yaml`), giọng nói (`voices.yaml`), âm nhạc (`music.yaml`) và hiệu ứng âm thanh (`sfx.yaml`).
- **Phạm vi trách nhiệm:** Đảm bảo tính duy nhất toàn cục của mã ID, áp dụng mô hình 4 lớp định danh nhân vật (tên kịch bản `display_name`, ID bất biến `CL-CHR-*`, mã `animation_role`, `legacy_downstream_role_aliases`) và theo dõi trạng thái quản trị, quyền sử dụng, phụ thuộc và bằng chứng phê duyệt.
- **Input:** Baseline nhân vật/series từ Executive Producer (P0), kết quả kiểm toán `cast.js` từ [../00-governance/SOURCE_AUDIT.md](../00-governance/SOURCE_AUDIT.md) và các tài sản được tạo ở P2–P11.
- **Output:** 6 file YAML hợp lệ được kiểm tra tự động bởi [../16-tools/validate_workspace.py](../16-tools/validate_workspace.py).
- **Phase sở hữu:** `P0` (khởi tạo khung & baseline nhân vật/series), mở rộng ở `P2`, `P6`, `P7`, `P8`, `P10`.
- **Điều kiện được phép thay đổi:** Mọi mục thêm mới phải tuân thủ [../00-governance/NAMING_VERSIONING.md](../00-governance/NAMING_VERSIONING.md); cấm tạo ID giọng nói giả hoặc đường dẫn file không tồn tại; sửa mục `LOCKED` phải qua [../00-governance/CHANGE_POLICY.md](../00-governance/CHANGE_POLICY.md).
- **Liên kết tới nguồn dữ liệu chính thức:** [../00-governance/NAMING_VERSIONING.md](../00-governance/NAMING_VERSIONING.md), [../14-schemas/registry-entry-base.schema.json](../14-schemas/registry-entry-base.schema.json), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).
