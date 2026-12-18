# PRODUCER READ FIRST — HƯỚNG DẪN NGHIỆM THU P4.2 (SHORTS HOOK ENGINE)

> **Đọc đầu tiên (trước khi mở đánh giá nội bộ):**
> 1. **[HOOK-BLIND-TEST.md](HOOK-BLIND-TEST.md)** — 18 phần mở đầu `0–5s` đã trộn ngẫu nhiên (`HK-01`..`HK-18`, không điểm AI, không tên cơ chế, không giải thích, không lộ payoff, 0 cặp liền nhau cùng ý tưởng).
> 2. Sau khi chấm cảm nhận trực tiếp, mở **[HOOK-INTERNAL-EVALUATION.md](HOOK-INTERNAL-EVALUATION.md)** để xem ánh xạ `HK` -> `idea_id` -> `H01`–`H06`, 8 trường nội bộ và bảng kiểm tra `G1`–`G9` trung thực (có ghi rõ các mục `WARN`).

- **Branch:** `beta` (baseline `7fd8e43`)
- **Trạng thái hiện tại:** **`WAITING_PRODUCER_REVIEW`** *(chưa tự duyệt P4.2, chưa chuyển P4.3, chưa sản xuất audio/animation, không tạo ZIP/PR/merge `main`)*.

---

## 1. Tóm tắt nội dung P4.2 (`17-reviews/P4.2/`)
1. **[HOOK-ENGINE.md](HOOK-ENGINE.md):**
   - Ghi nhận 6 mẫu tham chiếu từ P4.1/P4.1.1 (`DBT-12: 9.2`, `DBT-11: 9.0`, `DBT-02: 8.7`, `DB2-01: 8.7`, `DBT-07: 8.6`, `DB2-05: 8.1`), giữ nguyên bản gốc.
   - Kiểm trùng và ánh xạ 5 cơ chế hài vào hệ thống `CM-01`–`CM-12` (`CM-02`, `CM-05`, đề xuất `CM-13/14/15` `PROPOSED`, không sửa file `COMEDY_DNA.md` đang `APPROVED`).
   - Ghi nhận trung thực dữ liệu quan sát lịch sử (*Bựa Bank* `75.2%` / `101%`; *Húp mắm tôm* `45.5%` / `40s` / `~34s`) mà không suy diễn nguyên nhân tuyệt đối hay đặt ngưỡng thuật toán.
   - Xây dựng 6 nhóm Hook (`H01`–`H06`, đủ 7 mục/nhóm) và khung quy tắc mở đầu `0–1s` / `1–2s` / `2–3s`.
2. **[HOOK-BLIND-TEST.md](HOOK-BLIND-TEST.md) & [HOOK-INTERNAL-EVALUATION.md](HOOK-INTERNAL-EVALUATION.md):**
   - 6 ý tưởng từ kho 60 Idea Cards: `0031`, `0037` *(2 ý tưởng đã thử P4.1)* + `0046`, `0049`, `0051`, `0053` *(4 ý tưởng mới; 3/6 có Cu Lươn; 5 bối cảnh; 6 cơ chế)*.
   - 18 hook (`0–3s`, tối đa nhịp nối `3–5s`), chưa viết kịch bản hoàn chỉnh.
3. **[HOOK-FAILURE-CASES.md](HOOK-FAILURE-CASES.md):** 7 nhóm lỗi hook thất bại điển hình kèm bản sửa đạt chuẩn.
4. **[VALIDATION-RESULTS.md](VALIDATION-RESULTS.md):** Kết quả kiểm tra độ sạch Blind Test, Scope Lock và các bộ kiểm định hiện có.

---

## 2. Quyết định cần Producer phản hồi
1. Trong `HK-01`..`HK-18`, những hook nào đủ lực giữ chân để dùng làm mẫu chuẩn khi sang P4.3?
2. Producer có đồng ý ánh xạ `CM-02`/`CM-05` và bổ sung 3 mã `CM-13` (*Cao thủ gặp cao thủ*), `CM-14` (*Được đằng chân lân đằng đầu*), `CM-15` (*Đồng phạm bất ngờ*) vào Comedy DNA không?
3. Phê duyệt P4.2 để chuyển sang P4.3 hay yêu cầu hiệu chỉnh nhóm hook nào?
