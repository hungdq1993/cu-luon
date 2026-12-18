# CHANGELOG — CU LUON — STORY & AUDIO STUDIO (CLSA)

Mọi thay đổi quan trọng của dự án được ghi nhận theo chuẩn phiên bản trong [00-governance/NAMING_VERSIONING.md](00-governance/NAMING_VERSIONING.md).

---

## [0.4.2-p3.2.1] — 2026-12-18

### Fixed (Phase P3.2.1 — Final Integrity Patch trên nhánh `beta`, baseline `a0f1249`)
- **FIX 01 — Structured External Originality Verdict (`16-tools/story_engine_checks.py`):** Bổ sung `evaluate_structured_comparison()` yêu cầu đủ 5 trường cấu trúc (`situation_similarity`, `mechanism_similarity`, `twist_similarity`, `punchline_similarity`, `comparison_verdict`), chặn suy luận `DIFFERENT` chỉ từ ghi chú, chặn mâu thuẫn dữ liệu -> `NEEDS_HUMAN_REVIEW`, cập nhật `T30` theo schema mới và bổ sung `T31`–`T36` (`36/36 PASS`).
- **FIX 02 — Report Integrity & Mapping Uniqueness (`16-tools/validate_workspace.py`, `16-tools/test_validation_regression.py`):** Đối chiếu trực tiếp từng dòng `(id, actual, status)` của 3 báo cáo test và toàn bộ `real_data_metrics` của `REAL-DATA-ORIGINALITY-REPORT.md` với JSON thực thi thật; kiểm tra đủ và duy nhất 10/10 dòng mapping trên 5 báo cáo lựa chọn; bổ sung 4 negative tests `T18`–`T21` (`21/21 PASS`).

---

## [0.4.2-p3.2] — 2026-12-18

### Fixed & Added (Phase P3.2 — Story Engine Integrity & Validation Fix trên nhánh `beta`)
- **FIX 01 — Single Source of Truth (`03-story-engine/ideas/P3_SELECTION_SSOT.yaml`, `16-tools/generate_p3_reports.py`):** Chuẩn hóa ánh xạ `blind_id -> idea_id -> title -> character -> score -> ranking`, tự động sinh các báo cáo P3/P3.2 từ YAML gốc (khắc phục triệt để 10/10 sai lệch v1.1), và bật check `P3_10_SSOT_MAPPING_INTEGRITY` trong `validate_workspace.py`.
- **FIX 02 — External Originality Strict Whitelist (`16-tools/story_engine_checks.py`):** Xử lý thận trọng `SOURCE_ACCESS_LIMITED`, `METADATA_ONLY`, `UNKNOWN`, `EMPTY`, `MISSING_EVIDENCE`; chỉ cho phép `CONTENT_REVIEWED` khi có bằng chứng đối chiếu nội dung hợp lệ; bổ sung regression tests `T25`–`T30`.
- **FIX 03 — Real Data Validation (`17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md`):** Quét thật đủ `1.770` cặp trên `60` Idea Cards (`PUBLISHED=0`, `UNPRODUCED=60`), xuất danh sách `23` cặp nghi trùng/cần lưu ý (`WATCH_NEAR_SIMILAR`) kèm lý do, giữ nguyên `22` cặp `LEVEL_1_SAME_TOPIC_ALLOWED` không tự động loại.
- **FIX 04 — Executable QA (`16-tools/validate_workspace.py`, `16-tools/test_validation_regression.py`):** `P3_05` thực thi thật `story_engine_checks.py --json-summary`, kiểm tra ID duy nhất `T01`–`T30` + `1.770` cặp thật + chống báo cáo cũ/giả; bổ sung 5 negative tests `T13`–`T17`.
- **FIX 05 — Producer Review (`17-reviews/P3.2/`):** Đánh dấu 5 ứng viên Producer quan tâm (`0033`, `0039`, `0031`, `0037`, `0041`) trong SSOT & registry với `approved: false` (chưa tự phê duyệt); không tạo ZIP mới, không tạo PR, không merge `main`, không mở P4.

