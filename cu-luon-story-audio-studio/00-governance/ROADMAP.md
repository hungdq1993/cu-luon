# ROADMAP — CU LUON — STORY & AUDIO STUDIO (P0–P12)

- **Document Version:** `1.1` *(cập nhật P0.1)*
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Ghi chú phạm vi:** P0 **chỉ thiết kế roadmap** tổng thể. Không triển khai nội dung chuyên môn của P1–P12 tại P0. Mọi chuyển Phase bắt buộc có phê duyệt của Executive Producer theo [APPROVAL_POLICY.md](APPROVAL_POLICY.md).

---

## P0 — Foundation (Kiến trúc và quy trình vận hành)
- **Objective:** Khởi tạo cấu trúc workspace, hệ thống governance, nguồn dữ liệu chuẩn, source audit, baseline sáng tạo/vũ trụ, công cụ kiểm tra tự động và gói review P0.
- **Prerequisites:** Yêu cầu khởi tạo dự án từ Executive Producer và tài liệu tham chiếu `vn-shorts-studio-pro-v1.0.0.zip`.
- **Inputs:** Đặc tả khởi tạo P0 v1.0; `vn-shorts-studio-pro-v1.0.0.zip` (read-only); skill `/vu-tru-cu-luon` (read-only đối chiếu).
- **Deliverables:** Cấu trúc workspace `cu-luon-story-audio-studio/`, 6 file gốc, 11 tài liệu `00-governance/` (gồm `CREATIVE_FEEDBACK_LOOP.md`), `CREATIVE_BASELINE.md`, `12-analytics/historical-baseline/` (3 tài liệu dữ liệu lịch sử), 19 module `README.md`, 6 file `13-registry/*.yaml` (chuẩn hóa 4 lớp cho `CL-CHR-002`), JSON schemas nền tảng, công cụ phase-aware `16-tools/{validate_workspace.py, build_review_package.py, test_validation_regression.py}`, hồ sơ `17-reviews/P0/` (gồm `P0.1-REWORK-REPORT.md` & `REGRESSION-TEST-RESULTS.md`) và gói `CLSA-P0-REVIEW-v1.1.zip`.
- **Acceptance Criteria:** Toàn bộ 12 Quality Gates `P0-QA-01`..`P0-QA-12` đạt `PASS`, `validate_workspace.py` trả về exit code `0` (cả kiểm tra chung và kiểm tra riêng P0), 7/7 regression test (`T01`–`T07`) đạt `PASS`, không có lỗi Critical/Major và không ghi đè bản `v1.0`.
- **QA Requirements:** Tự kiểm định đầy đủ `P0-QA-01`..`P0-QA-12`, kiểm tra giải nén ZIP sạch, đối chiếu SHA-256 manifest.
- **Dependencies:** Không có (Phase khởi đầu).
- **Approval Checkpoint:** Executive Producer phê duyệt sau khi Creative Director review `CLSA-P0-REVIEW-v1.0.zip`.
- **Stop Condition:** Dừng ngay tại trạng thái `P0 = WAITING_APPROVAL`, `P1 = NOT_STARTED`. Không triển khai P1 trước khi có quyết định phê duyệt.

---

## P1 — Creative DNA (Bản sắc kênh, phong cách hài, văn phong, nguyên tắc sáng tạo)
- **Objective:** Phát triển `CREATIVE_BASELINE.md` thành bộ Creative DNA đầy đủ làm kim chỉ nam nội dung cho Vũ Trụ Cu Lươn.
- **Prerequisites:** `P0 = APPROVED` và Executive Producer chốt các câu hỏi mở về định hướng trong `OPEN-QUESTIONS.md`.
- **Inputs:** `01-creative-dna/CREATIVE_BASELINE.md`, `00-governance/PROJECT_CHARTER.md`, `00-governance/SOURCE_AUDIT.md`, `12-analytics/historical-baseline/BASELINE-COMPARISON.md` *(nguồn tham khảo lịch sử có kiểm soát, không khóa công thức cố định)*.
- **Deliverables:** Tài liệu Creative Bible hoàn chỉnh trong `01-creative-dna/` (bản sắc kênh, trụ cột hài, giọng văn miền Bắc, ranh giới ngôn ngữ, định dạng chuẩn Shorts, checklist anti-slop).
- **Acceptance Criteria:** Rõ ràng, có ví dụ minh họa đạt/không đạt, không mâu thuẫn với `PROJECT_CHARTER.md`, không tự khẳng định kết quả thị trường chưa kiểm chứng.
- **QA Requirements:** Kiểm tra tuân thủ giới hạn ngôn ngữ, nhất quán thương hiệu và liên kết SSOT.
- **Dependencies:** `P0`.
- **Approval Checkpoint:** Executive Producer duyệt và khóa Creative DNA v1.0.
- **Stop Condition:** Dừng tại `P1 = WAITING_APPROVAL`; không phát triển Character Bible chi tiết khi P1 chưa duyệt.

