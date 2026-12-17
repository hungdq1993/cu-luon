# NAMING & VERSIONING — QUY CHUẨN ĐỊNH DANH & PHIÊN BẢN

- **Document Version:** `1.0`
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION` + `PROPOSED`

---

## 1. Hệ thống định danh ổn định (Stable Asset IDs)

Mọi thực thể và tài sản trong CLSA sử dụng mã định danh ổn định, **độc lập hoàn toàn với tên hiển thị (`display_name`)**. Khi đổi tên hiển thị, thêm biệt danh hoặc thay đổi trang phục ở hệ thống animation, **ID không bao giờ thay đổi**.

| Loại tài sản | Tiền tố & Định dạng | Ví dụ | Sổ đăng ký SSOT |
| :--- | :--- | :--- | :--- |
| Nhân vật | `CL-CHR-NNN` | `CL-CHR-001` | [../13-registry/characters.yaml](../13-registry/characters.yaml) |
| Series | `CL-SER-NNN` | `CL-SER-001` | [../13-registry/series.yaml](../13-registry/series.yaml) |
| Tuyến nội dung (Arc) | `CL-ARC-NNN` | `CL-ARC-001` | [../13-registry/series.yaml](../13-registry/series.yaml) |
| Ý tưởng | `CL-IDEA-NNNN` | `CL-IDEA-0001` | `03-story-engine/ideas/` (từ P3) |
| Tập phim | `CL-EP-NNNN` | `CL-EP-0001` | [../13-registry/episodes.yaml](../13-registry/episodes.yaml) |
| Voice Profile / Voice Asset | `CL-VO-NNNN` | `CL-VO-0001` | [../13-registry/voices.yaml](../13-registry/voices.yaml) |
| Nhạc nền / Motif (BGM) | `CL-BGM-NNNN` | `CL-BGM-0001` | [../13-registry/music.yaml](../13-registry/music.yaml) |
| Hiệu ứng âm thanh (SFX) | `CL-SFX-NNNN` | `CL-SFX-0001` | [../13-registry/sfx.yaml](../13-registry/sfx.yaml) |
| Kịch bản | `CL-SCRIPT-NNNN` | `CL-SCRIPT-0001` | `09-episodes/` (từ P10) |
| Bản phối / Master Audio | `CL-MIX-NNNN` | `CL-MIX-0001` | `09-episodes/` (từ P10) |
| Gói Review / Nghiệm thu | `CL-REV-NNNN` | `CL-REV-0001` | `17-reviews/` |

Biểu thức chính quy kiểm tra chuẩn (được thực thi bởi `16-tools/validate_workspace.py`):
`^CL-(CHR|SER|ARC|IDEA|EP|VO|BGM|SFX|SCRIPT|MIX|REV)-\d{3,4}$`

### Mô hình 4 lớp định danh nhân vật (Character Identity Separation)
Để tách bạch tuyệt đối giữa sáng tạo kịch bản, quản trị nội bộ và tương thích hệ thống animation downstream (không sửa source animation gốc), mỗi nhân vật tách rõ 4 trường:
1. **Tên nhân vật dùng trong kịch bản (`display_name` + `aliases`):** Ví dụ `CL-CHR-002` dùng `display_name: "Bố Lé"`, `aliases: ["Bố Lùn"]`.
2. **ID quản trị nội bộ (`id`):** Bất biến vĩnh viễn (`CL-CHR-002`), không bao giờ thay đổi khi đổi tên hiển thị.
3. **Mã animation (`animation_role`):** Khóa ánh xạ trực tiếp tới `cast.js` ở Animation Studio downstream (`bo_lun`).
4. **Alias tương thích dữ liệu cũ (`legacy_downstream_role_aliases`):** Danh sách mã cũ từng dùng trong config/tập lịch sử (`bo_le`, `me_ngheo`) để adapter xử lý sạch ở P9–P10.

---

## 2. Chuẩn Metadata bắt buộc cho tài sản (13 trường)

Mỗi tài sản được quản lý trong registry tương lai hỗ trợ đầy đủ 13 trường chuẩn (xem JSON Schema tại [../14-schemas/registry-entry-base.schema.json](../14-schemas/registry-entry-base.schema.json)):

1. `id` — Mã định danh ổn định duy nhất
2. `display_name` — Tên hiển thị hiện tại (có thể thay đổi mà không đổi `id`)
3. `version` — Phiên bản tài sản (`MAJOR.MINOR.PATCH`)
4. `status` — Một trong 10 trạng thái hợp lệ tại [APPROVAL_POLICY.md](APPROVAL_POLICY.md)
5. `source` — Nguồn gốc / phân loại (`PRODUCER_DECISION`, `CONFIRMED_SOURCE`, ...)
6. `created_date` — Ngày khởi tạo (`YYYY-MM-DD`)
7. `updated_date` — Ngày cập nhật gần nhất (`YYYY-MM-DD`)
8. `dependencies` — Danh sách ID hoặc đường dẫn tài liệu phụ thuộc
9. `approval_evidence` — Bằng chứng phê duyệt của Executive Producer (`null` nếu chưa duyệt)
10. `usage_rights` — Quyền sử dụng / bản quyền thương mại
11. `file_location` — Đường dẫn tương đối trong workspace (`null` nếu chưa phát sinh file)
12. `checksum` — SHA-256 khi tài sản gắn với file nhị phân hoặc manifest cố định (`null` nếu chưa áp dụng)
13. `notes` — Ghi chú nghiệp vụ hoặc cảnh báo

> **Quy tắc liêm chính dữ liệu:** Không tạo Voice ID ElevenLabs giả, không tạo đường dẫn audio giả, không đánh dấu tài sản chưa tồn tại là sẵn sàng.

---

## 3. Phân biệt 5 loại Phiên bản (Versioning Standard)

| Loại phiên bản | Định dạng | Quy tắc tăng phiên bản | Ví dụ |
| :--- | :--- | :--- | :--- |
| **1. Project Version** | `MAJOR.MINOR.PATCH[-phase]` | Tăng `MINOR` khi hoàn tất Phase lớn; `MAJOR` khi phát hành hệ thống sản xuất ổn định | `0.1.0-p0` |
| **2. Document Version** | `MAJOR.MINOR` | Tăng `MAJOR` khi thay đổi chính sách/kiến trúc lớn; tăng `MINOR` khi bổ sung làm rõ | `1.0`, `1.1` |
| **3. Asset Version** | `MAJOR.MINOR.PATCH` | Tăng `MAJOR` khi đổi bản chất tài sản (ví dụ đổi giọng/tính cách lõi); `MINOR` mở rộng; `PATCH` tinh chỉnh nhỏ | `0.1.0`, `1.0.0` |
| **4. Episode Revision** | `r1`, `r2`, `r3` (kết hợp `CL-EP-NNNN-rX`) | Tăng số nguyên mỗi vòng chỉnh sửa kịch bản hoặc bản mix của một tập | `CL-EP-0001-r1` |
| **5. Review Package Version** | `CLSA-<PHASE>-REVIEW-v<MAJOR>.<MINOR>.zip` | Tăng `MINOR` khi rework cùng Phase; `MAJOR` cho bản chuẩn nghiệm thu | `CLSA-P0-REVIEW-v1.0.zip` |

---

## 4. Quy ước đặt tên file & thư mục

- Thư mục module cấp cao đánh số 2 chữ số (`00-` đến `17-`, `99-archive`) bằng chữ thường gạch ngang (`kebab-case`).
- Tài liệu quản trị và hồ sơ review quan trọng dùng `UPPER_SNAKE_CASE.md` hoặc `UPPER-KEBAB-CASE.md` đúng theo cấu trúc phê duyệt ở P0.
- Registry dùng `lowercase.yaml`; JSON Schema dùng `kebab-case.schema.json`; script Python dùng `snake_case.py`.
- Không ghi đè mất phiên bản đã `APPROVED` hoặc `LOCKED` (chi tiết xem [CHANGE_POLICY.md](CHANGE_POLICY.md)).
