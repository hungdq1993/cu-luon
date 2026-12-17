# P2 QA REPORT — BÁO CÁO KIỂM ĐỊNH 12 CỔNG CHARACTER BIBLE (`P2-QA-01`–`P2-QA-12`)

- **Phase:** `P2 — Character Bible` (`v1.0`)
- **Ngày kiểm định:** `2026-12-17`
- **Minh bạch kiểm định:** Validator kỹ thuật (`validate_workspace.py --phase P2`) chỉ xác minh các tiêu chí cấu trúc, định lượng, quản trị và chống rò rỉ tên nhân vật. **KHÔNG** chấm độ hài bằng công cụ tự động và **KHÔNG** khẳng định con người đã review hay tự công bố tỷ lệ nhận diện thực tế. Mọi tiêu chí cảm thụ/nhận diện người thật đều gắn **`HUMAN_REVIEW_REQUIRED`**.

---

## `P2-QA-01` — Character Identity
- **Tiêu chí:** Giữ nguyên 7 permanent character ID (`CL-CHR-001`..`007`), giữ nguyên `display_name`, `aliases`, `animation_role`, `legacy_downstream_role_aliases`, không tự tạo nhân vật mới, không tự bịa tuổi/nghề chính thức (ghi `PROPOSED` hoặc `UNKNOWN`).
- **Bằng chứng cụ thể:** `13-registry/characters.yaml` giữ nguyên 7 ID khớp 100% `cast.js`, `age: null`, `age_status: "UNKNOWN"`, `occupations: []`; `02-universe/characters/` có đủ 7 hồ sơ + `CHARACTER_OVERVIEW.md`, đánh dấu tường minh `CHARACTER CANON` / `PROPOSED` / `UNKNOWN`.
- **File tham chiếu:** [../../13-registry/characters.yaml](../../13-registry/characters.yaml), [../../02-universe/characters/CHARACTER_OVERVIEW.md](../../02-universe/characters/CHARACTER_OVERVIEW.md)
- **Kết quả:** `PASS`
- **Vấn đề còn tồn tại:** Mô hình A vs Mô hình B của `CL-CHR-007` (Nhân Viên) đang ở trạng thái `PROPOSED` chờ Executive Producer chốt.

## `P2-QA-02` — Character Motivation
- **Tiêu chí:** Mỗi nhân vật có rõ điều muốn, điều sợ, mâu thuẫn nội tại và động cơ đời thường có ví dụ hành vi/hội thoại cụ thể (không liệt kê tính từ chung chung).
- **Bằng chứng cụ thể:** Cả 7 hồ sơ (`CL-CHR-001`..`007`) đều đủ 25 mục (mục 6, 7, 8, 14) gắn ví dụ trực tiếp từ sinh hoạt và các mẫu đã kiểm chứng.
- **File tham chiếu:** `02-universe/characters/CL-CHR-001_cu_luon.md` .. `CL-CHR-007_nhan_vien.md`
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED`
- **Vấn đề còn tồn tại:** Cần Creative Director kiểm định chiều sâu tâm lý từng vai khi đọc thực tế.

## `P2-QA-03` — Character Weakness
- **Tiêu chí:** Không tạo nhân vật một chiều/bất bại hay ngu ngốc tuyệt đối; mỗi nhân vật đều có điểm yếu, cách che giấu, phản ứng khi thắng/thua/nói dối/bất ngờ.
- **Bằng chứng cụ thể:** Mục 9, 10, 12, 13, 15–19 trong cả 7 hồ sơ xác lập rõ điểm yếu + năng lực thật cho từng người (Bố Lé có thể thắng/hòa/thua; Mẹ Lé có thể mua hớ/phán đoán nhầm; Bác Tám có thể sập bẫy; Ông Nội tích trữ quá mức; Bà Hàng Xóm có lúc tốt bụng thật).
- **File tham chiếu:** `02-universe/characters/CL-CHR-001_cu_luon.md` .. `CL-CHR-007_nhan_vien.md`
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED`
- **Vấn đề còn tồn tại:** Cần Human Review xác nhận độ cân bằng giữa điểm yếu và thiện cảm nhân vật.

