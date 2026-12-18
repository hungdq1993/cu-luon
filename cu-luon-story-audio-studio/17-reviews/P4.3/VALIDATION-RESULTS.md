# VALIDATION RESULTS — KẾT QUẢ KIỂM ĐỊNH KỸ THUẬT P4.3

- **Trạng thái nghiệm thu:** `WAITING_PRODUCER_REVIEW` *(chỉ kiểm định kỹ thuật/timing/độ sạch Blind Test; không dùng script chấm độ hài hay độ duyên)*.
- **Nhánh Git:** `beta` | **Baseline:** `70427af`.

---

## 1. STEP 0 — Bản vá `16-tools/hook_timing_calculator.py` (`--run-self-tests`)

Lệnh thực thi: `python3 cu-luon-story-audio-studio/16-tools/hook_timing_calculator.py --run-self-tests` -> **`8/8 PASS` (`EXIT 0`)**.

| Mã test | Nội dung kiểm định | Kết quả |
| :-: | :--- | :-: |
| `ST01_VALID_5S_DASH_VARIANTS` | Hook `5.0s` hợp lệ dùng cả en-dash `–` và ASCII hyphen `-` | `PASS` (`exit=0`) |
| `ST02_BUG1_6S_HOOK_MUST_FAIL` | **Bug #1:** Hook dài `6.0s` vượt giới hạn `5.0s` (`EXCEEDS_MAX_DURATION`) | `PASS` (`exit=1`) |
| `ST03_BUG2_BAD_SEPARATOR_MUST_FAIL` | **Bug #2:** Timestamp sai dấu phân cách `~` không bỏ qua âm thầm (`MALFORMED_TURN_LINE`) | `PASS` (`exit=1`) |
| `ST04_BUG3_DUPLICATE_ID_MUST_FAIL` | **Bug #3:** Trùng Hook ID `H2-01` (`DUPLICATE_ID`) | `PASS` (`exit=1`) |
| `ST05_START_GE_END_MUST_FAIL` | Kiểm tra `start >= end` (`INVALID_TIME_RANGE`) | `PASS` (`exit=1`) |
| `ST06_REVERSED_TIMELINE_MUST_FAIL` | Kiểm tra timeline đảo thứ tự / chồng chéo (`REVERSED_OR_OVERLAPPING_TIMELINE`) | `PASS` (`exit=1`) |
| `ST07_MISSING_ID_AND_DYNAMIC_COUNT` | Kiểm tra thiếu ID liên tiếp (`MISSING_ID`), lệch số lượng (`COUNT_MISMATCH`) và đếm động `(2)` không hardcode `(7)` | `PASS` (`exit=1`) |
| `ST08_DIALOGUE_10_18S_BOUNDS` | Chế độ Dialogue Lab `10.0–18.0s` (không hardcode `5.0s`): `14.5s` PASS, `8.5s` & `19.2s` FAIL | `PASS` (`ok=0, short=1, long=1`) |

---

## 2. Kiểm định Hook gốc P4.2.1 & Dialogue Lab P4.3

- **P4.2.1 (`--mode hooks`, giới hạn `5.0s`, giữ nguyên 7 hook gốc):**
  - `Old P4.2 hooks (18): exceeds_total=12/18, any_turn_overflow=17/18, parse_errors=0`
  - `New P4.2.1 hooks (7): overflow=0/7, errors=0` (`6/7 PASS`, `1/7 NEEDS_VOICE_VERIFICATION`) -> **`EXIT 0`**.
- **P4.3 (`--mode dialogue`, khung `10.0–18.0s`, tốc độ dự toán `3.4 tiếng/giây`):**
  - `P4.3 dialogues (10): overflow=0/10, errors=0` (`5/10 PASS`, `5/10 NEEDS_VOICE_VERIFICATION`, thời lượng `10.9s–17.5s`) -> **`EXIT 0`**.
  - Đối chiếu parity 100% tên nhân vật và lời thoại giữa [DIALOGUE-INTERNAL-EVALUATION.md](DIALOGUE-INTERNAL-EVALUATION.md) và [PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md): **`0` sai lệch**.
  - Chi tiết từng lượt thoại xem tại [DIALOGUE-TIMING-AUDIT.md](DIALOGUE-TIMING-AUDIT.md).

---

## 3. Kiểm định độ sạch Blind Test & Không tự khen

- **[PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md):** `0` rò rỉ điểm số, `0` mã `PP01`–`PP08`, `0` nhãn `A/B`, `0` `CL-IDEA-`, `0` giải thích trò đùa, `0` timestamp; **`0` cặp cùng tình huống đứng liền nhau** (khoảng cách tối thiểu 4 vị trí).
- **[CHARACTER-VOICE-BLIND-TEST.md](CHARACTER-VOICE-BLIND-TEST.md):** `0` chuỗi tên nhân vật (`Cu Lươn`, `Bố Lé`, `Mẹ Lé`, `Ông Nội`, `Bác Tám`, `Bà Hàng Xóm`, `Nhân Viên`), `0` `CL-CHR-`, `0` `PPB-`, `0` đáp án.
- **Toàn bộ 7 tài liệu trong `17-reviews/P4.3/`:** `0` cụm từ tự khen / overclaim bị cấm.

---

## 4. Kiểm định hồi quy Workspace & Scope Lock

- `python3 cu-luon-story-audio-studio/16-tools/validate_workspace.py --phase P3`: **`12/12 GENERAL + 10/10 PHASE(P3) PASS`** (`EXIT 0`).
- `python3 cu-luon-story-audio-studio/16-tools/story_engine_checks.py`: **`41/41 PASS`** (`60` cards, `1.770` cặp thật, `EXIT 0`).
- `python3 cu-luon-story-audio-studio/16-tools/test_validation_regression.py`: **`21/21 PASS`** (`EXIT 0`).
- **Scope Lock xác nhận:**
  - `03-story-engine/ideas/IDEA_CARDS_30.yaml` và `IDEA_CARDS_P3_1.yaml`: **UNTOUCHED**.
  - `17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md`, `17-reviews/P4.2/`, `17-reviews/P4.1/`, `17-reviews/P4.1.1/`, `01-creative-dna/`, `04-script-studio/`, `PROJECT_STATUS.yaml`: **UNTOUCHED**.
  - Không tạo ZIP, không tạo PR, không merge `main`, không triển khai P4.4/voice/SFX/music/animation.
