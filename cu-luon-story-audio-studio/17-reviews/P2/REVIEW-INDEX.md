# REVIEW INDEX — HỒ SƠ NGHIỆM THU PHASE P2 (CHARACTER BIBLE v1.0)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`)
- **Phase:** `P2 — Character Bible` (`v1.0`)
- **Review Package:** `CLSA-P2-REVIEW-v1.0.zip` *(giữ nguyên bất biến `17-reviews/P0/`, `17-reviews/P1/` và toàn bộ 6 gói ZIP trước)*
- **Trạng thái hiện tại:** `P0 = APPROVED`, `P1 = APPROVED`, `P2 = WAITING_APPROVAL`, `P3..P12 = NOT_STARTED`

---

## 1. Đường đọc nhanh cho Creative Director & Executive Producer (Đọc Blind Test trước!)
1. **[CHARACTER-BLIND-TEST.md](CHARACTER-BLIND-TEST.md)** — Đọc thử độc lập `21` câu thoại + `7` phản ứng + `5` đoạn hội thoại ẩn tên hoàn toàn (không mở đáp án trước).
2. **[CHARACTER-BLIND-ANSWER-KEY.md](CHARACTER-BLIND-ANSWER-KEY.md)** — Đối chiếu đáp án và dấu hiệu nhận diện từng nhân vật.
3. **[PRODUCER-READ-FIRST.md](PRODUCER-READ-FIRST.md)** — Tóm tắt nhanh 10 phút cho Executive Producer.
4. **[CHARACTER-CONTRAST-TEST.md](CHARACTER-CONTRAST-TEST.md)** — 8 tình huống x 7 nhân vật = 56 phản ứng & đối chiếu 4 cặp dễ trùng.
5. **[OPEN-QUESTIONS.md](OPEN-QUESTIONS.md)** — Các quyết định cần chốt (gồm Mô hình A vs B cho `CL-CHR-007`).

## 2. Đường đọc toàn diện Character Bible (`02-universe/`)
1. **Tổng quan & 7 Hồ sơ nhân vật (`02-universe/characters/`):**
   - [CHARACTER_OVERVIEW.md](../../02-universe/characters/CHARACTER_OVERVIEW.md)
   - [CL-CHR-001_cu_luon.md](../../02-universe/characters/CL-CHR-001_cu_luon.md) | [CL-CHR-002_bo_le.md](../../02-universe/characters/CL-CHR-002_bo_le.md) | [CL-CHR-003_me_le.md](../../02-universe/characters/CL-CHR-003_me_le.md)
   - [CL-CHR-004_bac_tam.md](../../02-universe/characters/CL-CHR-004_bac_tam.md) | [CL-CHR-005_ong_noi.md](../../02-universe/characters/CL-CHR-005_ong_noi.md) | [CL-CHR-006_ba_hang_xom.md](../../02-universe/characters/CL-CHR-006_ba_hang_xom.md) | [CL-CHR-007_nhan_vien.md](../../02-universe/characters/CL-CHR-007_nhan_vien.md)
2. **Quan hệ, Bối cảnh & Continuity:**
   - [RELATIONSHIP_MATRIX.md](../../02-universe/relationships/RELATIONSHIP_MATRIX.md) (21 cặp) & [PRIORITY_PAIRS_DIALOGUES.md](../../02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md) (16 đoạn kiểm chứng) & [RELATIONSHIP-REVIEW.md](RELATIONSHIP-REVIEW.md)
   - [LOCATIONS_BIBLE.md](../../02-universe/locations/LOCATIONS_BIBLE.md) (10 bối cảnh đối chiếu Animation Studio)
   - [CONTINUITY_RULES.md](../../02-universe/continuity/CONTINUITY_RULES.md) & [CHILD_CHARACTER_PROTECTION.md](../../02-universe/continuity/CHILD_CHARACTER_PROTECTION.md)
3. **Báo cáo QA, Truy vết & Kiểm định kỹ thuật:**
   - [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md)
   - [P2-QA-REPORT.md](P2-QA-REPORT.md) (`P2-QA-01`..`P2-QA-12`)
   - [REQUIREMENTS-TRACEABILITY.md](REQUIREMENTS-TRACEABILITY.md)
   - [KNOWN-ISSUES.md](KNOWN-ISSUES.md)
   - [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt) & [FILE-MANIFEST.json](FILE-MANIFEST.json)

## 3. Tự chạy lại kiểm tra kỹ thuật trên bản giải nén
```bash
cd cu-luon-story-audio-studio
python3 16-tools/validate_workspace.py --phase P2
python3 16-tools/test_validation_regression.py
```