---

## P2 — Character Bible (Tính cách, tâm lý, quan hệ, cách nói, động cơ, giới hạn nhân vật)
- **Objective:** Xây dựng hồ sơ nhân vật chi tiết và bản đồ quan hệ cho 7 nhân vật lõi (`CL-CHR-001`..`CL-CHR-007`) cùng hệ thống bối cảnh câu chuyện.
- **Prerequisites:** `P1 = APPROVED`.
- **Inputs:** `01-creative-dna/`, `13-registry/characters.yaml`, `00-governance/SOURCE_AUDIT.md`.
- **Deliverables:** Hồ sơ chi tiết từng nhân vật trong `02-universe/characters/`, sơ đồ quan hệ trong `02-universe/relationships/`, tài liệu bối cảnh trong `02-universe/locations/`, quy tắc continuity trong `02-universe/continuity/`.
- **Acceptance Criteria:** Giữ ổn định `Character ID` và `animation_role`, phân biệt rõ đặc điểm từng vai, không mâu thuẫn tính cách, ghi rõ thông tin chưa khóa nếu còn mở.
- **QA Requirements:** Kiểm tra độ tương phản tính cách, kiểm tra mapping `cast.js`, kiểm tra quy tắc bảo vệ nhân vật trẻ em.
- **Dependencies:** `P0`, `P1`.
- **Approval Checkpoint:** Executive Producer duyệt Character Bible v1.0 trước khi khóa.
- **Stop Condition:** Dừng tại `P2 = WAITING_APPROVAL`; không tự tạo nhân vật mới ngoài phê duyệt.

---

## P3 — Story Engine (Nghiên cứu chủ đề, tìm key, bắt trend, quản lý ý tưởng và chống trùng)
- **Objective:** Thiết lập quy trình nghiên cứu chủ đề đời sống Việt Nam, theo dõi trend có chọn lọc, quản lý kho ý tưởng và hệ thống kiểm tra tính nguyên bản.
- **Prerequisites:** `P1 = APPROVED`, `P2 = APPROVED`.
- **Inputs:** `01-creative-dna/`, `02-universe/`, `13-registry/series.yaml`, kiến trúc Originality & Series Variety 3 lớp trong `00-governance/ARCHITECTURE.md`, `12-analytics/historical-baseline/` *(tham khảo)*.
- **Deliverables:** Quy trình nghiên cứu trong `03-story-engine/research/`, biểu mẫu trend (`trends/`), kho ý tưởng chuẩn hóa (`ideas/`), quy chuẩn 3 lớp Internal Originality / External Originality / Series Variety (`originality/`).
- **Acceptance Criteria:** Hỗ trợ đủ 22 trường theo dõi (14 trường gốc + 8 trường Series Variety), cho phép `null`/đa nhân vật cho `winner_character`/`loser_character`/`punchline_owner`, phân biệt 5 mức độ tương đồng và theo dõi chống công thức cứng ngay từ bước chọn ý tưởng.
- **QA Requirements:** Kiểm thử quy trình đánh giá 3 lớp (Internal Originality, External Originality, Series Variety) trên ít nhất 3 ý tưởng mẫu (không viết kịch bản hoàn chỉnh).
- **Dependencies:** `P1`, `P2`.
- **Approval Checkpoint:** Executive Producer duyệt Story Engine v1.0.
- **Stop Condition:** Dừng tại `P3 = WAITING_APPROVAL`.

---