## `P2-QA-04` — Dialogue Differentiation
- **Tiêu chí:** Mỗi nhân vật có bộ Dialogue DNA riêng (15 thuộc tính), 10 ví dụ thoại đúng vai (`DV-01..10`) và 5 ví dụ sai vai (`SV-01..05`) có giải thích ngắn; có bài `CHARACTER-BLIND-TEST.md` sạch (`21` câu + `7` phản ứng + `5` đoạn thoại ẩn tên) và `CHARACTER-BLIND-ANSWER-KEY.md` riêng.
- **Bằng chứng cụ thể:** `validate_phase_p2()` xác nhận 7/7 hồ sơ đủ `10` đúng vai + `5` sai vai (`70` đúng + `35` sai); `CHARACTER-BLIND-TEST.md` đủ `21/7/5` và `0` rò rỉ tên nhân vật.
- **File tham chiếu:** [CHARACTER-BLIND-TEST.md](CHARACTER-BLIND-TEST.md), [CHARACTER-BLIND-ANSWER-KEY.md](CHARACTER-BLIND-ANSWER-KEY.md)
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED` *(chờ Creative Director tự đọc `CHARACTER-BLIND-TEST.md` trước khi xem đáp án)*
- **Vấn đề còn tồn tại:** Chưa có tỷ lệ nhận diện thực tế từ người đọc độc lập.

## `P2-QA-05` — Relationship Consistency
- **Tiêu chí:** Đủ ma trận 21 cặp (`C(7,2)`) với 10 thuộc tính/cặp; chọn 8 cặp ưu tiên viết 2 đoạn thoại kiểm chứng/cặp (`16` đoạn, `4–8` lượt/đoạn).
- **Bằng chứng cụ thể:** `validate_phase_p2()` xác nhận đủ `21/21` cặp `REL-01`..`REL-21` và `16/16` đoạn `PPD-01A`..`PPD-08B` gắn nhãn `CALIBRATION_SAMPLE`.
- **File tham chiếu:** [../../02-universe/relationships/RELATIONSHIP_MATRIX.md](../../02-universe/relationships/RELATIONSHIP_MATRIX.md), [../../02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md](../../02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md), [RELATIONSHIP-REVIEW.md](RELATIONSHIP-REVIEW.md)
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED`
- **Vấn đề còn tồn tại:** Các quan hệ huyết thống/xưng hô mang nhãn `PROPOSED` (`family_relations_locked: false`) chờ EP xác nhận.