### Status
- `P0`: `APPROVED` | `P1`: `APPROVED` | `P2`: `APPROVED` | `P3`: `WAITING_APPROVAL` (`WAITING_PRODUCER_REVIEW`) | `P4`–`P12`: `NOT_STARTED`.

---

## [0.4.1-p3.1] — 2026-12-17

### Changed & Added (Phase P3.1 — Creative Quality & Research Rework)
- **Reference Study & Observation First (`03-story-engine/research/`):** Khảo sát công khai thật kênh `quá Siêu` (`yUtHuQ2bits`: `7,185,606 views`, `vi-orig` auto-sub `3,106` ký tự -> `TRANSCRIPT_REVIEWED`; 3 video mới cùng kênh: `METADATA_ONLY`) vào `VIETNAMESE_HUMOR_REFERENCE.md`; xây dựng `40` quan sát sinh hoạt Việt Nam (`OBS-01`..`OBS-40`) chia `10` nhóm trong `VIETNAMESE_LIFE_OBSERVATIONS.md`; cập nhật `IDEA_GENERATION_METHOD.md` thành phễu 6 bước bắt đầu từ Bước 0 *Observation First*.
- **Sửa `CL-IDEA-0003` & Mở rộng 30 Premise Mới (`03-story-engine/ideas/`, `13-registry/ideas.yaml`):** Sửa mâu thuẫn kết cục của `CL-IDEA-0003` lên `version: 1.1.0` giữ nguyên Permanent ID; phát triển `30` premise hoàn toàn mới `CL-IDEA-0031`..`0060` (`P3.1-NEW-PREMISES.md`, `IDEA_CARDS_P3_1.yaml`), mở rộng `13-registry/ideas.yaml` lên `60` Permanent Idea ID duy nhất (`0` ghi đè, `0` lỗi schema).
- **Top 10 V2, Top 5 V2 & Blind Test V2 (`17-reviews/P3/`):** Đánh giá bằng Rubric mới 9 tiêu chí 4 mức (`100` điểm) + 10 câu Comedy Potential Test (`CREATIVE-QUALITY-REVIEW.md`), xuất bản `IDEA-BLIND-TEST-V2.md` sạch (`IB2-01`..`IB2-10` xáo trộn, 0 điểm/0 nhãn/0 Top 5).
- **External Originality thang `R0`–`R5` (`ORIGINALITY-EVIDENCE-RECHECK.md`):** Xóa bỏ kết luận `LOW_RISK` từ `R0`/`METADATA_ONLY`; gắn trạng thái trung thực `INSUFFICIENT_RELEVANT_EVIDENCE` + `NEEDS_HUMAN_REVIEW` và cảnh báo rủi ro mô-típ quen cho `CL-IDEA-0045`.
- **Nâng cấp Story Engine & Regression `T01`–`T24` (`16-tools/story_engine_checks.py`):** Bổ sung membership check cho list nhân vật, `FINANCIAL_TAXONOMY`, chuẩn hóa `CM-ID`, `LEVEL_2`/`LEVEL_3`, bảo vệ `twist=None`, `EDITORIAL_REVIEW_REQUIRED`, phân tách 12 chiều `AUTOMATED_CHECK` vs `EDITORIAL_CHECK` -> đạt `24/24 PASS` (`STORY-ENGINE-REGRESSION-REPORT.md`).
- **Ghi nhận giới hạn Character Blind Test V2 & Đóng gói `v1.1`:** Ghi rõ giới hạn tính độc lập của `CHARACTER-BLIND-TEST-V2.md` vào backlog trước P4 (`KNOWN-ISSUES.md`), tạo `P3.1-REWORK-REPORT.md` và đóng gói `CLSA-P3-REVIEW-v1.1.zip` (giữ nguyên toàn bộ 8 gói ZIP trước).

### Status
- `P0`: `APPROVED` | `P1`: `APPROVED` | `P2`: `APPROVED` | `P3`: `WAITING_APPROVAL` (`v1.1`) | `P4`–`P12`: `NOT_STARTED`.

---

## [0.4.0-p3] — 2026-12-17

