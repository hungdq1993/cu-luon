# PRODUCER READ FIRST — HỒ SƠ NGHIỆM THU P4.3 (CHARACTER DIALOGUE & PING PONG ENGINE)

- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(chưa duyệt P4.3, chưa mở P4.4, chưa tự phê duyệt hoặc khóa bất kỳ phase nào)*.
- **Nhánh Git:** `beta` | **Baseline:** `70427af`.

---

## 1. Thứ tự đọc khuyến nghị (Đọc Blind Test TRƯỚC)

1. **[PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md)** — **ĐỌC ĐẦU TIÊN.** 10 đoạn thoại mới (`PPB-01`..`PPB-10`, khung `10–18s`) đã trộn ngẫu nhiên, không xếp hai phiên bản cùng tình huống liền nhau, không điểm số, không nhãn `PP`/`A-B`, không giải thích.
2. **[CHARACTER-VOICE-BLIND-TEST.md](CHARACTER-VOICE-BLIND-TEST.md)** — **ĐỌC THỨ HAI.** 8 trích đoạn thoại đã ẩn hoàn toàn tên nhân vật (`CVB-01`..`CVB-08`) để kiểm tra độ phân biệt giọng văn giữa các vai.
3. **[DIALOGUE-ENGINE.md](DIALOGUE-ENGINE.md)** — Hệ thống 8 kỹ thuật đối đáp `PP01`–`PP08` (đã kiểm trùng với `CM-01`–`CM-15`), quy tắc viết thoại và bảng phản ứng khác nhau theo cá tính nhân vật.
4. **[DIALOGUE-TIMING-AUDIT.md](DIALOGUE-TIMING-AUDIT.md)** — Bảng kiểm định thời lượng khách quan do `16-tools/hook_timing_calculator.py --mode dialogue` xuất tự động ở đúng `3.4 tiếng/giây` (khung `10–18s`, không hardcode 5s).
5. **[DIALOGUE-INTERNAL-EVALUATION.md](DIALOGUE-INTERNAL-EVALUATION.md)** — **MỞ SAU CÙNG.** Ánh xạ đầy đủ `PPB-01`..`PPB-10`, đáp án `CVB-01`..`CVB-08`, bảng tự kiểm định `D01`–`D12` kèm nhược điểm thật.
6. **[VALIDATION-RESULTS.md](VALIDATION-RESULTS.md)** — Bằng chứng chạy thực tế bản vá `hook_timing_calculator.py` (STEP 0), độ sạch Blind Test và toàn bộ bộ hồi quy workspace.

---

## 2. Tóm tắt nhanh các hạng mục đã hoàn thành

- **STEP 0 — Bản vá `16-tools/hook_timing_calculator.py`:**
  - Khắc phục triệt để 3 lỗi đã tái hiện: hook `6.0s` vượt giới hạn `5.0s` (`EXCEEDS_MAX_DURATION`), timestamp sai dấu phân cách không còn bị bỏ qua âm thầm (`MALFORMED_TURN_LINE`), trùng Hook ID bị chặn (`DUPLICATE_ID`).
  - Bổ sung kiểm tra `start < end`, timeline đảo ngược, thiếu ID liên tiếp, đếm động không hardcode số lượng, và hỗ trợ chế độ Dialogue Lab `10–18s` riêng biệt.
  - Bổ sung 8 self-tests (`ST01`–`ST08`, gồm CLI negative tests); giữ nguyên 7 hook gốc P4.2.1 (`17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md`).
- **STEPS 1–8 — Dialogue & Ping Pong Engine:**
  - Chọn đúng 5 tình huống (`0051`, `0037` giữ chi tiết *"hơn hôm qua"*, `0031`, `0054` chưa thử thoại có Cu Lươn, `0042` chưa thử thoại có 3 nhân vật gồm Ông Nội), mỗi tình huống 2 phiên bản `A/B` = 10 đoạn thoại mới hoàn toàn, không lặp nguyên văn mẫu cũ.
- **Khóa phạm vi (Scope Lock):** Không sửa kho 60 ý tưởng, không sửa 7 hook P4.2.1, không triển khai P4.4/voice/SFX/music/animation, không tạo ZIP/PR/merge `main`.
