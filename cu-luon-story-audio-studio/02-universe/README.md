# 02-universe — Quản lý Vũ trụ, Nhân vật & Continuity (Character Bible v1.0)

- **Mục đích:** Quản lý hồ sơ tính cách/tâm lý & Dialogue DNA của 7 nhân vật lõi (`characters/`), sơ đồ 21 quan hệ & 8 cặp hội thoại ưu tiên (`relationships/`), hệ thống 10 bối cảnh thường xuyên (`locations/`) và quy tắc continuity + bảo vệ nhân vật trẻ em (`continuity/`).
- **Phạm vi trách nhiệm:** Xây dựng và bảo trì chiều sâu thế giới *Vũ Trụ Cu Lươn* ở tầng nội dung/kịch bản (không vẽ hình, không rigging/IK, không chọn Voice ID, không gọi ElevenLabs).
- **Input:** `01-creative-dna/` (`APPROVED`), [../13-registry/characters.yaml](../13-registry/characters.yaml), [../00-governance/SOURCE_AUDIT.md](../00-governance/SOURCE_AUDIT.md), [../17-reviews/P1/CREATIVE-BLIND-TEST-V2.md](../17-reviews/P1/CREATIVE-BLIND-TEST-V2.md).
- **Phase sở hữu:** `P2` (Trạng thái hiện tại: `WAITING_APPROVAL` — chưa khóa Character Bible).
- **Điều kiện được phép thay đổi:** Không tự đổi `Character ID` hay `animation_role`; thay đổi sau khi `LOCKED` phải qua [../00-governance/CHANGE_POLICY.md](../00-governance/CHANGE_POLICY.md).
- **Liên kết tới nguồn dữ liệu chính thức:** [../13-registry/characters.yaml](../13-registry/characters.yaml), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).

---

## Danh mục tài liệu Character Bible v1.0 (`02-universe/`)

### 1. Nhân vật (`characters/`)
- [CHARACTER_OVERVIEW.md](characters/CHARACTER_OVERVIEW.md) — Tổng quan 7 nhân vật, 4 lớp định danh & bảng phân biệt 4 cặp trọng điểm
- [CL-CHR-001_cu_luon.md](characters/CL-CHR-001_cu_luon.md) — **Cu Lươn** (`cu_luon`)
- [CL-CHR-002_bo_le.md](characters/CL-CHR-002_bo_le.md) — **Bố Lé** (`bo_lun`, alias `Bố Lùn`, legacy `bo_le`)
- [CL-CHR-003_me_le.md](characters/CL-CHR-003_me_le.md) — **Mẹ Lé** (`me_le`, legacy `me_ngheo`)
- [CL-CHR-004_bac_tam.md](characters/CL-CHR-004_bac_tam.md) — **Bác Tám** (`bac_tam`)
- [CL-CHR-005_ong_noi.md](characters/CL-CHR-005_ong_noi.md) — **Ông Nội** (`ong_noi`)
- [CL-CHR-006_ba_hang_xom.md](characters/CL-CHR-006_ba_hang_xom.md) — **Bà Hàng Xóm** (`hang_xom`)
- [CL-CHR-007_nhan_vien.md](characters/CL-CHR-007_nhan_vien.md) — **Nhân Viên** (`teller` — gồm phân tích Mô hình A vs Mô hình B)

### 2. Quan hệ (`relationships/`)
- [RELATIONSHIP_MATRIX.md](relationships/RELATIONSHIP_MATRIX.md) — Ma trận 21 cặp quan hệ từ 7 nhân vật
- [PRIORITY_PAIRS_DIALOGUES.md](relationships/PRIORITY_PAIRS_DIALOGUES.md) — 8 cặp ưu tiên x 2 đoạn hội thoại kiểm chứng (`16` đoạn, `CALIBRATION_SAMPLE`)

### 3. Bối cảnh (`locations/`)
- [LOCATIONS_BIBLE.md](locations/LOCATIONS_BIBLE.md) — 10 bối cảnh thường xuyên & đối chiếu trạng thái Animation Studio downstream

### 4. Continuity & Bảo vệ trẻ em (`continuity/`)
- [CONTINUITY_RULES.md](continuity/CONTINUITY_RULES.md) — 6 nhãn continuity, quy tắc không suy diễn, vòng đời nhân vật & backlog Creative Director sau P1.2
- [CHILD_CHARACTER_PROTECTION.md](continuity/CHILD_CHARACTER_PROTECTION.md) — Chính sách bảo vệ nhân vật trẻ em (`CL-CHR-001`)