### Approved
- **Phase P2 Character Bible:** Executive Producer phê duyệt chính thức dựa trên `CLSA-P2-REVIEW-v1.0.zip` (`CL-DEC-025`); Character Bible giữ trạng thái `APPROVED` (chưa `LOCKED`), chốt `CL-CHR-007` theo Mô hình B, ưu tiên bối cảnh animation sẵn có cho các tập đầu, ghi nhận 8 điểm backlog P2 và cho phép triển khai Phase P3 — Story Engine.

### Added (Phase P3 — Story Engine v1.0)
- **Khảo sát Thị trường & Đối thủ công khai thực tế (`03-story-engine/research/`):** Xác minh công khai `17` kênh độc lập và `36` video YouTube thật qua `yt-dlp --skip-download` (`METADATA_ONLY`); ghi rõ `SOURCE_ACCESS_LIMITED` cho TikTok/Facebook Reels/Google Trends; xây dựng `KEYWORD_LIBRARY.md` gồm `120` cụm từ khóa tiếng Việt chia `18` nhóm gắn 5 nhãn trạng thái.
- **Hệ thống quản lý Trend (`03-story-engine/trends/`):** Hoàn thiện `TREND_MANAGEMENT_SYSTEM.md` với 8 nhóm phân loại, 9 trường/trend và 6 trạng thái vòng đời (`NEW`, `OBSERVING`, `USABLE`, `SATURATED`, `EXPIRED`, `REJECTED`).
- **Phễu Ý tưởng thực chiến (`60 -> 30 -> Top 10 -> Top 5`):** Tạo `RAW_PREMISES_60.md`, `archive/REJECTED_PREMISES.md` (30 premise bị loại), `IDEA_CARDS_30.yaml`/`md` (30 Idea Cards `CL-IDEA-0001`..`0030` đồng bộ đủ 22 trường `ARCHITECTURE.md` với trường 22 = `conflict_type` + 10 trường metadata quản trị), và đăng ký vào `13-registry/ideas.yaml`.
- **Originality 3 lớp, Series Variety & Targeted Tests:** Chạy 20 truy vấn YouTube thật kiểm tra External Originality cho Top 10 (`ORIGINALITY_ENGINE.md`); thiết lập Series Variety 3 cửa sổ (`5/10/30`), 12 chiều, 7 cảnh báo biên tập (`SERIES_VARIETY_ENGINE.md`); xây dựng `16-tools/story_engine_checks.py` chạy thật `12/12` targeted tests (`T01`–`T12`) trên `SIMULATED_TEST_DATA`.
- **Hồ sơ Review P3 & Hai bài Blind Test (`17-reviews/P3/`):** Hoàn thiện 19 tài liệu review gồm `IDEA-BLIND-TEST.md` (10 ý tưởng xáo trộn không điểm/không lộ Top 5), `CHARACTER-BLIND-TEST-V2.md` (21 câu thoại + 7 phản ứng hoàn toàn mới bổ sung backlog P2), `IDEA-SELECTION-REPORT.md` (Rubric 100 điểm + Benchmark `CAL-MS-08`), `PRODUCTION-FEASIBILITY.md`, `P3-QA-REPORT.md`, nâng cấp `validate_phase_p3()`, và đóng gói `CLSA-P3-REVIEW-v1.0.zip`.

### Status
- `P0`: `APPROVED` | `P1`: `APPROVED` | `P2`: `APPROVED` | `P3`: `WAITING_APPROVAL` (`v1.0`) | `P4`–`P12`: `NOT_STARTED`.

---

## [0.3.0-p2] — 2026-12-17

### Approved
- **Phase P1 Creative DNA:** Executive Producer phê duyệt chính thức dựa trên `CLSA-P1-REVIEW-v1.2.zip` (`CL-DEC-022`); Creative Bible giữ trạng thái `APPROVED` (chưa `LOCKED` tới khi có dữ liệu kiểm chứng Pilot) và cho phép triển khai Phase P2 — Character Bible.
- **Creative Director Decisions & Backlog (`CL-DEC-023`):** Ghi nhận 4 Golden Samples ưu tiên (`CAL-MS-08`, `CAL-MS-06`, `CAL-MS-04`, `CAL-PP-08`), ứng viên Pilot ưu tiên hiện tại (`CAL-MS-08`), và 8 mục backlog chuyển sang P3/P4/P10 mà không mở lại P1.

