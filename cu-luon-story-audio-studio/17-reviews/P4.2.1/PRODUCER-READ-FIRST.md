# PRODUCER READ FIRST — HƯỚNG DẪN NGHIỆM THU P4.2.1 (HOOK TIMING & REFINEMENT)

> **Đọc đầu tiên (trước khi mở đánh giá nội bộ):**
> 1. **[HOOK-BLIND-TEST-V2.md](HOOK-BLIND-TEST-V2.md)** — 7 phần mở đầu rút gọn & kết hợp (`H2-01`..`H2-07`) đã trộn ngẫu nhiên và tính lại timestamp chuẩn theo tốc độ `3.4 tiếng/giây` (không mã hook cũ, không tên ý tưởng, không điểm AI, không giải thích, không lộ payoff).
> 2. Sau đó mở **[HOOK-TIMING-AUDIT.md](HOOK-TIMING-AUDIT.md)** và **[HOOK-INTERNAL-EVALUATION-V2.md](HOOK-INTERNAL-EVALUATION-V2.md)** để xem bảng đối chiếu 18 hook cũ vs 7 hook mới và đánh giá `G1`–`G16`.

- **Branch:** `beta` (baseline `0b997af`)
- **Trạng thái hiện tại:** **`WAITING_PRODUCER_REVIEW`** *(Producer review P4.2: `7.5/10` — `REWORK REQUIRED`; giữ nguyên 18 hook gốc P4.2; không tự duyệt P4.2, không chuyển P4.3, không tạo ZIP/PR/merge `main`)*.

---

## 1. Tóm tắt kết quả P4.2.1
1. **Công cụ tính timing khách quan ([../../16-tools/hook_timing_calculator.py](../../16-tools/hook_timing_calculator.py)):**
   - Tách riêng 9 trường (`character_name`, `acting_direction`, `spoken_text`, `silent_action`, `pause`, `start_time`, `end_time`, `estimated_speech_duration`, `available_duration`), chuẩn hóa số/tiền/viết tắt tiếng Việt, không cộng trùng hành động song song, giữ cứng `speech_rate = 3.4 tiếng/giây` (không chấm độ hài).
2. **Audit 18 hook cũ vs 7 hook mới ([HOOK-TIMING-AUDIT.md](HOOK-TIMING-AUDIT.md)):**
   - **18 hook cũ (`HK-01`..`HK-18`):** `12/18` vượt tổng thời lượng khai báo, `17/18` có ít nhất 1 lượt `TIMING_OVERFLOW`.
   - **7 hook mới (`H2-01`..`H2-07`):** **`0/7` `TIMING_OVERFLOW`** (`6/7` `PASS`, `1/7` `H2-06` `NEEDS_VOICE_VERIFICATION` ở lượt 3 do biên dự phòng `0.14s`), tất cả nằm gọn trong `4.5–5.0s` với hook chính ở `0–3s`.
3. **7 phiên bản mới ([HOOK-INTERNAL-EVALUATION-V2.md](HOOK-INTERNAL-EVALUATION-V2.md)):**
   - Rút gọn 6 hook điểm cao nhất của Producer (`HK-04: 9.2`, `HK-09: 9.0`, `HK-08: 8.8`, `HK-07: 8.7`, `HK-03: 8.5`, `HK-01: 8.4`) và bổ sung 1 bản kết hợp `HK-04 + HK-09`.
   - Bổ sung 7 cổng `G10`–`G16` (có gắn nhãn diagnostic `VISUAL_FIRST` / `AUDIO_FIRST` / `BALANCED` ở `G14`–`G15`).

- **Kiểm chứng kỹ thuật & Scope Lock:** [VALIDATION-RESULTS.md](VALIDATION-RESULTS.md).