## P4 — Script Engine (Cấu trúc Hook, escalation, ping-pong, misdirection, twist)
- **Objective:** Xây dựng bộ khung và kỹ thuật viết kịch bản Shorts hài bựa (15–30s chuẩn mục tiêu, mở rộng linh hoạt khi cần).
- **Prerequisites:** `P2 = APPROVED`, `P3 = APPROVED`.
- **Inputs:** `01-creative-dna/`, `02-universe/`, `03-story-engine/`, tham chiếu nhịp Ping-Pong trong `SOURCE_AUDIT.md`, `12-analytics/historical-baseline/` *(tham khảo, không biến Bựa Bank thành công thức cứng)*.
- **Deliverables:** Quy tắc viết trong `04-script-studio/rules/`, cấu trúc truyện đa dạng `story_pattern`/`twist_type`/`ending_type` (`structures/`), chuẩn thoại & ping-pong (`dialogue/`), mẫu Hook (`hooks/`), mẫu Twist & Callback (`twists/`).
- **Acceptance Criteria:** Có định dạng tách bạch Clean Script, TTS Script, Display Subtitles và Action/Prop/Scene Cues phục vụ handoff; hỗ trợ đa dạng hóa `character_dynamic`, `winner_character`, `loser_character`, `punchline_owner` (không mặc định Bố Lé luôn thua hay Cu Lươn luôn chốt câu).
- **QA Requirements:** Kiểm tra sự khớp nối với 20 trường Animation Handoff và giới hạn ngôn ngữ P1.
- **Dependencies:** `P1`, `P2`, `P3`.
- **Approval Checkpoint:** Executive Producer duyệt Script Engine v1.0.
- **Stop Condition:** Dừng tại `P4 = WAITING_APPROVAL`.

---

## P5 — Script QA (Hệ thống kiểm định kịch bản, phản biện, chống AI slop, originality)
- **Objective:** Triển khai đầy đủ 6 Script Verification Gates (`SC-G0`..`SC-G5`), bộ rubric kiểm định dựa trên bằng chứng và checklist chống AI slop.
- **Prerequisites:** `P4 = APPROVED`.
- **Inputs:** `04-script-studio/`, `03-story-engine/originality/`, kiến trúc Script QA & Originality 3 lớp trong `00-governance/ARCHITECTURE.md`, `12-analytics/historical-baseline/` *(tham khảo)*.
- **Deliverables:** Bộ tiêu chuẩn & checklist `SC-G0`..`SC-G5` trong `04-script-studio/verification/` và `10-quality-assurance/`, tích hợp kiểm định đầy đủ 3 lớp Internal Originality, External Originality và Series Variety (phát hiện đủ 8 mẫu lặp/sao chép).
- **Acceptance Criteria:** Mọi điểm chấm phải gắn bằng chứng cụ thể; có quy trình phản biện và kiểm duyệt con người; không giả lập số liệu retention.
- **QA Requirements:** Chạy thử nghiệm kiểm định phản biện trên kịch bản mẫu để kiểm chứng khả năng bắt lỗi thật.
- **Dependencies:** `P3`, `P4`.
- **Approval Checkpoint:** Executive Producer duyệt Script QA v1.0.
- **Stop Condition:** Dừng tại `P5 = WAITING_APPROVAL`.

---

## P6 — Voice Studio (Casting, voice profile, emotional range, phát âm tiếng Việt, continuity)
- **Objective:** Chuẩn hóa hồ sơ giọng nói, quy trình casting trên ElevenLabs (và tách lớp provider-agnostic), bộ quy tắc phát âm tiếng Việt và chỉ đạo cảm xúc.
- **Prerequisites:** `P2 = APPROVED`, `P4 = APPROVED`, ngân sách thử nghiệm voice được Executive Producer phê duyệt.
- **Inputs:** `02-universe/characters/`, `13-registry/characters.yaml`, `00-governance/SOURCE_AUDIT.md`.
- **Deliverables:** Quy trình casting (`05-voice-studio/casting/`), voice profiles (`profiles/`), từ điển phiên âm tiếng Việt (`pronunciation/`), chuẩn tag cảm xúc (`emotions/`), cập nhật `13-registry/voices.yaml`.
- **Acceptance Criteria:** Voice ID thật được kiểm chứng bằng mẫu nghe thực tế; tách bạch nhân vật với provider; bảo mật API key tuyệt đối.
- **QA Requirements:** Kiểm tra phát âm, độ ổn định cao độ `F0`, không nuốt chữ, lưu bằng chứng nghe duyệt của Executive Producer.
- **Dependencies:** `P2`, `P4`.
- **Approval Checkpoint:** Executive Producer nghe duyệt và phê duyệt từng Voice Profile trước khi khóa.
- **Stop Condition:** Dừng tại `P6 = WAITING_APPROVAL`; không tự khóa voice khi chưa có phê duyệt.

