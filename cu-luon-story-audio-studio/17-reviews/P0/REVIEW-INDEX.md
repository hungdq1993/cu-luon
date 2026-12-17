# REVIEW INDEX — HỒ SƠ NGHIỆM THU PHASE P0 (FOUNDATION v1.2 — PATCH P0.2)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`)
- **Phase:** `P0 — Foundation` *(bản Patch kỹ thuật `CLSA-P0.2`)*
- **Review Package:** `CLSA-P0-REVIEW-v1.2.zip` *(giữ nguyên bản `v1.0` và `v1.1` không ghi đè)*
- **Trạng thái hiện tại:** `WAITING_APPROVAL` *(đã hoàn tất FIX 01–03 và `T01`–`T12`, chờ Executive Producer & Creative Director nghiệm thu)*

Tài liệu này hướng dẫn **Creative Director** và **Executive Producer** đọc và kiểm tra toàn bộ bản rework P0.1 **độc lập hoàn toàn, không cần xem lịch sử chat**.

---

## 1. Thứ tự đọc khuyến nghị cho bản Rework v1.1

1. **Báo cáo Patch P0.2 & Rework P0.1:** [P0.2-PATCH-REPORT.md](P0.2-PATCH-REPORT.md) và [P0.1-REWORK-REPORT.md](P0.1-REWORK-REPORT.md)
2. **Kết quả 12 Regression Tests (`T01`–`T12`):** [REGRESSION-TEST-RESULTS.md](REGRESSION-TEST-RESULTS.md)
3. **Tổng quan điều hành & Trạng thái dự án:** [EXECUTIVE-SUMMARY.md](EXECUTIVE-SUMMARY.md), [../../PROJECT_STATUS.yaml](../../PROJECT_STATUS.yaml), [../../CHANGELOG.md](../../CHANGELOG.md)
4. **Các nâng cấp kiến trúc & dữ liệu mới trong P0.1:**
   - [../../13-registry/characters.yaml](../../13-registry/characters.yaml) *(chuẩn hóa 4 lớp cho `CL-CHR-002` — Bố Lé)*
   - [../../12-analytics/historical-baseline/BASELINE-COMPARISON.md](../../12-analytics/historical-baseline/BASELINE-COMPARISON.md) *(kèm [BUA-BANK-50K.md](../../12-analytics/historical-baseline/BUA-BANK-50K.md) và [THAY-LANG-BAC-TAM.md](../../12-analytics/historical-baseline/THAY-LANG-BAC-TAM.md))*
   - [../../00-governance/ARCHITECTURE.md](../../00-governance/ARCHITECTURE.md) *(Originality & Series Variety 3 lớp, 22 trường)*
   - [../../00-governance/CREATIVE_FEEDBACK_LOOP.md](../../00-governance/CREATIVE_FEEDBACK_LOOP.md) *(vòng phản hồi `P12 -> P1..P9`, 8 trường)*
   - [../../00-governance/ROADMAP.md](../../00-governance/ROADMAP.md), [../../00-governance/DECISION_LOG.md](../../00-governance/DECISION_LOG.md), [../../00-governance/RISK_REGISTER.md](../../00-governance/RISK_REGISTER.md)
5. **Bằng chứng kiểm định & Manifest SHA-256:**
   - [P0-QA-REPORT.md](P0-QA-REPORT.md)
   - [REQUIREMENTS-TRACEABILITY.md](REQUIREMENTS-TRACEABILITY.md)
   - [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt)
   - [FILE-MANIFEST.json](FILE-MANIFEST.json)
6. **Câu hỏi mở (đã chốt Q1–Q5) & Vấn đề tồn tại:** [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md), [KNOWN-ISSUES.md](KNOWN-ISSUES.md)

---

## 2. Tự chạy lại toàn bộ kiểm định & regression test trên bản giải nén

Yêu cầu: Python 3 (`>= 3.10`) và `PyYAML` (`pip3 install -r 16-tools/requirements.txt`).

```bash
cd cu-luon-story-audio-studio
python3 16-tools/validate_workspace.py
python3 16-tools/test_validation_regression.py
```

Kết quả kỳ vọng:
- `validate_workspace.py`: `GENERAL: 12/12 PASS`, `PHASE(P0): PASS`, `OVERALL: EXIT 0 (PASS)`, khớp 100% SHA-256 với [FILE-MANIFEST.json](FILE-MANIFEST.json).
- `test_validation_regression.py`: `12/12 regression tests PASSED -> EXIT 0 (PASS)` chạy hoàn toàn trên bản sao tạm.
