# PRODUCER READ FIRST — HỒ SƠ NGHIỆM THU P4.5 (TWIST & PAYOFF ENGINE)

- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(chưa tự phê duyệt P4.4 hay P4.5, chưa mở P4.6, chưa sản xuất audio/voice/music/SFX/animation)*.
- **Nhánh Git:** `beta` | **Baseline:** `5f93979`.

---

## 1. Thứ tự đọc khuyến nghị (Đọc 2 bài test mù TRƯỚC)

1. **[TWIST-PREDICTION-TEST.md](TWIST-PREDICTION-TEST.md)** — **ĐỌC ĐẦU TIÊN.** Chỉ chứa phần trước payoff của 6 tình huống (`PT-01`..`PT-06`, mỗi tình huống 1 lần). Producer/Reviewer tự đoán kết thúc để kiểm tra mức độ dễ đoán trước khi xem bản đầy đủ.
2. **[TWIST-BLIND-TEST.md](TWIST-BLIND-TEST.md)** — **ĐỌC THỨ HAI.** 12 đoạn đầy đủ (`TWT-01`..`TWT-12`: 6 tình huống x 2 phương án kết) đã trộn ngẫu nhiên, không xếp hai phiên bản cùng tình huống liền nhau, thứ tự A/B không lặp quy luật, không điểm số, không tên cơ chế, không giải thích.
3. **[TWIST-PAYOFF-ENGINE.md](TWIST-PAYOFF-ENGINE.md)** — Hiệu chỉnh từ P4.4 (`CBT-11/07/14/05`), 8 cơ chế `TW01`–`TW08` (đã đối chiếu tái sử dụng với `CM`/`PP`/`CB`) và ghi nhận sửa lỗi logic sáng tạo cho `0035` (`CBT-03`) và `0045` (`CBT-09`).
4. **[TWIST-TIMING-AUDIT.md](TWIST-TIMING-AUDIT.md)** — Ma trận độ nhạy timing ở 3 tốc độ dự toán (`3.2` / `3.4` / `3.6 tiếng/giây`) xuất tự động từ `16-tools/hook_timing_calculator.py --mode twist` (`ROBUST` / `VOICE_SENSITIVE` / `TIMING_REWORK`).
5. **[TWIST-INTERNAL-EVALUATION.md](TWIST-INTERNAL-EVALUATION.md)** — **MỞ SAU CÙNG.** Ánh xạ đầy đủ `TWT-01`..`TWT-12` & `PT-01`..`PT-06`, bảng tự kiểm định `T01`–`T15` kèm điểm yếu thực tế.
6. **[VALIDATION-RESULTS.md](VALIDATION-RESULTS.md)** — Bằng chứng kiểm định timing 3 tốc độ, độ sạch Blind/Prediction Test và toàn bộ bộ hồi quy workspace.

---

## 2. Tóm tắt nhanh các hạng mục đã hoàn thành

- **Sửa lỗi logic sáng tạo (giữ nguyên toàn bộ tài liệu lịch sử P4.4):**
  - `CL-IDEA-0035` (sửa `CBT-03`): bỏ câu hỏi mồi của Cu Lươn, sửa logic đá dép gắn với tình huống nồi canh tràn phải đạp vội dép nhảy vào sàn sạch, giữ Cu Lươn không ác ý.
  - `CL-IDEA-0045` (sửa `CBT-09`): thay câu mơ hồ bằng bằng chứng giá thật trực tiếp (lỡ miệng *"lỗ bảy trăm"* ở phương án A và tờ hóa đơn `990k` sau hộp ở phương án B), làm rõ động cơ cả 3 người lớn.
- **4 ý tưởng mới chưa từng thử thoại P4.1–P4.4:** `0047` (xã hội — Tiệm tạp hóa), `0057` (3 vai, có Cu Lươn), `0058` (4 vai, có Cu Lươn & Ông Nội), `0059` (xã hội — Bà Hàng Xóm vs Mẹ Lé).
- **Timing Sensitivity 3 tốc độ:** Tái sử dụng `16-tools/hook_timing_calculator.py` kiểm định đồng thời ở `3.2 / 3.4 / 3.6 tiếng/s` (khung `12–25s`, không tăng tốc độ đọc để che lỗi).
