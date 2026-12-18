# REVIEW INDEX — HỒ SƠ NGHIỆM THU PHASE P3 (STORY ENGINE v1.1)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`)
- **Phase:** `P3 — Story Engine` (`v1.1` — `CLSA-P3.1 Creative Quality & Research Rework`)
- **Review Package:** `CLSA-P3-REVIEW-v1.1.zip` *(giữ nguyên bất biến `17-reviews/P0/`, `P1/`, `P2/`, `CLSA-P3-REVIEW-v1.0.zip` và toàn bộ 7 gói ZIP trước)*
- **Trạng thái hiện tại:** `P0 = APPROVED`, `P1 = APPROVED`, `P2 = APPROVED`, `P3 = WAITING_APPROVAL`, `P4..P12 = NOT_STARTED`

---

## 1. Đường đọc nhanh (Đọc Blind Test V2 trước khi mở phân tích!)
0. **Hồ sơ sửa lỗi toàn vẹn P3.2 (mới nhất):** [../P3.2/PRODUCER-READ-FIRST.md](../P3.2/PRODUCER-READ-FIRST.md) | [../P3.2/FIX-REPORT.md](../P3.2/FIX-REPORT.md) | [../P3.2/MAPPING-AUDIT.md](../P3.2/MAPPING-AUDIT.md) | [../P3.2/REAL-DATA-ORIGINALITY-REPORT.md](../P3.2/REAL-DATA-ORIGINALITY-REPORT.md) | [../P3.2/EXECUTABLE-TEST-RESULTS.md](../P3.2/EXECUTABLE-TEST-RESULTS.md).
1. **[IDEA-BLIND-TEST-V2.md](IDEA-BLIND-TEST-V2.md)** — Đọc thử Top 10 V2 xáo trộn (`IB2-01`..`IB2-10`, không điểm, không nhãn `CL-IDEA-`, không lộ Top 5).
2. **[CREATIVE-QUALITY-REVIEW.md](CREATIVE-QUALITY-REVIEW.md)** — Phản biện Top 10 cũ, Rubric mới 9 tiêu chí 4 mức (`100` điểm), 10 câu Comedy Potential Test và Top 5 V2.
3. **[P3.1-REWORK-REPORT.md](P3.1-REWORK-REPORT.md)** & **[PRODUCER-READ-FIRST.md](PRODUCER-READ-FIRST.md)** — Đối chiếu toàn bộ yêu cầu P3.1 và tóm tắt cho Executive Producer.
4. **[OPEN-QUESTIONS.md](OPEN-QUESTIONS.md)** — Các quyết định cần Executive Producer chốt.

## 2. Đường đọc chuyên môn & Bằng chứng thực tế (`17-reviews/P3/` & `03-story-engine/`)
1. **Reference Study, Observation First & Nghiên cứu Thị trường:**
   - [../../03-story-engine/research/VIETNAMESE_HUMOR_REFERENCE.md](../../03-story-engine/research/VIETNAMESE_HUMOR_REFERENCE.md) (`quá Siêu` `yUtHuQ2bits` `TRANSCRIPT_REVIEWED` + 3 video `METADATA_ONLY`)
   - [../../03-story-engine/research/VIETNAMESE_LIFE_OBSERVATIONS.md](../../03-story-engine/research/VIETNAMESE_LIFE_OBSERVATIONS.md) (`40` quan sát `OBS-01`..`OBS-40` / `10` nhóm)
   - [MARKET-RESEARCH-REPORT.md](MARKET-RESEARCH-REPORT.md) | [COMPETITOR-EVIDENCE.md](COMPETITOR-EVIDENCE.md) (`17` kênh, `36` video thật) | [KEYWORD-LIBRARY.md](KEYWORD-LIBRARY.md) (`120` từ khóa)
2. **Kho 60 Ý tưởng, External Originality `R0`–`R5`, Series Variety & Khả thi:**
   - [../../03-story-engine/ideas/P3.1-NEW-PREMISES.md](../../03-story-engine/ideas/P3.1-NEW-PREMISES.md) | [../../03-story-engine/ideas/IDEA_CARDS_P3_1.yaml](../../03-story-engine/ideas/IDEA_CARDS_P3_1.yaml) (`CL-IDEA-0031`..`0060`)
   - [../../03-story-engine/ideas/IDEA_CARDS_30.yaml](../../03-story-engine/ideas/IDEA_CARDS_30.yaml) (`CL-IDEA-0001`..`0030`, `CL-IDEA-0003` bản `1.1.0`) | [../../13-registry/ideas.yaml](../../13-registry/ideas.yaml) (`60` ID duy nhất)
   - [ORIGINALITY-EVIDENCE-RECHECK.md](ORIGINALITY-EVIDENCE-RECHECK.md) | [ORIGINALITY-REPORT.md](ORIGINALITY-REPORT.md) | [SERIES-VARIETY-REPORT.md](SERIES-VARIETY-REPORT.md)
   - [IDEA-SELECTION-REPORT.md](IDEA-SELECTION-REPORT.md) | [PRODUCTION-FEASIBILITY.md](PRODUCTION-FEASIBILITY.md)
3. **Character Blind Test V2 (đã ghi nhận giới hạn) & Kiểm định kỹ thuật:**
   - [CHARACTER-BLIND-TEST-V2.md](CHARACTER-BLIND-TEST-V2.md) | [CHARACTER-BLIND-ANSWER-KEY-V2.md](CHARACTER-BLIND-ANSWER-KEY-V2.md) | [IDEA-BLIND-TEST.md](IDEA-BLIND-TEST.md) *(lưu lịch sử v1.0)*
   - [STORY-ENGINE-REGRESSION-REPORT.md](STORY-ENGINE-REGRESSION-REPORT.md) (`24/24` targeted tests `T01`–`T24`)
   - [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md) | [P3-QA-REPORT.md](P3-QA-REPORT.md) | [REQUIREMENTS-TRACEABILITY.md](REQUIREMENTS-TRACEABILITY.md) | [KNOWN-ISSUES.md](KNOWN-ISSUES.md)
   - [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt) & [FILE-MANIFEST.json](FILE-MANIFEST.json)

## 3. Tự chạy lại kiểm tra kỹ thuật trên bản giải nén
```bash
cd cu-luon-story-audio-studio
python3 16-tools/validate_workspace.py --phase P3
python3 16-tools/story_engine_checks.py
python3 16-tools/test_validation_regression.py
```