---

## P7 — Music Studio (Nhạc nhận diện, nhạc nền, motif, nhạc chuyển trạng thái)
- **Objective:** Xây dựng bản sắc âm nhạc cho Vũ Trụ Cu Lươn, thư viện BGM/motif và quy trình quản lý bản quyền.
- **Prerequisites:** `P1 = APPROVED`.
- **Inputs:** `01-creative-dna/`, tham chiếu BGM hard-cut trong `SOURCE_AUDIT.md`.
- **Deliverables:** Tài liệu bản sắc âm nhạc (`06-music-studio/identity/`), định hướng motif/theme (`themes/`), quản lý thư viện & license (`library/`, `licenses/`), cập nhật `13-registry/music.yaml`.
- **Acceptance Criteria:** Mọi track có đầy đủ metadata nguồn gốc, quyền sử dụng, điểm cắt hard-cut và trạng thái duyệt.
- **QA Requirements:** Kiểm tra hợp lệ license thương mại cho YouTube Shorts, kiểm tra ID duy nhất trong `13-registry/music.yaml`.
- **Dependencies:** `P1`.
- **Approval Checkpoint:** Executive Producer phê duyệt Music Identity và danh mục bản quyền.
- **Stop Condition:** Dừng tại `P7 = WAITING_APPROVAL`.

---

## P8 — SFX Studio (Thư viện hiệu ứng âm thanh và quy tắc sử dụng)
- **Objective:** Xây dựng danh mục và quy tắc dùng SFX hài, foley, ambience, reaction, transition kèm kiểm soát bản quyền.
- **Prerequisites:** `P1 = APPROVED`.
- **Inputs:** `01-creative-dna/`, tham chiếu SFX trong `SOURCE_AUDIT.md`.
- **Deliverables:** Phân loại SFX trong `07-sfx-studio/`, quy tắc sử dụng không lạm dụng, hồ sơ bản quyền (`licenses/`), cập nhật `13-registry/sfx.yaml`.
- **Acceptance Criteria:** Mỗi SFX có ID chuẩn `CL-SFX-*`, nguồn gốc, quyền sử dụng và hướng dẫn mức âm lượng mục tiêu.
- **QA Requirements:** Kiểm tra đầy đủ license, chống trùng ID, kiểm tra tính đồng nhất với phong cách hài.
- **Dependencies:** `P1`.
- **Approval Checkpoint:** Executive Producer phê duyệt SFX Studio v1.0.
- **Stop Condition:** Dừng tại `P8 = WAITING_APPROVAL`.

---

## P9 — Audio Mastering (Timeline, sync, mixing, loudness, dynamic range và kiểm duyệt âm thanh)
- **Objective:** Chốt chuẩn kỹ thuật timing, mixing, mastering, kiểm soát loudness/peak và đặc tả hợp đồng bàn giao sang Animation Studio.
- **Prerequisites:** `P6 = APPROVED`, `P7 = APPROVED`, `P8 = APPROVED`.
- **Inputs:** `05-voice-studio/`, `06-music-studio/`, `07-sfx-studio/`, các xung đột kỹ thuật audio đã ghi nhận trong `SOURCE_AUDIT.md`.
- **Deliverables:** Quy chuẩn timing/mixing/mastering (`08-audio-production/`), JSON Schema hợp đồng bàn giao chính thức (`11-handoff/contracts/`, `14-schemas/`), bộ tiêu chuẩn QA âm thanh (`10-quality-assurance/`).
- **Acceptance Criteria:** Giải quyết dứt điểm xung đột LUFS (`-13` vs `-14`), mức BGM (`-6 dB` vs `-18..-20 dB`) và schema `META.timeline`/`META.events` bằng adapter tường minh.
- **QA Requirements:** Kiểm chứng bằng bài test kỹ thuật (LUFS, True Peak, silence check, timestamp alignment, schema validation).
- **Dependencies:** `P6`, `P7`, `P8`.
- **Approval Checkpoint:** Executive Producer phê duyệt chuẩn Audio Mastering & Handoff Contract v1.0.
- **Stop Condition:** Dừng tại `P9 = WAITING_APPROVAL`.

---