### Added (Phase P2 — Character Bible v1.0)
- **7 Hồ sơ Nhân vật & Dialogue DNA (`02-universe/characters/`):** Hoàn thiện `CHARACTER_OVERVIEW.md` và 7 hồ sơ riêng (`CL-CHR-001`..`CL-CHR-007`), mỗi hồ sơ đủ 25 mục tính cách/hành vi có ví dụ cụ thể, 15 thuộc tính Dialogue DNA, 10 ví dụ thoại đúng vai và 5 ví dụ sai vai; phân tích Mô hình A vs Mô hình B cho `CL-CHR-007` (đề xuất Mô hình B có neo bản sắc, `PROPOSED`).
- **Relationship Engine (`02-universe/relationships/`):** Hoàn thiện `RELATIONSHIP_MATRIX.md` (đủ 21 cặp x 10 thuộc tính) và `PRIORITY_PAIRS_DIALOGUES.md` (8 cặp ưu tiên x 2 đoạn thoại kiểm chứng = 16 đoạn `CALIBRATION_SAMPLE`).
- **Locations Bible & Continuity (`02-universe/locations/`, `02-universe/continuity/`):** Hoàn thiện `LOCATIONS_BIBLE.md` (10 bối cảnh đối chiếu read-only Animation Studio downstream), `CONTINUITY_RULES.md` (6 nhãn continuity, 3 ví dụ chống suy diễn, vòng đời nhân vật, 8 mục backlog CD), và `CHILD_CHARACTER_PROTECTION.md` (4 lằn ranh đỏ tuyệt đối cho `CL-CHR-001`).
- **Hồ sơ Review P2 & Blind Character Test (`17-reviews/P2/`):** Tạo đủ 13 tài liệu review gồm `CHARACTER-BLIND-TEST.md` (21 câu + 7 phản ứng + 5 đoạn hội thoại ẩn tên sạch), `CHARACTER-BLIND-ANSWER-KEY.md`, `CHARACTER-CONTRAST-TEST.md` (8 tình huống x 7 nhân vật = 56 phản ứng), `PRODUCER-READ-FIRST.md`, `P2-QA-REPORT.md` (`P2-QA-01`..`P2-QA-12`), và đóng gói `CLSA-P2-REVIEW-v1.0.zip`.
- **P2 Technical Validator:** Triển khai `validate_phase_p2()` (`8/8 PASS`) trong `16-tools/validate_workspace.py`, giữ `P3..P12 = NOT_IMPLEMENTED`, và chạy regression `T01`–`T12` đạt `12/12 PASS`.

### Status
- `P0`: `APPROVED` | `P1`: `APPROVED` | `P2`: `WAITING_APPROVAL` (`v1.0`, chưa khóa Character Bible) | `P3`–`P12`: `NOT_STARTED`.

---

## [0.2.2-p1.2] — 2026-12-17

### Changed & Added (Phase P1.2 — Creative Stress Test)
- **Khắc phục triệt để lỗi sáng tạo từ P1.1:**
  - `CAL-PP-01`: Thay chi tiết vô lý *"miếng ba chỉ trên vai"* bằng gói khăn lạnh quán nướng rơi từ túi quần.
  - `CAL-MS-02`: Nâng cú chốt bằng hành động Bà Hàng Xóm tự lết chậu cây 70kg sau câu hỏi Toán của Cu Lươn; xử lý dứt điểm sai lệch số tiếng (`57` vs `66` -> đồng bộ tự động `64 tiếng`).
  - `CAL-MS-03`: Khóa rõ động cơ đòi **dép siêu nhân** và xử lý logic chân trẻ lớn dần bằng 5 đôi dép tổ ong dán cỡ `36, 37, 38, 39, 40`.
  - `CAL-MS-04`: Bỏ chi tiết gượng ép áo xanh/áo vàng; bổ sung lý do im lặng hợp lý (Cu Lươn bị Bố Lé quát *"Người lớn đang nói chuyện, im!"* ở lượt 5).
  - `CAL-MS-05`: Loại bỏ thoại văn viết (*"Thời buổi này phải có phương án dự phòng"*, *"Quạt pin tốn hơi"*), thay bằng khẩu ngữ đời thường miền Bắc.
  - `CAL-MS-06`: Giữ nguyên bản chuẩn và bổ sung thêm 2 phương án kết thúc để đối chiếu trong phân tích.
