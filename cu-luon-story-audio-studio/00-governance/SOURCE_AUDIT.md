# SOURCE AUDIT — BÁO CÁO KIỂM TOÁN TÀI LIỆU NGUỒN (READ-ONLY)

- **Document Version:** `1.0`
- **Owner Phase:** `P0`
- **Audit Date:** `2026-12-17`
- **Status:** `WAITING_APPROVAL`
- **Phương thức:** Đọc và phân tích tĩnh hoàn toàn (`read-only` bằng `unzip -l` / `unzip -p` / `read_file`). **Không** chạy `install.sh`, **không** cài plugin, **không** thực thi mã nguồn, **không** chỉnh sửa ZIP gốc, **không** sao chép plugin vào workspace CLSA.

---

## 1. Tài liệu nguồn được kiểm toán

| Nguồn | Đường dẫn thực tế | Dung lượng / Mốc thời gian | SHA-256 / Ghi chú |
| :--- | :--- | :--- | :--- |
| **Gói ZIP tham chiếu chính** | `/Users/an_xun_113/Desktop/1. video/vn-shorts-studio-pro-v1.0.0.zip` | `525,695 bytes` (`2026-12-15 23:51`, 94 entries) | `df5abc588cdf985e5e0e8468ec08be4e4ec4078f9aa74d170e5c4731e6720047` |
| **Skill `/vu-tru-cu-luon` cài đặt cục bộ** *(đối chiếu theo yêu cầu người dùng)* | `/Users/an_xun_113/.gemini/config/skills/vu-tru-cu-luon/` | Cập nhật `2026-12-16 03:08–03:16` | Phiên bản mới hơn ZIP v1.0.0 (có thêm `set_tap_hoa_noel.js` và cập nhật audio/subtitle) |
| **Skill `/hai-bua-qa-review` cài đặt cục bộ** | `/Users/an_xun_113/.gemini/config/skills/hai-bua-qa-review/` | Cập nhật `2026-12-16 03:16` | Phiên bản mới hơn ZIP v1.0.0 (`6,181` vs `4,822` bytes) |
| **Schema thực tế từ workspace downstream** *(chỉ đọc tên khóa JSON, không đọc secret)* | `~/cartoon3d-projects/ong-gia-noel-keo-het-dat/web/voice_meta.json` và `~/cartoon3d-projects/xin-tien-nhau-noel/web/voice_meta.json` | `2026-12-16` | Dùng để kiểm chứng cấu trúc `META.timeline` & `META.events` thực tế |

