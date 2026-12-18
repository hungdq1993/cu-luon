# PRODUCER READ FIRST — HỒ SƠ NGHIỆM THU P4.6 (FULL SCRIPT LAB)

- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(chưa tự phê duyệt P4.5 hay P4.6, chưa triển khai P5, chưa tạo voice/nhạc/SFX/animation)*.
- **Nhánh Git:** `beta` | **Baseline:** `e6ea09f`.

---

## 1. Thứ tự đọc khuyến nghị (Đọc kịch bản mù TRƯỚC)

1. **[FULL-SCRIPT-BLIND-TEST.md](FULL-SCRIPT-BLIND-TEST.md)** — **ĐỌC ĐẦU TIÊN.** 5 kịch bản hoàn chỉnh (`FSB-01`..`FSB-05`) xếp theo thứ tự ngẫu nhiên, chỉ gồm bối cảnh, mốc thời gian dự kiến, nhân vật, hành động cần thiết, lời thoại và điểm cắt kết thúc để Producer đọc như đang xem 5 tập phim ngắn.
2. **[RETENTION-REVIEW.md](RETENTION-REVIEW.md)** — Phân tích 8 điểm giữ chân (`0–1s` đến `Xem lại`) cho từng tập dưới dạng giả thuyết sáng tạo (không bịa tỷ lệ retention, không cam kết viral).
3. **[ORIGINALITY-REVIEW.md](ORIGINALITY-REVIEW.md)** — Đối chiếu 5 kịch bản với toàn bộ kho 60 Idea Cards trên 6 trục và ghi rõ ranh giới External Originality.
4. **[FULL-SCRIPT-TIMING-AUDIT.md](FULL-SCRIPT-TIMING-AUDIT.md)** — Ma trận độ nhạy 3 tốc độ (`3.2 / 3.4 / 3.6 tiếng/s`) tách riêng `spoken_text`, `acting_direction`, `silent_action`, `reaction_beat`, `pause` và `total_estimated_duration`, xuất tự động trực tiếp từ `FULL-SCRIPT-BLIND-TEST.md`.
5. **[FULL-SCRIPT-INTERNAL-EVALUATION.md](FULL-SCRIPT-INTERNAL-EVALUATION.md)** — **MỞ SAU CÙNG.** Hiệu chỉnh P4.5, quy tắc truy vết Setup Evidence trước reveal, bảng ánh xạ 5 tập và tự kiểm định trung thực `FS01`–`FS18`.
6. **[VALIDATION-RESULTS.md](VALIDATION-RESULTS.md)** — Bằng chứng chạy thực tế toàn bộ công cụ timing, kiểm tra độ sạch Blind Test và bộ hồi quy workspace.

---

## 2. Tóm tắt 5 kịch bản trong Full Script Lab

- **4 tập tích hợp từ các vòng trước:** `CL-IDEA-0045` (*Cần Câu Một Trăm Nghìn*), `CL-IDEA-0037` (*Tưới Cây Hứng Ké*), `CL-IDEA-0054` (*Quỹ Lớp Chuyển Khoản*), `CL-IDEA-0031` (*Miếng Ngon Gắp Cho Con* — giữ gọn chuẩn Micro Short `10.8s`).
- **1 tập Original Challenge:** `CL-IDEA-0049` (*Để Anh Đi Một Vòng*) — chưa từng thử thoại ở P4.1–P4.5, có Cu Lươn, bối cảnh cửa hàng quần áo ngoài gia đình, cơ chế `CM-06` không trùng 4 tập còn lại.
- **Độ nhạy Timing 3 tốc độ:** `3/5 ROBUST`, `2/5 VOICE_SENSITIVE`, `0/5 TIMING_REWORK`.
