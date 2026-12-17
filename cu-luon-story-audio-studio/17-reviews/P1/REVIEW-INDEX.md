# REVIEW INDEX — HỒ SƠ NGHIỆM THU PHASE P1 (CREATIVE DNA v1.2 — STRESS TEST P1.2)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`)
- **Phase:** `P1 — Creative DNA` *(bản Creative Stress Test `CLSA-P1.2`)*
- **Review Package:** `CLSA-P1-REVIEW-v1.2.zip` *(hồ sơ `17-reviews/P0/` và các gói `P0 v1.0–v1.2`, `P1 v1.0–v1.1` giữ nguyên bất biến)*
- **Trạng thái hiện tại:** `P0 = APPROVED`, `P1 = WAITING_APPROVAL`, `P2..P12 = NOT_STARTED`

---

## 1. Đường đọc nhanh cho Executive Producer & Creative Director (Đọc Blind Test V2 trước!)
1. **[CREATIVE-BLIND-TEST-V2.md](CREATIVE-BLIND-TEST-V2.md)** — Đọc thử trực tiếp **11 kịch bản sạch** (đặt **5 mẫu mới `CAL-MS-07`..`11` lên đầu**, không điểm số, không bình luận AI, không giải thích miếng hài).
2. **[CREATIVE-STRESS-TEST-REPORT.md](CREATIVE-STRESS-TEST-REPORT.md)** — Phễu 15 premise -> loại 10 -> chọn 5 kịch bản mới + 15 phương án Hook A/B/C đánh giá 6 tiêu chí + đề xuất ứng viên Pilot (`CAL-MS-11`).
3. **[COMMON-SENSE-EVIDENCE.md](COMMON-SENSE-EVIDENCE.md)** — Kiểm tra 10 câu Common Sense có bằng chứng lượt thoại cho đủ 11 mẫu (0 câu tự khen).
4. **[P1.2-REWORK-REPORT.md](P1.2-REWORK-REPORT.md)** và **[TIMING-ESTIMATES.md](TIMING-ESTIMATES.md)** — Bảng đối chiếu yêu cầu P1.2 và đo đếm `ESTIMATED TIMING` tự động cho 11 mẫu.
5. **[PRODUCER-READ-FIRST.md](PRODUCER-READ-FIRST.md)** và **[OPEN-QUESTIONS.md](OPEN-QUESTIONS.md)** — Tóm tắt nhanh 10 phút và các quyết định cần chốt trước khi mở Phase P2.

## 2. Đường đọc toàn diện cho Creative Director
1. **Tổng quan & Trạng thái:** [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md), [../../PROJECT_STATUS.yaml](../../PROJECT_STATUS.yaml), [../../CHANGELOG.md](../../CHANGELOG.md)
2. **Trọn bộ Creative Bible v1.0 (`01-creative-dna/`):**
   - [../../01-creative-dna/BRAND_IDENTITY.md](../../01-creative-dna/BRAND_IDENTITY.md)
   - [../../01-creative-dna/AUDIENCE_PROFILE.md](../../01-creative-dna/AUDIENCE_PROFILE.md)
   - [../../01-creative-dna/COMEDY_DNA.md](../../01-creative-dna/COMEDY_DNA.md)
   - [../../01-creative-dna/DIALOGUE_STYLE_GUIDE.md](../../01-creative-dna/DIALOGUE_STYLE_GUIDE.md)
   - [../../01-creative-dna/STORYTELLING_PRINCIPLES.md](../../01-creative-dna/STORYTELLING_PRINCIPLES.md)
   - [../../01-creative-dna/CONTENT_PILLARS.md](../../01-creative-dna/CONTENT_PILLARS.md)
   - [../../01-creative-dna/ANTI_AI_SLOP.md](../../01-creative-dna/ANTI_AI_SLOP.md)
   - [../../01-creative-dna/HISTORICAL_LESSONS.md](../../01-creative-dna/HISTORICAL_LESSONS.md)
3. **Bộ mẫu Creative Calibration Test (`01-creative-dna/calibration/`):** [calibration/README.md](../../01-creative-dna/calibration/README.md) (`A`–`F`)
4. **Phản biện, QA & Truy vết:**
   - [CREATIVE-CALIBRATION-REVIEW.md](CREATIVE-CALIBRATION-REVIEW.md) *(phản biện 7 góc nhìn, minh bạch 1 AI)*
   - [P1-QA-REPORT.md](P1-QA-REPORT.md) *(12 cổng `P1-QA-01`..`P1-QA-12`, tách rõ tiêu chí kỹ thuật vs Human Review)*
   - [REQUIREMENTS-TRACEABILITY.md](REQUIREMENTS-TRACEABILITY.md) *(ánh xạ Mục 00–15)*
   - [KNOWN-ISSUES.md](KNOWN-ISSUES.md) *(gồm technical debt `TD-01` từ Creative Director)*
   - [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt) & [FILE-MANIFEST.json](FILE-MANIFEST.json)

## 3. Tự chạy lại kiểm tra kỹ thuật trên bản giải nén
```bash
cd cu-luon-story-audio-studio
python3 16-tools/validate_workspace.py --phase P1
python3 16-tools/test_validation_regression.py
```
