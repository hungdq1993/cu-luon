# ARCHITECTURE — CU LUON — STORY & AUDIO STUDIO (CLSA)

- **Document Version:** `1.1` *(cập nhật P0.1)*
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION` + `PROPOSED` (chi tiết kỹ thuật P0/P0.1)

---

## 1. Nguyên tắc kiến trúc tổng thể

CLSA được thiết kế theo mô hình **local-first, file-based, Git-friendly, human-readable, AI-readable** để đảm bảo:
- Dễ kiểm tra, dễ sao lưu, dễ chuyển đổi giữa nhiều AI agent và nhà cung cấp AI khác nhau.
- Không phụ thuộc vào lịch sử chat và không khóa chặt vào một nhà cung cấp AI duy nhất.
- Có khả năng mở rộng lên hàng trăm tập phim với khả năng truy vết nguồn gốc tài sản và khôi phục phiên bản đã duyệt.
- Không overengineering: **không** dùng database, backend, frontend, Docker, microservices hay cloud infrastructure ở giai đoạn hiện tại.

### Công nghệ chuẩn
| Định dạng / Công cụ | Mục đích sử dụng |
| :--- | :--- |
| **Markdown (`.md`)** | Tài liệu quản trị, sáng tạo, nghiệp vụ, báo cáo QA và review |
| **YAML (`.yaml`)** | Trạng thái dự án (`PROJECT_STATUS.yaml`), sổ đăng ký (`13-registry/*.yaml`), cấu hình |
| **JSON / JSON Schema (`.json`)** | Hợp đồng dữ liệu, manifest bàn giao, file manifest checksum |
| **Python 3 (`16-tools/`)** | Công cụ kiểm tra tự động và đóng gói review nhẹ |

### Nguyên tắc Single Source of Truth (SSOT)
Mỗi dữ liệu quan trọng chỉ có **một nguồn chính thức duy nhất** được định nghĩa tại [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md). Các tài liệu khác sử dụng liên kết tham chiếu thay vì sao chép nhiều bản độc lập.

---

## 2. Kiến trúc Script QA (Dành cho P4–P5)

Hệ thống dành sẵn 6 **Script Verification Gates** tách biệt hoàn toàn với Project Phase (`P0`–`P12`) và Episode Production Gate (`EP-G*`):

| Gate ID | Tên cổng kiểm định | Trọng tâm dự kiến |
| :--- | :--- | :--- |
| `SC-G0` | Idea Verification | Kiểm định ý tưởng, mâu thuẫn, tính nguyên bản sơ bộ |
| `SC-G1` | Hook Verification | Kiểm định các phương án mở đầu 0–3s |
| `SC-G2` | Story Structure Verification | Kiểm định mạch tăng cấp, cấu trúc kịch bản |
| `SC-G3` | Dialogue & Ping-Pong Verification | Kiểm định độ tự nhiên tiếng Việt, nhịp đối đáp, đúng vai |
| `SC-G4` | Comedy & Twist Verification | Kiểm định cơ chế hài, misdirection, twist, callback |
| `SC-G5` | Full Script Verification | Kiểm định tổng thể kịch bản trước khi bàn giao sang âm thanh |

### Khả năng cần hỗ trợ ở các Phase sau
- Quản lý nhiều phương án Hook và nhiều phương án Twist song song.
- Kiểm tra tính nhất quán nhân vật (`character consistency`), độ tự nhiên hội thoại và kiểm duyệt tiếng Việt.
- Đánh giá tính nguyên bản (`originality review`), rủi ro tụt retention (`retention risk analysis`), phát hiện lặp mô-típ (`repetition detection`) và kiểm tra callback.
- Lưu lịch sử chỉnh sửa kịch bản (`script revision history`) và ghi nhận đánh giá con người (`human review`).

### Ràng buộc kiểm định bắt buộc
- P0 **chưa** thiết kế rubric chấm điểm chi tiết (thuộc phạm vi P5).
- **Cấm** AI tự chấm điểm cao mà không có bằng chứng cụ thể.
- **Cấm** giả lập dữ liệu retention rồi trình bày như dữ liệu thật.

---

## 3. Kiến trúc Originality & Series Variety 3 Lớp (Dành cho P3–P5)

Kiến trúc chống trùng lặp và đa dạng hóa nội dung được tổ chức thành **3 lớp độc lập**:

| Lớp | Tên lớp | Mục tiêu cốt lõi |
| :-: | :--- | :--- |
| **1** | **Internal Originality** | Ngăn trùng lặp tình huống, cơ chế gây cười, trình tự diễn biến, kiểu kết hoặc punchline giữa các tập trong chính *Vũ Trụ Cu Lươn*. |
| **2** | **External Originality** | Ngăn sao chép trực tiếp hoặc diễn đạt lại punchline, cấu trúc đặc trưng hay lời thoại từ đối thủ/nguồn bên ngoài; giữ nguyên tắc *cùng chủ đề ≠ sao chép*. |
| **3** | **Series Variety** | Đảm bảo độ đa dạng toàn cục của series *Xóm Ai Cũng Khôn*, tránh rơi vào công thức một màu lặp đi lặp lại. |

### 3.1. Nguyên tắc chống công thức cứng (Anti-Formula Guardrails)
- **Không mặc định Bố Lé (`CL-CHR-002`) luôn là người thua.**
- **Không mặc định Cu Lươn (`CL-CHR-001`) luôn là người chốt câu.**
- **Không mặc định mọi tập đều phải lật kèo mất tiền.**

### 3.2. Bộ 22 trường theo dõi chuẩn (14 trường gốc + 8 trường mở rộng P0.1)
**Nhóm A — 14 trường Originality gốc (giữ nguyên):**
1. Nguồn cảm hứng (`inspiration_source`)
2. Từ khóa (`keywords`)
3. Chủ đề (`topic`)
4. Mâu thuẫn (`conflict`)
5. Nhân vật (`character_ids`)
6. Động cơ (`motivations`)
7. Hook (`hook`)
8. Cơ chế gây cười (`comedy_mechanism`)
9. Twist (`twist`)
10. Punchline (`punchline`)
11. Những tập tương tự (`similar_episodes`)
12. Đối thủ đã tham khảo (`referenced_competitors`)
13. Ngày nghiên cứu (`research_date`)
14. Bằng chứng nghiên cứu (`research_evidence`)

**Nhóm B — 8 trường Series Variety & Cấu trúc bổ sung (P0.1):**
15. `story_pattern` — Mô hình diễn biến tổng thể của câu chuyện
16. `conflict_type` — Loại xung đột (sĩ diện, mặc cả, nhờ vả, đấu trí, hiểu nhầm...)
17. `winner_character` — Nhân vật hưởng lợi/thắng thế *(cho phép `null` hoặc danh sách nhiều `CL-CHR-*` khi không có người thắng rõ ràng)*
18. `loser_character` — Nhân vật chịu thiệt/thua thế *(cho phép `null` hoặc danh sách nhiều `CL-CHR-*` khi không có người thua rõ ràng)*
19. `twist_type` — Loại cú lật (phản đòn, hiểu nhầm vỡ lẽ, tự gậy ông đập lưng ông, đồng phạm phản kèo...)
20. `ending_type` — Kiểu kết thúc (mất tiền, hớ sĩ diện, hòa cả làng, đứng hình vô tri, đổi vai...)
21. `character_dynamic` — Quan hệ tương tác gây cười chính (ví dụ `CL-CHR-002 <-> CL-CHR-001`, `CL-CHR-004 <-> CL-CHR-002`...)
22. `punchline_owner` — Nhân vật chốt câu cuối *(cho phép `null` hoặc danh sách nhiều `CL-CHR-*` khi cú chốt là hình thể/tình huống chung)*

### 3.3. Phân tầng mức độ tương đồng (5 cấp) & 8 mẫu lặp cần phát hiện
**5 cấp độ tương đồng:**
1. **Cùng chủ đề** *(được phép — không đồng nghĩa sao chép)*
2. **Cùng tình huống** *(cần khai thác góc nhìn / nhân vật khác)*
3. **Cùng cơ chế gây cười** *(cần đối chiếu tránh lặp mô-típ)*
4. **Cùng chuỗi diễn biến** *(cảnh báo rủi ro trùng cấu trúc)*
5. **Cùng punchline** *(cấm sao chép trực tiếp từ đối thủ; kiểm soát chặt trong nội bộ vũ trụ)*

**8 mẫu lặp / sao chép mà kiến trúc phải hỗ trợ phát hiện (triển khai ở P3–P5):**
1. Lặp cơ chế gây cười (`comedy_mechanism`).
2. Lặp trình tự diễn biến (`story_pattern`).
3. Lặp kiểu kết thúc (`ending_type`).
4. Lặp người thua (`loser_character`).
5. Lặp nhân vật chốt câu (`punchline_owner`).
6. Lặp quan hệ gây cười (`character_dynamic`).
7. Đổi bối cảnh nhưng giữ nguyên câu chuyện (reskinned plot).
8. Sao chép hoặc diễn đạt lại punchline bên ngoài.

> **Giới hạn P0.1:** P0.1 chỉ thiết kế kiến trúc 3 lớp và danh mục trường dữ liệu; **chưa** xây thuật toán chấm điểm và **chưa** khóa ngưỡng số học (thuộc phạm vi P3–P5).

### 3.4. Kết nối Vòng phản hồi Sáng tạo
Mọi điều chỉnh ngược từ dữ liệu khán giả thực tế vào Creative DNA, Story Engine, Script Engine, Script QA và các Studio âm thanh tuân thủ [CREATIVE_FEEDBACK_LOOP.md](CREATIVE_FEEDBACK_LOOP.md).

---

## 4. Kiến trúc Âm thanh (Audio Architecture — Dành cho P6–P9)

- **Nhà cung cấp ưu tiên hiện tại:** ElevenLabs (`PRODUCER_DECISION`).
- **Tính độc lập nhà cung cấp (Provider-Agnostic):** Tách rời hoàn toàn 11 lớp để có thể đổi nhà cung cấp TTS/Audio trong tương lai mà không phá vỡ kịch bản hay registry nhân vật:
  1. Nhân vật (`CL-CHR-*`)
  2. Voice Profile (`CL-VO-*`)
  3. Provider (`elevenlabs`, ...)
  4. Provider Voice ID
  5. Model (`eleven_v3`, ...)
  6. Voice Settings (`stability`, `similarity_boost`, `style`, `speed`, ...)
  7. Emotional Direction (chỉ đạo diễn xuất cảm xúc)
  8. Pronunciation (quy tắc phiên âm tiếng Việt)
  9. Generated Audio (bản sinh thô)
  10. Approved Audio (bản đã duyệt)
  11. Audio Version (phiên bản không ghi đè)

### Danh mục tài sản âm thanh cấp tập phim (12 loại)
Mỗi tập trong `09-episodes/` khi bước vào sản xuất sẽ quản lý đầy đủ:
1. Clean script
2. TTS script
3. Display subtitles
4. Dialogue clips
5. Character stems
6. BGM stems
7. SFX stems
8. Ambience stems
9. Timing metadata
10. Word timestamps
11. Final master
12. QA report

### Ràng buộc P0 về âm thanh
- Mọi thông số kỹ thuật audio rút ra từ `vn-shorts-studio-pro-v1.0.0.zip` hoặc skill `/vu-tru-cu-luon` (như LUFS `-13`/`-14`, BGM `-18..-20 dB`, `F0 <= 112 Hz`) chỉ được ghi nhận là **thông số tham chiếu**, **chưa khóa thành chuẩn CLSA** cho đến khi kiểm chứng tại P6–P9 (xem [SOURCE_AUDIT.md](SOURCE_AUDIT.md)).
- Tại P0: **không** gọi ElevenLabs API, **không** tạo voice/nhạc/SFX, **không** tiêu credit, **không** yêu cầu API key.

---

## 5. Kiến trúc Bàn giao sang Animation Studio (Animation Handoff Boundary)

CLSA là hệ thống **upstream** cung cấp dữ liệu kịch bản + âm thanh + mốc thời gian cho hệ thống animation **downstream** (`/vu-tru-cu-luon`).

### 5.1. Danh mục 20 trường dữ liệu dự kiến cho hợp đồng bàn giao (P9–P11)
| Nhóm | Trường dữ liệu |
| :--- | :--- |
| **Định danh & Phiên bản** | `episode_id`, `script_version`, `character_ids`, `animation_role_mapping`, `dialogue_ids` |
| **Thoại & Diễn xuất** | `speaker`, `emotion`, `delivery_direction`, `spoken_text`, `subtitle_text` |
| **Thời gian & Nhịp** | `start_timestamp`, `end_timestamp`, `pause`, `reaction` |
| **Âm thanh** | `sfx_event`, `music_event`, `audio_reference` |
| **Gợi ý hình ảnh (Cue)** | `action_cue`, `prop_cue`, `scene_cue` |

### 5.2. Đánh giá tương thích với hệ thống `/vu-tru-cu-luon` hiện có
Dựa trên kiểm toán thực tế `vn-shorts-studio-pro-v1.0.0.zip` và các workspace tập downstream (chi tiết tại [SOURCE_AUDIT.md](SOURCE_AUDIT.md)):

| Mức độ tương thích | Hạng mục cụ thể | Ghi chú kỹ thuật |
| :--- | :--- | :--- |
| **Đã xác nhận tương thích (mức khái niệm / mã vai)** | 7 mã `animation_role` trong `cast.js` (`cu_luon`, `bo_lun`, `me_le`, `bac_tam`, `ong_noi`, `hang_xom`, `teller`); 13 mã biểu cảm `expr` (`deadpan`, `strain`, `frown`, `cry`, `angry`, `shock`, `smug`, `laugh`, `scheming`, `awkward`, `sleepy`, `greedy`, `panic`); trường cơ bản `duration`, `fps`, `start`, `end`, `words`. | Xác nhận từ `cast.js` và `character-bible-and-ik.md`; chưa có integration test tự động. |
| **Cần adapter** | Ánh xạ `CL-CHR-*` -> `animation_role` (và xử lý lệch tên cũ `bo_le`, `me_ngheo`); chuẩn hóa chênh lệch schema giữa `META.timeline` + `META.events` (tập Noel xin tiền) với `lines` + `cues` (tập Kẹo hết đát) và `words.json` + `phrases.json` (`timing.py`); tách `spoken_text` vs `subtitle_text`; chuyển đổi `action_cue`, `prop_cue`, `scene_cue`, `pause`, `reaction`, `music_event` sang cấu trúc beat của `story.js`. | Cần xây dựng adapter tường minh trong giai đoạn P9–P10 trước khi chạy Pilot. |
| **Chưa xác minh** | Nạp tự động 100% manifest bàn giao của CLSA vào `main_episode.js` / `story.js` mà không cần sửa tay; độ lệch đồng bộ `SFX event` (`<= 1 frame` ở 30fps) khi render Playwright; khả năng dùng nhiều nhà cung cấp audio khác nhau cho cùng pipeline downstream. | **Không** tuyên bố tương thích hoàn toàn trước khi có integration test thực tế tại P10. |

P0 chỉ mô tả ranh giới và định hướng hợp đồng; chưa khóa schema bàn giao cuối cùng và chưa sửa mã nguồn hệ thống animation. Đường dẫn xuất bàn giao downstream được cấu hình linh hoạt qua biến môi trường (`CLSA_EXPORT_OUTPUT_DIR` trong [../.env.example](../.env.example)), tuyệt đối không hardcode đường dẫn máy cá nhân vào mã nguồn hay chuẩn hệ thống.