- **Creative Independence & Hook Test (`17-reviews/P1/CREATIVE-STRESS-TEST-REPORT.md`):** Phát triển 15 premise ngắn (<= 2 câu), loại 10 kèm lý do cụ thể, chọn 5 kịch bản mới (`CAL-MS-07`..`11`), kèm 3 phương án Hook (`A`, `B`, `C`) đánh giá 6 tiêu chí cho từng mẫu và đề xuất `CAL-MS-11` vào danh sách ứng viên Pilot (chỉ ghi ở báo cáo phân tích).
- **Real Common Sense Test (`17-reviews/P1/COMMON-SENSE-EVIDENCE.md`):** Loại bỏ toàn bộ cụm tự khen (*Tự nhiên 100%, Hợp lý tuyệt đối, Logic 100%, Chắc chắn gây cười, Cực đời, Cực duyên*) và lập bảng 10 câu hỏi có dẫn chứng lượt thoại cho đủ 11 kịch bản.
- **Blind Review V2 & Tự động đo Timing:** Tạo `17-reviews/P1/CREATIVE-BLIND-TEST-V2.md` sạch (đặt 5 mẫu mới `CAL-MS-07`..`11` lên đầu, 0 bình luận AI/điểm số/nhãn cơ chế); đếm tự động bằng Python 3 toàn bộ 11 mẫu vào `17-reviews/P1/TIMING-ESTIMATES.md` (`14.9s–29.4s` `ESTIMATED TIMING`).
- **Hồ sơ Review & Validator P1.2:** Bổ sung `P1.2-REWORK-REPORT.md`, nâng cấp `validate_workspace.py` kiểm tra 11 mẫu + `CREATIVE-BLIND-TEST-V2.md` + chống tự khen, và đóng gói `CLSA-P1-REVIEW-v1.2.zip` (giữ nguyên toàn bộ `P0 v1.0–v1.2`, `P1 v1.0`, `P1 v1.1`).

### Status
- `P0`: `APPROVED` | `P1`: `WAITING_APPROVAL` (`v1.2`) | `P2`–`P12`: `NOT_STARTED`.

---

## [0.2.1-p1.1] — 2026-12-17

### Changed & Added (Phase P1.1 — Creative Quality Rework)
- **5 Nguyên tắc sáng tạo:** Cập nhật `BRAND_IDENTITY.md` và `COMEDY_DNA.md` bổ sung *Duyên ở cách dùng từ* (`C5`) và *Đơn giản để ai nghe cũng hiểu* (`C6`), giữ nguyên định dạng hoạt hình đối thoại (không narrator).
- **Chất văn dân dã, Golden Samples & Dialogue Compression:** Cập nhật `DIALOGUE_STYLE_GUIDE.md` bổ sung mục *Chất văn dân dã và nghệ thuật dùng từ gây cười* (ghi rõ `SOURCE_ACCESS_LIMITED` cho `yUtHuQ2bits`), bảo toàn 3 mẫu `GOLD-01` (`CAL-PP-08`), `GOLD-02` (`CAL-PP-03`), `GOLD-03` (`CAL-CV-03` 2 lượt đầu), bổ sung nguyên tắc nén thoại + **30% Cut Test**, và rà soát làm sạch 42 cặp `BEFORE`/`AFTER`.
- **Common Sense Test 10 câu hỏi:** Bổ sung vào `STORYTELLING_PRINCIPLES.md` và áp dụng cho toàn bộ 6 micro-story.
- **Viết lại `CAL-MS-01..03` & Thêm 3 mẫu Blind mới `CAL-MS-04..06`:** Nén thoại mạnh (`CAL-MS-02` giảm ~56% từ ~130 tiếng xuống 57 tiếng), loại bỏ lỗi nhân vật ngu vô lý/chi tiết phi lý/tự độc thoại giải thích; thỏa đủ 4 ràng buộc chéo trên `MS-04..06`.
- **Originality & Evidence Cleanup:** Gỡ bỏ toàn bộ khẳng định quá mức (*100% nguyên bản, chắc chắn...*) khỏi `01-creative-dna/` và `17-reviews/P1/`; cập nhật `HISTORICAL_LESSONS.md` và `PRODUCER-READ-FIRST.md` tách bạch `OBSERVED DATA` vs `EDITORIAL HYPOTHESIS`.
- **Hồ sơ Review P1.1 (`v1.1`):** Bổ sung `CREATIVE-BLIND-TEST.md` (6 kịch bản sạch không bình luận AI), `TIMING-ESTIMATES.md` (`ESTIMATED TIMING`), `DIALOGUE-BEFORE-AFTER.md`, `P1.1-REWORK-REPORT.md`; cập nhật `validate_workspace.py` kiểm tra 6 mẫu + chống khẳng định quá mức + sạch Blind Test; đóng gói `CLSA-P1-REVIEW-v1.1.zip` (giữ nguyên `P1 v1.0` và `P0 v1.0–v1.2`).

