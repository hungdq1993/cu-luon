# REGRESSION TEST RESULTS — KẾT QUẢ KIỂM THỬ HỒI QUY P0.2 (`T01`–`T12`)

- **Công cụ thực thi:** [../../16-tools/test_validation_regression.py](../../16-tools/test_validation_regression.py)
- **Môi trường cô lập:** Toàn bộ 12 bài test chạy trên bản sao tạm trong `tempfile.TemporaryDirectory()`, **tuyệt đối không thay đổi trạng thái hoặc file của dự án thật**.
- **Ngày chạy:** `2026-12-17`
- **Tổng kết:** **`12/12 regression tests PASSED -> EXIT 0 (PASS)`**

---

## 1. Bảng kết quả từng kịch bản (`T01`–`T12`)

| Mã test | Kịch bản kiểm thử | Kết quả kỳ vọng | Kết quả thực tế | Trạng thái |
| :-: | :--- | :--- | :--- | :---: |
| **`T01`** | P0 hợp lệ chạy `validate_workspace.py --phase P0` | `EXIT 0`, `12/12 GENERAL PASS`, `PHASE(P0) PASS` | `exit=0; phase=P0 PASS` | `PASS` |
| **`T02`** | Manifest khai báo `"phase": "P1"` nằm trong `17-reviews/P0/FILE-MANIFEST.json` | `EXIT 1`, lỗi tại `05_JSON_AND_MANIFEST` | `exit=1; caught by 05_JSON_AND_MANIFEST` | `PASS` |
| **`T03`** | Tạo manifest thử nghiệm độc lập P1 (`--manifest-only --isolated-manifest-test`) không sửa manifest P0; cấm dùng cờ này build ZIP | Sinh `17-reviews/P1/FILE-MANIFEST.json`, P0 SHA giữ nguyên, build ZIP bị chặn | `manifest_exit=0; zip_abuse_exit=1; P0 SHA unchanged=True` | `PASS` |
| **`T04`** | Chuyển `current_phase=P1`, `P1=IN_PROGRESS` khi `P0` chưa `APPROVED` | `EXIT 1`, lỗi tại `09_PROJECT_STATUS_GENERAL` | `exit=1; caught by 09_PROJECT_STATUS_GENERAL` | `PASS` |
| **`T05`** | Mô phỏng `P0=APPROVED` (có `approval_evidence`), `current_phase=P1`, `P1=IN_PROGRESS` | `EXIT 0`, `[PASS] 09_PROJECT_STATUS_GENERAL` và `[NOT_IMPLEMENTED] PHASE_P1_VALIDATOR` | `exit=0; general PASS + PHASE(P1)=NOT_IMPLEMENTED` | `PASS` |
| **`T06`** | Đặt `P0=APPROVED` nhưng `approval_evidence: null` | `EXIT 1`, lỗi tại `09_PROJECT_STATUS_GENERAL` & `10_APPROVAL_STATES` | `exit=1; caught by 09_PROJECT_STATUS_GENERAL & 10_APPROVAL_STATES` | `PASS` |
| **`T07`** | `archive_name` không khớp phase (`CLSA-P1-REVIEW-v1.0.zip` khi `phase=P0`) | Cả `validate_workspace.py` và `build_review_package.py` đều `EXIT 1` | `validator_exit=1; builder_exit=1` | `PASS` |
| **`T08`** | `P0=WAITING_APPROVAL`, `P1=NOT_STARTED`: build ZIP chính thức P1 (có và không có `--force`) | `EXIT 1` cả 2 trường hợp, 0 ZIP P1, không in `REVIEW PACKAGE READY`, P0 manifest nguyên vẹn | `exit=1; force_exit=1; p1_zip_exists=False; P0 SHA unchanged=True` | `PASS` |
| **`T09`** | Build sai version (`--phase P0 --version v9.9`) | `EXIT 1`, 0 ZIP lỗi, SHA-256 manifest gốc không đổi | `exit=1; bad_zip_exists=False; manifest_sha_unchanged=True` | `PASS` |
| **`T10`** | Build trùng ZIP không có `--force` | `EXIT 1`, cả manifest gốc và ZIP hiện tại giữ nguyên SHA-256 | `exit=1; manifest_unchanged=True; zip_unchanged=True` | `PASS` |
| **`T11`** | Mô phỏng lỗi validation trong staging | `EXIT 1`, 0 ZIP lỗi, workspace gốc & manifest & `PROJECT_STATUS.yaml` giữ nguyên và vẫn validation PASS | `build_rc=1; zip_leftover=False; orig_manifest_unchanged=True; orig_ws_val_exit=0` | `PASS` |
| **`T12`** | Build đúng phase/version trên bản sao tạm | `EXIT 0`, in `REVIEW PACKAGE READY`, 0 ZIP lồng nhau, giải nén sạch validation PASS | `build_exit=0; nested_zips=0; extracted_val_pass=True` | `PASS` |

---

## 2. Log chạy thực tế

```text
=== CLSA P0.2 REGRESSION TEST SUITE (ISOLATED TEMP COPIES) ===
Source Workspace: cu-luon-story-audio-studio
--------------------------------------------------------------------------
[PASS] T01: P0 hợp lệ phải PASS | exit=0; phase=P0 PASS
[PASS] T02: Manifest khai báo P1 nằm trong P0 phải FAIL | exit=1; caught by 05_JSON_AND_MANIFEST
[PASS] T03: Tạo manifest P1 không được sửa manifest P0 | manifest_exit=0; zip_abuse_exit=1; P0 SHA unchanged=True
[PASS] T04: Chuyển P1 khi P0 chưa APPROVED phải FAIL | exit=1; caught by 09_PROJECT_STATUS_GENERAL
[PASS] T05: P0 APPROVED hợp lệ + P1 IN_PROGRESS pass kiểm tra chung & báo NOT_IMPLEMENTED cho P1 | exit=0; general PASS + PHASE(P1)=NOT_IMPLEMENTED
[PASS] T06: APPROVED thiếu approval_evidence phải FAIL | exit=1; caught by 09_PROJECT_STATUS_GENERAL & 10_APPROVAL_STATES
[PASS] T07: Package name không khớp phase phải FAIL | validator_exit=1; builder_exit=1
[PASS] T08: P0 WAITING_APPROVAL, P1 NOT_STARTED -> build ZIP chính thức P1 phải FAIL (kể cả --force) | exit=1; force_exit=1; p1_zip_exists=False; P0 SHA unchanged=True
[PASS] T09: Build sai version phải FAIL và SHA-256 manifest gốc không thay đổi | exit=1; bad_zip_exists=False; manifest_sha_unchanged=True
[PASS] T10: Build trùng ZIP không có --force phải FAIL và không thay đổi manifest, ZIP hiện tại | exit=1; manifest_unchanged=True; zip_unchanged=True
[PASS] T11: Mô phỏng lỗi validation trong staging -> workspace gốc giữ nguyên và vẫn PASS | build_rc=1; zip_leftover=False; orig_manifest_unchanged=True; orig_ws_val_exit=0
[PASS] T12: Build đúng phase/version phải thành công, giải nén sạch và validation PASS | build_exit=0; nested_zips=0; extracted_val_pass=True
--------------------------------------------------------------------------
SUMMARY: 12/12 regression tests PASSED -> EXIT 0 (PASS)
```