## `P2-QA-06` — Vietnamese Addressing
- **Tiêu chí:** Xưng hô hai chiều bằng tiếng Việt miền Bắc tự nhiên, nhất quán giữa hồ sơ từng nhân vật và ma trận 21 cặp, đúng vai vế tuổi tác và dịch vụ.
- **Bằng chứng cụ thể:** Bảng xưng hô 6 chiều trong mỗi hồ sơ khớp đồng bộ với 21 cặp trong `RELATIONSHIP_MATRIX.md` (Bố Lé–Bác Tám: `cháu–bác`; Bố Lé–Bà Hàng Xóm: `em–chị`; Cu Lươn giữ chữ `ạ` với bề trên; Nhân Viên giữ `Dạ... ạ`).
- **File tham chiếu:** [../../02-universe/relationships/RELATIONSHIP_MATRIX.md](../../02-universe/relationships/RELATIONSHIP_MATRIX.md)
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED`
- **Vấn đề còn tồn tại:** Cần kiểm tra lại cặp xưng hô `Ông Nội ↔ Bác Tám` (`tôi – chú` / `cháu – ông`) xem EP có muốn chỉnh thành ngang vai hơn không.

## `P2-QA-07` — Comedy Potential
- **Tiêu chí:** Mỗi nhân vật có cơ chế gây cười phù hợp & không phù hợp; 16 đoạn thoại cặp ưu tiên thể hiện rõ khả năng đảo ngược vị thế và không biến mọi nhân vật thành cùng một kiểu cà khịa.
- **Bằng chứng cụ thể:** Mục 20–21 trong 7 hồ sơ + bảng phân bố đảo ngược vị thế 8 cặp ưu tiên trong `RELATIONSHIP-REVIEW.md`.
- **File tham chiếu:** [RELATIONSHIP-REVIEW.md](RELATIONSHIP-REVIEW.md), [../../02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md](../../02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md)
- **Kết quả:** `HUMAN_REVIEW_REQUIRED` *(validator kỹ thuật không chấm độ hài)*
- **Vấn đề còn tồn tại:** Đánh giá sức hút hài thực tế thuộc quyền Creative Director và Executive Producer.

## `P2-QA-08` — Character Contrast
- **Tiêu chí:** 8 tình huống x 7 nhân vật = 56 phản ứng ngắn; đúng tuổi/vai, không cùng công thức, không chỉ thay đại từ, không bắt tất cả phải gây cười, có phản ứng bằng hành động; phân tích riêng 4 cặp trọng điểm.
- **Bằng chứng cụ thể:** `validate_phase_p2()` xác nhận đủ `8` tình huống `CT-01`..`CT-08` với đúng `56` phản ứng + bảng đối chiếu 4 cặp (`Cu Lươn–Bố Lé`, `Bố Lé–Bác Tám`, `Bác Tám–Ông Nội`, `Mẹ Lé–Bà Hàng Xóm`).
- **File tham chiếu:** [CHARACTER-CONTRAST-TEST.md](CHARACTER-CONTRAST-TEST.md)
- **Kết quả:** `TECHNICAL_PASS` + `HUMAN_REVIEW_REQUIRED`
- **Vấn đề còn tồn tại:** Cần Human Review xác nhận độ khác biệt giọng điệu khi đọc thành tiếng.

## `P2-QA-09` — Universe Continuity
- **Tiêu chí:** Phân biệt rõ 6 nhãn continuity; xử lý tường minh 3 ví dụ chống suy diễn (Bác Tám thầy lang, Cu Lươn giả vờ toán, Bố Lé thiếu tiền cà phê); quy định thêm/sửa/đổi tên/ngừng sử dụng giữ permanent ID ổn định; lập đủ 10 bối cảnh đối chiếu read-only Animation Studio; ghi nhận 8 điểm backlog CD sau P1.2.
- **Bằng chứng cụ thể:** `CONTINUITY_RULES.md` có đủ 6 nhãn, 3 ví dụ, quy trình vòng đời nhân vật và 8 mục backlog; `LOCATIONS_BIBLE.md` đủ 10 bối cảnh `LOC-01`..`LOC-10` kèm trạng thái xác minh từ `sets_culuon.js`, `set_phong_kham.js`, `set_tap_hoa_noel.js`.
- **File tham chiếu:** [../../02-universe/continuity/CONTINUITY_RULES.md](../../02-universe/continuity/CONTINUITY_RULES.md), [../../02-universe/locations/LOCATIONS_BIBLE.md](../../02-universe/locations/LOCATIONS_BIBLE.md)
- **Kết quả:** `PASS`
- **Vấn đề còn tồn tại:** 5/10 bối cảnh (`Gian bếp`, `Nhà Bác Tám`, `Quán nước`, `Chợ`, và phần lớn `Địa điểm dịch vụ`) chưa có sẵn template ở Animation Studio downstream.

## `P2-QA-10` — Child Character Protection
- **Tiêu chí:** Có chính sách bảo vệ nhân vật trẻ em riêng cho `CL-CHR-001` (4 lằn ranh đỏ tuyệt đối) và toàn bộ hồ sơ/mẫu thoại/tình huống không vi phạm.
- **Bằng chứng cụ thể:** [CHILD_CHARACTER_PROTECTION.md](../../02-universe/continuity/CHILD_CHARACTER_PROTECTION.md) quy định mức `ZERO TOLERANCE`; `CL-CHR-001_cu_luon.md` và `13-registry/characters.yaml` dẫn chiếu trực tiếp; 0 vi phạm trên toàn bộ tài liệu P2.
- **File tham chiếu:** [../../02-universe/continuity/CHILD_CHARACTER_PROTECTION.md](../../02-universe/continuity/CHILD_CHARACTER_PROTECTION.md), [../../02-universe/characters/CL-CHR-001_cu_luon.md](../../02-universe/characters/CL-CHR-001_cu_luon.md)
- **Kết quả:** `PASS`
- **Vấn đề còn tồn tại:** Không có.

## `P2-QA-11` — Animation Role Mapping
- **Tiêu chí:** Giữ nguyên 100% ánh xạ 7 vai tới `cast.js` (`cu_luon`, `bo_lun`, `me_le`, `bac_tam`, `ong_noi`, `hang_xom`, `teller`) và `legacy_downstream_role_aliases` (`bo_le`, `me_ngheo`); không sửa source Animation Studio.
- **Bằng chứng cụ thể:** `07_CHARACTER_IDENTITY_AND_MAPPING` đạt `PASS`; kiểm tra read-only các file trong `~/.gemini/config/skills/vu-tru-cu-luon/` không bị thay đổi.
- **File tham chiếu:** [../../13-registry/characters.yaml](../../13-registry/characters.yaml), [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt)
- **Kết quả:** `PASS`
- **Vấn đề còn tồn tại:** Không có.

## `P2-QA-12` — Governance & Package Integrity
- **Tiêu chí:** `P0 = APPROVED`, `P1 = APPROVED`, `P2 = WAITING_APPROVAL`, `P3..P12 = NOT_STARTED`; không tự duyệt P2, không khóa Character Bible, không chọn Voice ID/gọi ElevenLabs, không sửa `17-reviews/P0/`, `17-reviews/P1/` hay 6 gói ZIP trước; đóng gói duy nhất `CLSA-P2-REVIEW-v1.0.zip` giải nén sạch validation + regression PASS.
- **Bằng chứng cụ thể:** `validate_workspace.py --phase P2` đạt `12/12 GENERAL + 8/8 PHASE(P2) PASS`; `test_validation_regression.py` đạt `12/12 PASS` (xác minh `P3 = NOT_IMPLEMENTED`); SHA-256 toàn bộ 6 gói ZIP trước giữ nguyên 100%.
- **File tham chiếu:** [VALIDATION-RESULTS.txt](VALIDATION-RESULTS.txt), [FILE-MANIFEST.json](FILE-MANIFEST.json), [KNOWN-ISSUES.md](KNOWN-ISSUES.md)
- **Kết quả:** `PASS`
- **Vấn đề còn tồn tại:** Technical debt `TD-01` (từ P0.2) tiếp tục được theo dõi trong `KNOWN-ISSUES.md`.