### Status
- `P0`: `APPROVED` | `P1`: `WAITING_APPROVAL` (`v1.1`) | `P2`–`P12`: `NOT_STARTED`.

---

## [0.2.0-p1] — 2026-12-17

### Approved
- **Phase P0 Foundation:** Executive Producer phê duyệt chính thức dựa trên `CLSA-P0-REVIEW-v1.2.zip` (`CL-DEC-017`) và cho phép triển khai Phase P1 — Creative DNA.

### Added (Phase P1 — Creative DNA v1.0)
- **Creative Bible v1.0 (`01-creative-dna/`):** Hoàn thiện trọn bộ 8 tài liệu nền tảng sáng tạo với chuẩn 8 thành phần cho các nguyên tắc cốt lõi: `BRAND_IDENTITY.md`, `AUDIENCE_PROFILE.md`, `COMEDY_DNA.md` (4 trụ cột + 12 cơ chế hài), `DIALOGUE_STYLE_GUIDE.md` (10 kỹ thuật thoại + quy tắc trend + 42 cặp `BEFORE`/`AFTER`), `STORYTELLING_PRINCIPLES.md`, `CONTENT_PILLARS.md` (12 nhóm chủ đề + 8 trục đa dạng hóa), `ANTI_AI_SLOP.md` (20 lỗi AI-slop + cách sửa) và `HISTORICAL_LESSONS.md` (đối chiếu 11 tiêu chí giữa *Bựa Bank 50K* và *Thầy Lang Bác Tám*).
- **Creative Calibration Test (`01-creative-dna/calibration/`):** Tạo bộ mẫu kiểm chứng gắn nhãn `CALIBRATION_SAMPLE` gồm 10 cặp Hook, 10 cặp Ping-Pong, 10 cặp Punchline, 5 tình huống x 3 cơ chế hài, 5 đoạn đối chiếu giọng nhân vật và 3 micro-story hoàn chỉnh hoàn toàn nguyên bản.
- **P1 Technical Validator & Regression Suite:** Triển khai `validate_phase_p1()` trong `16-tools/validate_workspace.py` (chỉ xác nhận tiêu chí khách quan, giữ `P2..P12 = NOT_IMPLEMENTED`, tách bạch Human Review) và cập nhật `16-tools/test_validation_regression.py` (`T01`–`T12` `12/12 PASS`).
- **Hồ sơ Review P1 (`17-reviews/P1/`):** Tạo đủ 10 tài liệu review gồm `PRODUCER-READ-FIRST.md` (đọc nhanh 10 phút cho Executive Producer), `CREATIVE-CALIBRATION-REVIEW.md` (phản biện 7 góc nhìn minh bạch 1 AI), `P1-QA-REPORT.md` (`P1-QA-01`..`P1-QA-12`), `KNOWN-ISSUES.md` (ghi nhận technical debt `TD-01` từ Creative Director) và đóng gói `CLSA-P1-REVIEW-v1.0.zip`.

