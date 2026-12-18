# PRODUCER READ FIRST — HƯỚNG DẪN NGHIỆM THU P4.1 (COMEDY WRITING DNA)

> **Đọc đầu tiên (trước khi mở đáp án):**
> 1. **[DIALOGUE-BLIND-TEST.md](DIALOGUE-BLIND-TEST.md)** — 15 đoạn thoại ngắn 10–15 giây đã trộn ngẫu nhiên (`DBT-01`..`DBT-15`, không điểm AI, không nhãn A/B/C, không mã ý tưởng, không giải thích).
> 2. Sau khi chọn ra các đoạn Producer thấy đúng gu nhất, mở **[INTERNAL-EVALUATION.md](INTERNAL-EVALUATION.md)** để đối chiếu ánh xạ `DBT` -> `idea_id` -> phong cách `A/B/C`.

- **Branch:** `beta` (baseline `f3c0321`)
- **Trạng thái hiện tại:** **`WAITING_PRODUCER_REVIEW`** *(chưa tự duyệt P4.1, chưa chuyển P4.2, chưa triển khai voice/nhạc/SFX, không tạo ZIP/PR/merge `main`)*.

---

## 1. Tóm tắt 4 phần đã hoàn thành trong P4.1
1. **STEP 0 — P3 Final Patch (`16-tools/story_engine_checks.py`):**
   - Sửa `assess_external_originality()` để normalize `relevance` bằng `strip().upper()`, không âm thầm bỏ qua nguồn thiếu/sai `relevance`, và ép `NEEDS_HUMAN_REVIEW` khi có dữ liệu lỗi (kể cả trong mixed-source).
   - Giữ nguyên `T01`–`T36` và bổ sung `T37`–`T41` (`R3`, `" r3 "`, `null`, `"unknown"`, `mixed-source`) -> **`41/41 PASS`**.
2. **STEP 1 — [COMEDY-WRITING-DNA.md](COMEDY-WRITING-DNA.md):**
   - Bộ quy tắc văn phong hài riêng của Vũ trụ Cu Lươn: 9 trục định hướng, 7 điều cấm tuyệt đối (kèm ví dụ SAI vs ĐÚNG) và kỹ thuật viết thoại 10–15s.
3. **STEP 2 — [CHARACTER-DIALOGUE-DNA.md](CHARACTER-DIALOGUE-DNA.md):**
   - Bản sắc thoại bám sát Character Bible cho đủ 7 nhân vật lõi (8 tiêu chí + cặp ví dụ thoại TỐT và thoại DỞ trên cùng một tình huống cho từng nhân vật).
4. **STEP 3 & STEP 4 — [DIALOGUE-BLIND-TEST.md](DIALOGUE-BLIND-TEST.md) & [INTERNAL-EVALUATION.md](INTERNAL-EVALUATION.md):**
   - 15 đoạn thoại thử nghiệm (5 ý tưởng `0033`, `0039`, `0031`, `0037`, `0041` x 3 phiên bản A/B/C) đã trộn ngẫu nhiên vào `DBT-01`..`DBT-15` sạch hoàn toàn; chưa sản xuất kịch bản hoàn chỉnh.

---

## 2. Quyết định cần Producer phản hồi sau khi đọc
1. Trong 15 đoạn `DBT-01`..`DBT-15`, Producer thích nhất những mã nào và không thích những mã nào (vì sao)?
2. Producer muốn chốt trục văn phong chủ đạo cho P4.2 theo hướng **A (tỉnh bơ)**, **B (đối đáp gắt)**, **C (dân dã tinh quái)**, hay **pha trộn theo từng cặp nhân vật**?
3. Xác nhận phê duyệt STEP 0 + P4.1 để mở bước tiếp theo (chỉ triển khai P4.2 sau khi Producer duyệt).

- **Bằng chứng kiểm định tự động:** [VALIDATION-RESULTS.md](VALIDATION-RESULTS.md).
