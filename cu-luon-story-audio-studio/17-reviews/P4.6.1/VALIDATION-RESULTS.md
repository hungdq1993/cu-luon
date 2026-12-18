# VALIDATION RESULTS — KẾT QUẢ KIỂM ĐỊNH KỸ THUẬT P4.6.1

- **Trạng thái nghiệm thu:** `WAITING_PRODUCER_REVIEW` *(chỉ kiểm định kỹ thuật, độ nhạy timing 3 tốc độ, lịch sử ý tưởng và độ sạch Blind Test; không dùng Python chấm độ hài hay tự duyệt P4/production)*.
- **Nhánh Git:** `beta` | **Baseline:** `1bcaec7`.

---

## 1. Kiểm định Timing Tool & Độ nhạy 3 tốc độ (`16-tools/hook_timing_calculator.py`)

- `--run-self-tests`: **`9/9 PASS`** (`ST01`–`ST09`, `EXIT 0`).
- `--mode hooks`: **`7/7` P4.2.1** (`0/7` overflow, `EXIT 0`).
- `--mode dialogue`: **`10/10` P4.3** (`0/10` overflow, `EXIT 0`).
- `--mode comedy`: **`14/14` P4.4** (`0/14` overflow, `EXIT 0`).
- `--mode twist`: **`12/12` P4.5** (`7/12 ROBUST`, `5/12 VOICE_SENSITIVE`, `0/12 TIMING_REWORK`, `EXIT 0`).
- `--mode fullscript` *(P4.6 gốc giữ nguyên)*: **`5/5` P4.6** (`3/5 ROBUST`, `2/5 VOICE_SENSITIVE`, `0/5 TIMING_REWORK`, `EXIT 0`).
- `--mode fullscript` *(P4.6.1 — đọc trực tiếp [FINAL-SCRIPT-BLIND-TEST.md](FINAL-SCRIPT-BLIND-TEST.md) ở 3 tốc độ `3.2 / 3.4 / 3.6 tiếng/giây`, không tăng tốc đọc để ép PASS)*:
  - **`5/5` kịch bản (`F2B-01`..`F2B-05`, `16.1s–20.4s`)**: **`5/5 ROBUST`**, **`0/5 VOICE_SENSITIVE`**, **`0/5 TIMING_REWORK`** -> **`EXIT 0`**.
  - Chi tiết tách lớp (`spoken_text`, `acting_direction`, `silent_action`, `reaction_beat`, `pause`, `total_estimated_duration`) xem tại [FINAL-TIMING-AUDIT.md](FINAL-TIMING-AUDIT.md).

---

## 2. Kiểm định Creative History Audit, Độ sạch Blind Test & Không tự khen

- **[CREATIVE-HISTORY-AUDIT.md](CREATIVE-HISTORY-AUDIT.md):** Quét toàn bộ 60 Idea Cards trên toàn bộ P4.1–P4.6 -> `17` Tested IDs (có nguồn chứng minh trực tiếp), `1` Suspected ID (`CL-IDEA-0003` inline example), `42` Untested IDs sạch. Xác minh 3 Independent Challenge (`CL-IDEA-0022`, `CL-IDEA-0004`, `CL-IDEA-0060`) có **`0` lần xuất hiện** trước đây.
- **[FINAL-SCRIPT-BLIND-TEST.md](FINAL-SCRIPT-BLIND-TEST.md):** `5/5` kịch bản trộn ngẫu nhiên (`F2B-01`..`F2B-05`), `0` rò rỉ tập mới/tập sửa, `0` điểm AI, `0` mã ý tưởng/cơ chế, `0` giải thích hay gợi ý lựa chọn.
- **Toàn bộ 6 tài liệu trong `17-reviews/P4.6.1/`:** `0` cụm từ tự khen / overclaim bị cấm.

---

## 3. Kiểm định hồi quy Workspace & Scope Lock

- `python3 cu-luon-story-audio-studio/16-tools/validate_workspace.py --phase P3`: **`12/12 GENERAL + 10/10 PHASE(P3) PASS`** (`EXIT 0`).
- `python3 cu-luon-story-audio-studio/16-tools/story_engine_checks.py`: **`41/41 PASS`** (`60` cards, `1.770` cặp thật, `EXIT 0`).
- `python3 cu-luon-story-audio-studio/16-tools/test_validation_regression.py`: **`21/21 PASS`** (`EXIT 0`).
- **Scope Lock xác nhận:**
  - `03-story-engine/ideas/IDEA_CARDS_30.yaml`, `IDEA_CARDS_P3_1.yaml`, `02-universe/`, `01-creative-dna/`, `04-script-studio/`, `PROJECT_STATUS.yaml`: **UNTOUCHED**.
  - Toàn bộ hồ sơ lịch sử `17-reviews/P4.1/`..`P4.6/` (gồm cả `FSB-01`..`FSB-05`): **UNTOUCHED**.
  - Không triển khai P5, không tạo voice/music/SFX/animation, không tạo ZIP/PR/merge `main`.