### Status
- `P0`: `APPROVED` (hồ sơ `17-reviews/P0/` và các gói `v1.0`–`v1.2` giữ nguyên bất biến).
- `P1`: `WAITING_APPROVAL` (chưa khóa Creative Bible, chờ Human Review & phê duyệt).
- `P2`–`P12`: `NOT_STARTED`.

---

## [0.1.2-p0.2] — 2026-12-17

### Fixed (Phase P0.2 — Final Technical Patch)
- **FIX 01 — Review Package Phase Guard:** Bổ sung kiểm tra nghiêm ngặt trong `16-tools/build_review_package.py` trước mọi lần đóng gói chính thức (`requested_phase == current_phase`, khớp `review_package.{phase,version,archive_name,review_dir}`, cấm đóng gói cho phase `NOT_STARTED`, kiểm tra đủ `approval_evidence` tiền đề, `--force` không bỏ qua điều kiện phê duyệt); giữ chế độ `--manifest-only --isolated-manifest-test` cho kiểm thử độc lập `T03`.
- **FIX 02 — Atomic Manifest & Package Build (9 bước):** Toàn bộ quá trình sinh manifest, validate, build ZIP tạm và giải nén kiểm chứng diễn ra trong staging tạm; chỉ commit nguyên tử `FILE-MANIFEST.json` và ZIP đích sau khi 100% các bước đạt chuẩn. Khi thất bại, workspace gốc, manifest gốc, `PROJECT_STATUS.yaml` và ZIP đã phát hành giữ nguyên SHA-256.
- **FIX 03 — Đính chính Historical Baseline Bựa Bank:** Cập nhật `12-analytics/historical-baseline/BUA-BANK-50K.md` và `BASELINE-COMPARISON.md` với `Retention graph: AVAILABLE_IN_SCREENSHOT` và `Exact per-second retention data: UNKNOWN` (không tự tạo số liệu từng giây, giữ nguyên mọi chỉ số lịch sử khác).
- **Regression Test Suite (`T01`–`T12`):** Mở rộng `16-tools/test_validation_regression.py` thêm `T08`–`T12` trên bản sao tạm — đạt `12/12 PASS`.
- **Review Package v1.2:** Bổ sung `17-reviews/P0/P0.2-PATCH-REPORT.md`, cập nhật `REGRESSION-TEST-RESULTS.md`, `KNOWN-ISSUES.md`, `VALIDATION-RESULTS.txt`, `FILE-MANIFEST.json` và đóng gói `CLSA-P0-REVIEW-v1.2.zip` (giữ nguyên `v1.0` và `v1.1`).

### Status
- `P0`: `WAITING_APPROVAL` (bản patch `v1.2` chờ nghiệm thu).
- `P1`–`P12`: `NOT_STARTED`.

---

## [0.1.1-p0.1] — 2026-12-17