### Danh mục file trọng yếu đã đọc trong `vn-shorts-studio-pro-v1.0.0.zip`
- `vn-shorts-studio-pro/README.md`
- `vn-shorts-studio-pro/plugin.json`
- `vn-shorts-studio-pro/rules/AGENTS.md`
- `vn-shorts-studio-pro/voices.config.example.json`
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/SKILL.md`
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/references/character-bible-and-ik.md`
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/references/cinema-lighting-and-sets.md`
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/references/audio-pacing-and-qa.md`
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/templates/cast.js` (`CAST_SPECS` và hàm export)
- `vn-shorts-studio-pro/skills/vu-tru-cu-luon/templates/main_episode.js`
- `vn-shorts-studio-pro/skills/hai-bua-qa-review/SKILL.md`
- `vn-shorts-studio-pro/skills/hai-bua-qa-review/references/comedy-pacing-voice-rubric.md`
- `vn-shorts-studio-pro/skills/cartoon-qa-review/references/video-audio-and-subtitles-rubric.md`
- `vn-shorts-studio-pro/engine/kit/tools/timing.py`, `mix.py`, `generate_voice.py`, `finish.sh`

---

## 2. Kiểm tra ánh xạ 7 nhân vật với `cast.js`

Kiểm tra trực tiếp đối tượng `CAST_SPECS` trong `vn-shorts-studio-pro/skills/vu-tru-cu-luon/templates/cast.js` (91,052 bytes) và bản cục bộ (134,972 bytes):
- Khóa thực tế trong `CAST_SPECS`: `['cu_luon', 'bo_lun', 'me_le', 'teller', 'bac_tam', 'ong_noi', 'hang_xom']`.

| Character ID | Display Name (Baseline) | Mapping mục tiêu | Khóa trong `cast.js` | Kết quả kiểm tra | Phân loại |
| :--- | :--- | :--- | :--- | :---: | :---: |
| `CL-CHR-001` | Cu Lươn | `cu_luon` | `cu_luon` | KHỚP 100% | `CONFIRMED_SOURCE` |
| `CL-CHR-002` | Bố Lé *(alias: Bố Lùn)* | `bo_lun` | `bo_lun` | KHỚP 100% *(legacy alias `bo_le` ở `voices.config.example.json` được tách riêng sang `legacy_downstream_role_aliases`)* | `CONFIRMED_SOURCE` + `CONFLICT` |
| `CL-CHR-003` | Mẹ Lé | `me_le` | `me_le` | KHỚP 100% *(nhưng có lệch `me_ngheo` ở tập Noel 2)* | `CONFIRMED_SOURCE` + `CONFLICT` |
| `CL-CHR-004` | Bác Tám | `bac_tam` | `bac_tam` | KHỚP 100% | `CONFIRMED_SOURCE` |
| `CL-CHR-005` | Ông Nội | `ong_noi` | `ong_noi` | KHỚP 100% | `CONFIRMED_SOURCE` |
| `CL-CHR-006` | Bà Hàng Xóm | `hang_xom` | `hang_xom` | KHỚP 100% | `CONFIRMED_SOURCE` |
| `CL-CHR-007` | Nhân Viên | `teller` | `teller` | KHỚP 100% | `CONFIRMED_SOURCE` |

### Biểu cảm xác nhận trong `character-bible-and-ik.md` (`CONFIRMED_SOURCE`)
13 biểu cảm: `deadpan`, `strain`, `frown`, `cry`, `angry`, `shock`, `smug`, `laugh`, `scheming`, `awkward`, `sleepy`, `greedy`, `panic`.

### Dữ liệu chưa có nguồn (`UNKNOWN`)
- Tuổi chính xác của từng nhân vật: `UNKNOWN` (không có trong ZIP, không tự bịa).
- Cây phả hệ / quan hệ huyết thống chính thức ngoài vai gọi mặc định: `UNKNOWN` (chờ chốt ở P2).
- Hồ sơ giọng nói chính thức cho đủ 7 nhân vật: `UNKNOWN` (chưa khóa tại P0, thuộc P6).

---

## 3. Bảng tổng hợp thông tin trích xuất & Phân loại nguồn

| Hạng mục | Nội dung trích xuất | Phân loại | Nguồn tham chiếu |
| :--- | :--- | :---: | :--- |
| Định danh CLSA, Series *Xóm Ai Cũng Khôn*, 5 tuyến nội dung `CL-ARC-001..005`, phạm vi 23 hạng mục IN SCOPE | Toàn bộ định hướng cốt lõi do Executive Producer xác lập tại P0. | `PRODUCER_DECISION` | Prompt khởi tạo P0 v1.0 |
| 7 mã vai `cast.js` và 13 biểu cảm `expr` | Đã tồn tại và nhất quán giữa `cast.js` trong ZIP và bản cài cục bộ. | `CONFIRMED_SOURCE` | `vn-shorts-studio-pro/skills/vu-tru-cu-luon/templates/cast.js`, `character-bible-and-ik.md` |
| Quy trình gọi ElevenLabs bằng `curl` trên macOS | Tránh lỗi SSL `urllib.request`; đọc key từ `~/.elevenlabs_api_key` (không thực thi tại P0). | `CONFIRMED_SOURCE` | `vu-tru-cu-luon/references/audio-pacing-and-qa.md`, `engine/kit/tools/generate_voice.py` |
| Quy tắc tách cột Phụ đề hiển thị vs Text gửi TTS | Phiên âm tiếng Anh/số/ký tự đặc biệt (`ATM -> A tê mờ`, `50k -> năm chục nghìn`, ...); tối đa 1 tag cảm xúc `eleven_v3` đầu câu. | `CONFIRMED_SOURCE` *(tham chiếu cho P4/P6)* | `vu-tru-cu-luon/references/audio-pacing-and-qa.md` |
| Thông số audio tham chiếu (LUFS, BGM, SFX, F0, pacing) | Ghi nhận làm **thông số tham chiếu**, chưa khóa thành chuẩn CLSA do có xung đột nội bộ trong ZIP (xem Mục 4). | `CONFIRMED_SOURCE` + `CONFLICT` | `audio-pacing-and-qa.md`, `mix.py`, `finish.sh`, `video-audio-and-subtitles-rubric.md` |
| 6 bộ bối cảnh sẵn có ở downstream | ZIP có 5 bộ (`Bank`, `Dining`, `Bedroom`, `Alley Gate`, `Herbal Clinic`); skill cục bộ có thêm bộ thứ 6 (`set_tap_hoa_noel.js` 2D Toon-Flat). | `CONFIRMED_SOURCE` + `CONFLICT` | `sets_culuon.js`, `set_phong_kham.js`, local `set_tap_hoa_noel.js` |
| Vũ trụ *What If Việt Nam* (`vu-tru-whatif-vn`) | Tồn tại trong ZIP gốc nhưng bị loại trừ hoàn toàn khỏi việc định hình nội dung Cu Lươn. | `DEPRECATED` *(loại trừ cho CLSA)* | `vn-shorts-studio-pro/skills/vu-tru-whatif-vn/`, Prompt Mục 04 |
| Hệ thống `Gate 1..5` của plugin animation | Dùng cho pipeline dựng hình/render downstream; trong nội bộ CLSA được thay thế bằng 3 namespace tách biệt (`P0..P12`, `EP-G*`, `SC-G0..SC-G5`). | `DEPRECATED` *(cho quản trị nội bộ CLSA)* | `vu-tru-cu-luon/SKILL.md`, [APPROVAL_POLICY.md](APPROVAL_POLICY.md) |
| Đề xuất bổ sung JSON Schema cơ bản & script đóng gói review | Bổ sung `14-schemas/*.schema.json` và `16-tools/build_review_package.py` để tự động hóa kiểm tra P0. | `PROPOSED` | [DECISION_LOG.md](DECISION_LOG.md) (`CL-DEC-008`, `CL-DEC-009`) |

---

## 4. Danh sách 9 xung đột & phát hiện quan trọng (`CONFLICT` / `DEPRECATED`)

| Mã | Loại | Mô tả chi tiết xung đột | Bằng chứng nguồn | Ảnh hưởng & Hướng xử lý |
| :--- | :---: | :--- | :--- | :--- |
| **C1** | `CONFLICT` | **Lệch tên khóa nhân vật:** `cast.js` dùng `bo_lun`, `me_le`; nhưng `voices.config.example.json` dùng `bo_le` và chỉ khai báo 4/7 vai (thiếu `ong_noi`, `hang_xom`, `teller`). Tập downstream `xin-tien-nhau-noel` dùng `bo_le` và `me_ngheo`. | `cast.js` vs `voices.config.example.json` vs `~/cartoon3d-projects/xin-tien-nhau-noel/web/voice_meta.json` | CLSA khóa cứng `CL-CHR-001..007` ánh xạ tới 7 khóa `cast.js`; tạo adapter xử lý tên cũ ở P9–P10. |
| **C2** | `CONFLICT` | **Lệch cấu hình ElevenLabs trong ZIP:** `generate_voice.py` mặc định `eleven_multilingual_v2`, `style=0.15`, `speed=1.06` và có fallback voice ID tiếng Anh; trong khi `voices.config.example.json` và `audio-pacing-and-qa.md` yêu cầu `eleven_v3`, `stability=0.50`, `similarity_boost=0.75`, `style=0.45–0.65`. | `engine/kit/tools/generate_voice.py` vs `audio-pacing-and-qa.md` | Chưa dùng `generate_voice.py` làm chuẩn; thiết kế Voice Studio độc lập ở P6. |
| **C3** | `CONFLICT` | **Lệch mức mix BGM/SFX:** `mix.py` đặt BGM ở `-6.02 dB` (50% RMS thoại) và SFX `<= -6.02 dB`, trong khi `audio-pacing-and-qa.md` và `video-audio-and-subtitles-rubric.md` đặt BGM `-18..-20 dB` và SFX `-3..-6 dB`. | `engine/kit/tools/mix.py` vs `audio-pacing-and-qa.md` | Ghi nhận là thông số tham chiếu chưa khóa; chốt chuẩn mix tại P9. |
| **C4** | `CONFLICT` | **Lệch mục tiêu Loudness:** `finish.sh` chuẩn hóa `-14.0 LUFS` (`alimiter=0.891`), trong khi `audio-pacing-and-qa.md` và `cartoon-qa-review` đặt mục tiêu `-13.0 LUFS` (dải `-15.0` đến `-11.5 LUFS`, True Peak `<= -0.5 dBTP`). | `engine/kit/tools/finish.sh` vs `video-audio-and-subtitles-rubric.md` | Ghi nhận là tham chiếu; kiểm chứng và chốt chuẩn loudness tại P9. |
| **C5** | `CONFLICT` | **Lệch đường dẫn bàn giao video:** `vn-shorts-studio-pro/rules/AGENTS.md` dùng `$HOME/Desktop/Shorts_Studio_Output/<Ten_Du_An>/`, còn skill cục bộ dùng `/Users/an_xun_113/Desktop/1. video/<Ten_Du_An>/`. | `rules/AGENTS.md` vs local `vu-tru-cu-luon/SKILL.md` | Không ảnh hưởng cấu trúc nội bộ CLSA; cần xác nhận quy ước bàn giao downstream trước P10. |
| **C6** | `CONFLICT` | **Lệch phiên bản giữa ZIP v1.0.0 (15/12) và skill `/vu-tru-cu-luon` cục bộ (16/12):** Bản cục bộ bổ sung bộ bối cảnh 2D Toon-Flat thứ 6 (`set_tap_hoa_noel.js`), đổi vùng phụ đề (`y ≈ 1410` thay vì `1525–1560`), tăng từ 5 lên 7 luật phụ đề, thêm 4 quy tắc Auto-QA sóng âm `eleven_v3`, thêm quy tắc Ping-Pong 80/20 và ghi tên/ID voice tham chiếu mới (*Ninh Đôn*, *Tung Dang* thay cho *Nguyen Sang*, *Ngoc Ngan*). | ZIP `vu-tru-cu-luon/` (15/12) vs local `~/.gemini/config/skills/vu-tru-cu-luon/` (16/12) | **Không** sao chép Voice ID thật từ skill cục bộ vào CLSA ở P0; đưa câu hỏi chọn baseline tham chiếu lên `OPEN-QUESTIONS.md`. |
| **C7** | `CONFLICT` | **`META.timeline` & `META.events` chưa chuẩn hóa thành một schema duy nhất:** Trong ZIP, 2 biến này chỉ xuất hiện trong file Markdown (`SKILL.md`, `audio-pacing-and-qa.md`), còn `timing.py`/`generate_voice.py` xuất `words.json` + `phrases.json`, và `example/stubbs/audio.py` chỉ đọc `META["duration"]`. Ở downstream thực tế, tập Noel 1 dùng `lines` + `cues`, tập Noel 2 dùng `timeline` + `events`. | ZIP `audio-pacing-and-qa.md`, `timing.py`, `stubbs/audio.py` vs 2 file `voice_meta.json` downstream | Đánh dấu "Cần adapter" và "Chưa xác minh" trong [ARCHITECTURE.md](ARCHITECTURE.md); lập hợp đồng JSON Schema và chạy integration test tại P9–P10. |
| **C8** | `DEPRECATED` | **Loại trừ vũ trụ What If Việt Nam (`vu-tru-whatif-vn`):** Nằm chung trong ZIP nhưng không được phép ảnh hưởng đến định hướng sáng tạo của Cu Lươn. | `vn-shorts-studio-pro/skills/vu-tru-whatif-vn/` | Không trích xuất, không tham chiếu vào Creative DNA hay Character Bible. |
| **C9** | `DEPRECATED` | **Chồng lấn tên `Gate 1..5`:** Plugin cũ gom nhân vật, bối cảnh, audio, preview 10s, render full vào chung 5 Gate. | `vn-shorts-studio-pro/skills/vu-tru-cu-luon/SKILL.md` | CLSA tách thành `P0..P12`, `EP-G*`, `SC-G0..SC-G5` theo [APPROVAL_POLICY.md](APPROVAL_POLICY.md). |