## P10 — Pilot Episode (Sản xuất hoàn chỉnh kịch bản và audio cho một tập thử nghiệm)
- **Objective:** Chạy trọn vẹn quy trình từ ý tưởng -> kịch bản (`SC-G0`..`SC-G5`) -> audio master -> gói bàn giao animation (`11-handoff/packages/`) cho 1 tập thử nghiệm (`CL-EP-0001`).
- **Prerequisites:** `P5 = APPROVED`, `P9 = APPROVED`.
- **Inputs:** Toàn bộ hệ thống P1–P9 đã được phê duyệt.
- **Deliverables:** Hồ sơ tập `CL-EP-0001` đầy đủ 12 tài sản âm thanh, báo cáo QA kịch bản & âm thanh, gói handoff manifest và kết quả integration test với hệ thống animation downstream.
- **Acceptance Criteria:** Vượt qua đầy đủ `SC-G0`..`SC-G5`, QA âm thanh, và kiểm chứng đọc dữ liệu bàn giao thành công ở downstream.
- **QA Requirements:** Kiểm duyệt kép kịch bản + kỹ thuật âm thanh + integration test bàn giao animation.
- **Dependencies:** `P5`, `P9`.
- **Approval Checkpoint:** Executive Producer phê duyệt tập Pilot và kết quả kiểm chứng end-to-end.
- **Stop Condition:** Dừng tại `P10 = WAITING_APPROVAL`; rút kinh nghiệm trước khi nhân rộng.

---

## P11 — Production System (Chuẩn hóa workflow sản xuất nhiều tập)
- **Objective:** Chuẩn hóa quy trình vận hành hàng loạt, tối ưu thời gian, quản lý hàng đợi nhiều tập và kiểm soát hồi quy (regression).
- **Prerequisites:** `P10 = APPROVED`.
- **Inputs:** Bài học thực tế từ Pilot `CL-EP-0001`, quy trình `EP-G*`.
- **Deliverables:** SOP sản xuất đa tập, checklist `EP-G*`, quy trình regression trong `10-quality-assurance/regression/`, công cụ hỗ trợ tự động nhẹ trong `16-tools/`.
- **Acceptance Criteria:** Có thể vận hành song song nhiều tập trong `09-episodes/` mà vẫn giữ 100% truy vết và chất lượng.
- **QA Requirements:** Diễn tập quy trình trên batch 2–3 tập không phá vỡ registry hay versioning.
- **Dependencies:** `P10`.
- **Approval Checkpoint:** Executive Producer phê duyệt Production System v1.0.
- **Stop Condition:** Dừng tại `P11 = WAITING_APPROVAL`.

---

## P12 — Analytics (Thu thập dữ liệu thực tế và cải tiến liên tục)
- **Objective:** Thu thập dữ liệu hiệu suất thật từ YouTube Shorts sau phát hành, phân tích retention/hook/twist và đề xuất cải tiến ngược về Story/Script/Audio.
- **Prerequisites:** `P10` hoặc `P11` có dữ liệu phát hành thực tế từ Executive Producer.
- **Inputs:** Dữ liệu thực tế từ YouTube Studio (retention curve, viewed vs swiped away, rewatch, comments), `12-analytics/historical-baseline/`, hồ sơ các tập trong `09-episodes/completed/`, quy trình [CREATIVE_FEEDBACK_LOOP.md](CREATIVE_FEEDBACK_LOOP.md).
- **Deliverables:** Kế hoạch thử nghiệm (`12-analytics/experiments/`), báo cáo dữ liệu thật (`performance/`), rút ra insight đủ 8 trường (`Observation` đến `Version history`) và Change Request cải tiến (`insights/`).
- **Acceptance Criteria:** 100% số liệu dựa trên dữ liệu thực tế, tuyệt đối không bịa/giả lập chỉ số; mọi thay đổi vào Creative DNA hoặc tài sản `LOCKED` tuân thủ [CREATIVE_FEEDBACK_LOOP.md](CREATIVE_FEEDBACK_LOOP.md) và [CHANGE_POLICY.md](CHANGE_POLICY.md).
- **QA Requirements:** Đối chiếu nguồn dữ liệu gốc, kiểm chứng không có suy diễn thiếu căn cứ.
- **Dependencies:** `P10`, `P11`.
- **Approval Checkpoint:** Executive Producer phê duyệt báo cáo insight và các Change Request phát sinh.
- **Stop Condition:** Vòng lặp liên tục theo từng chu kỳ báo cáo do Executive Producer quyết định.