### Changed & Added (Phase P0.1 — Foundation Rework)
- **Phase-Aware Validation & Package Builder:** Tách bạch kiểm định chung (`12` hạng mục) và kiểm định riêng theo Phase trong `16-tools/validate_workspace.py`; báo rõ `NOT_IMPLEMENTED` cho Phase `P1`–`P12` chưa có validator chuyên môn (không báo PASS giả); nâng cấp `16-tools/build_review_package.py` đồng bộ `phase`/`version`/`package_name`, không ghi đè manifest phase trước và không ghi đè bản `v1.0`.
- **Regression Tests (`T01`–`T07`):** Bổ sung `16-tools/test_validation_regression.py` chạy hoàn toàn trên bản sao tạm, xác minh 7 kịch bản bắt buộc và lưu bằng chứng thực tế tại `17-reviews/P0/REGRESSION-TEST-RESULTS.md`.
- **Chuẩn hóa định danh `CL-CHR-002`:** Cập nhật `13-registry/characters.yaml` tách rõ 4 lớp (`display_name: Bố Lé`, `aliases: Bố Lùn`, `id: CL-CHR-002`, `animation_role: bo_lun`, `legacy_downstream_role_aliases: bo_le`) mà không sửa source animation downstream.
- **Historical Performance Baseline:** Bổ sung `12-analytics/historical-baseline/{BUA-BANK-50K.md, THAY-LANG-BAC-TAM.md, BASELINE-COMPARISON.md}` với 5 nhãn nhận thức chuẩn và bộ guardrail chống lạm dụng dữ liệu.
- **Originality & Series Variety 3 lớp:** Nâng cấp `00-governance/ARCHITECTURE.md` (Internal Originality, External Originality, Series Variety; mở rộng từ 14 lên 22 trường; hỗ trợ phát hiện 8 mẫu lặp) và bổ sung trách nhiệm kiểm định vào `P3`, `P4`, `P5` trong `00-governance/ROADMAP.md`.
- **Creative Feedback Loop:** Bổ sung `00-governance/CREATIVE_FEEDBACK_LOOP.md` thiết kế luồng `P12 -> P1..P9` kèm 8 trường dữ liệu bắt buộc và quy tắc không tự sửa Creative DNA đã `LOCKED`.
- **Chốt Open Questions (`Q1`–`Q5`):** Ghi nhận đầy đủ chỉ đạo của Executive Producer vào `17-reviews/P0/OPEN-QUESTIONS.md`, `00-governance/DECISION_LOG.md` (`CL-DEC-011`..`CL-DEC-016`), `00-governance/RISK_REGISTER.md` và bổ sung `CLSA_EXPORT_OUTPUT_DIR=` vào `.env.example`.
- **Review Package v1.1:** Bổ sung `17-reviews/P0/P0.1-REWORK-REPORT.md`, cập nhật hồ sơ `17-reviews/P0/` và đóng gói `CLSA-P0-REVIEW-v1.1.zip` (giữ nguyên `CLSA-P0-REVIEW-v1.0.zip`).

### Status
- `P0`: `WAITING_APPROVAL` (bản rework v1.1 chờ Executive Producer & Creative Director review).
- `P1`–`P12`: `NOT_STARTED`.

---

## [0.1.0-p0] — 2026-12-17

### Added (Phase P0 — Foundation)
- Khởi tạo toàn bộ cấu trúc workspace chuẩn `cu-luon-story-audio-studio/` gồm 19 module (`00-governance` đến `17-reviews`, `99-archive`) kèm `README.md` cho từng module và `.gitkeep` cho các thư mục chưa triển khai.
- Tạo bộ file gốc: `AGENTS.md`, `README.md`, `CHANGELOG.md`, `PROJECT_STATUS.yaml`, `.gitignore`, `.env.example`.
- Hoàn thiện bộ 10 tài liệu quản trị trong `00-governance/`: `PROJECT_CHARTER.md`, `ARCHITECTURE.md`, `ROADMAP.md`, `APPROVAL_POLICY.md`, `SOURCE_OF_TRUTH.md`, `NAMING_VERSIONING.md`, `CHANGE_POLICY.md`, `DECISION_LOG.md`, `RISK_REGISTER.md`, `SOURCE_AUDIT.md`.
- Ghi nhận `01-creative-dna/CREATIVE_BASELINE.md` làm baseline đầu vào từ Executive Producer (chưa khóa thành Creative Bible).
- Khởi tạo 6 sổ đăng ký YAML trong `13-registry/`: `characters.yaml` (7 nhân vật baseline ánh xạ 1-1 với `cast.js`), `series.yaml` (`CL-SER-001` và 5 tuyến `CL-ARC-001..005`), cùng 4 registry rỗng hợp lệ (`episodes.yaml`, `voices.yaml`, `music.yaml`, `sfx.yaml`).
- Tạo 2 JSON Schema nền tảng trong `14-schemas/` và biểu mẫu `15-templates/CHANGE_REQUEST_TEMPLATE.md`.
- Xây dựng công cụ kiểm tra tự động `16-tools/validate_workspace.py` (12 kiểm tra kỹ thuật) và công cụ đóng gói kiểm chứng `16-tools/build_review_package.py`.
- Lập hồ sơ nghiệm thu đầy đủ trong `17-reviews/P0/` và đóng gói `CLSA-P0-REVIEW-v1.0.zip`.

### Status
- `P0`: `WAITING_APPROVAL` (đã vượt qua kiểm tra nội bộ 12 Quality Gates, chờ Executive Producer và Creative Director nghiệm thu).
- `P1`–`P12`: `NOT_STARTED`.
