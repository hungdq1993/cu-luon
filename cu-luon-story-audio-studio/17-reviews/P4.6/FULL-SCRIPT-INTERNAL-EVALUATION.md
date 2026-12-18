# FULL SCRIPT INTERNAL EVALUATION — ĐÁNH GIÁ NỘI BỘ 5 KỊCH BẢN HOÀN CHỈNH (P4.6)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** Producer đã đọc xong [FULL-SCRIPT-BLIND-TEST.md](FULL-SCRIPT-BLIND-TEST.md).
- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(không dùng Python chấm độ hài, không tự duyệt production)*.

---

## 1. Reviewer Calibration P4.5 & Quy tắc kiểm định Setup Evidence đã sửa

- **Điểm số độc lập P4.5 (giữ nguyên tài liệu lịch sử):** `TWT-04 (9.0)` | `TWT-01 (8.6)` | `TWT-11 (8.2)` | `TWT-07 (7.7)` | `TWT-03 (7.6)` | `TWT-05 (7.4)` | `TWT-10 (7.0)` | `TWT-09 (6.8)` | `TWT-12 (6.4)` | `TWT-02 (6.1)` | `TWT-06 (5.6)` | `TWT-08 (5.5)`.
- **5 nguyên tắc kiểm định bắt buộc từ P4.6 trở đi:**
  1. Không coi thông tin mới xuất hiện tại payoff là chi tiết đã gieo từ trước.
  2. Mọi bằng chứng setup (`FS08`) phải dẫn đích danh câu thoại, hành động hoặc đạo cụ xuất hiện **trước thời điểm reveal**.
  3. Không thêm thông tin vô căn cứ để tạo bất ngờ.
  4. Không để nhân vật làm điều thiếu hợp lý chỉ để phục vụ twist.
  5. Cho phép kết thúc dễ đoán nếu cách thực hiện tự nhiên và đủ duyên.

---

## 2. Bảng ánh xạ `FSB-01`..`FSB-05` & Truy vết Setup Evidence trước Reveal

| Mã Blind | Script # | Idea ID & Tên | Phân khúc thời lượng | Độ nhạy timing | Bằng chứng Setup xuất hiện TRƯỚC Reveal (`FS08`) |
| :-: | :-: | :--- | :--- | :-: | :--- |
| `FSB-01` | `SCRIPT 02` | `CL-IDEA-0037` — Tưới Cây Hứng Ké | Standard (`23.6s`) | `ROBUST` | (1) Bối cảnh `0.0s`: ống thoát nước điều hòa thò sẵn qua tường ngay cạnh chậu quất; (2) `3.4–6.5s`: cụm ***"hơn hôm qua"*** chứng minh Bác Tám theo dõi thói quen nhà Bố Lé từ nhiều ngày trước. |
| `FSB-02` | `SCRIPT 05` *(Original)* | `CL-IDEA-0049` — Để Anh Đi Một Vòng | Standard (`20.7s`) | `VOICE_SENSITIVE` | (1) `2.8–4.4s`: cận cảnh thẻ giá `2.500.000đ` khiến Bố Lé khựng mặt; (2) `4.4–8.2s`: câu mật mã *"Để anh đi một vòng rồi quay lại nhé"* đặt trực tiếp tiền đề để Cu Lươn hỏi thật thà ở `10.7s`. *(Lưu ý: chi tiết "hôm xem giày" là ký ức cũ xuất hiện mới tại payoff, KHÔNG tính là chi tiết gieo trước).* |
| `FSB-03` | `SCRIPT 04` | `CL-IDEA-0031` — Miếng Ngon Gắp Cho Con | Micro (`10.8s`) | `ROBUST` | (1) `0.0–2.3s`: câu *"Gắp cho con miếng ngon nhất"* + hành động gắp miếng nạc khô đặt vào bát con; (2) `2.3–5.9s`: 2 nhịp chuyền câm nối tiếp đưa miếng nạc về đúng bát Bố Lé trước khi Cu Lươn chốt callback. |
| `FSB-04` | `SCRIPT 01` | `CL-IDEA-0045` — Cần Câu Một Trăm Nghìn | Standard (`20.6s`) | `ROBUST` | (1) `2.3–4.3s`: Bố Lé khai giá *"trăm nghìn"* ngay trước mặt Mẹ Lé; (2) `4.3–14.7s`: Bác Tám nâng 2 nấc (`200k -> 300k`) cùng Mẹ Lé giục bán tạo áp lực tài chính trực tiếp buộc Bố Lé buột miệng *"lỗ bảy trăm"*. |
| `FSB-05` | `SCRIPT 03` | `CL-IDEA-0054` — Quỹ Lớp Chuyển Khoản | Standard (`24.4s`) | `VOICE_SENSITIVE` | (1) `0.0–2.6s`: Cu Lươn đặt giấy `50 nghìn` khai *"năm chục"*; (2) `2.6–5.5s`: Mẹ Lé mở đúng danh bạ "Cô chủ nhiệm" với ngón tay lơ lửng nút gọi; (3) `7.5–12.8s`: hai nhịp im lặng nhướn mày + hạ ngón tay ép Cu Lươn tự tụt giá 2 nấc (`50 -> 40 -> 35`). |

---

## 3. Bảng kiểm định `FS01`–`FS18` (Đánh dấu `PASS` / `WARN` / `FAIL` trung thực)

| Tiêu chí | `FSB-01` (`0037`) | `FSB-02` (`0049`) | `FSB-03` (`0031`) | `FSB-04` (`0045`) | `FSB-05` (`0054`) | Ghi chú / Rủi ro thật |
| :--- | :-: | :-: | :-: | :-: | :-: | :--- |
| `FS01` Đúng tính cách | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Đúng Character Bible; Cu Lươn ở `FSB-02` giữ nét hồn nhiên thật thà, không hỗn. |
| `FS02` Động cơ hợp lý | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Mọi hành động đều xuất phát từ lợi ích/sĩ diện đời thường rõ ràng. |
| `FS03` Hiểu ngay lần đầu | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Không cần kiến thức nền hay đọc hồ sơ trước. |
| `FS04` Hook rõ trong 3s | `PASS` | `WARN` | `PASS` | `PASS` | `PASS` | `FSB-02`: Thẻ giá `2.500.000đ` lộ ở `2.8–4.4s`, hơi trễ rìa `3s`; cần quay rõ Bố Lé chạm thẻ giá ngay giây `2.5s`. |
| `FS05` Hội thoại tự nhiên | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Khẩu ngữ miền Bắc gọn, không văn viết. |
| `FS06` Không câu thừa | `PASS` | `PASS` | `PASS` | `PASS` | `WARN` | `FSB-05`: Có thể cân nhắc cắt 2 lượt cuối (`19.5–24.4s`) nếu Producer thích bản gọn dừng ở *"đỡ tốn pin mẹ"*. |
| `FS07` Thay đổi lợi thế | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Đều có ít nhất 1–2 nhịp đảo thế rõ rệt. |
| `FS08` Setup evidence thật | `PASS` | `WARN` | `PASS` | `PASS` | `PASS` | `FSB-02`: Chi tiết *"hôm xem giày"* xuất hiện mới tại câu bóc phốt (hợp lý về ký ức nhưng không phải đạo cụ gieo trước trong cảnh). |
| `FS09` Twist không mâu thuẫn | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Không có tình tiết vô lý hay ép nhân vật ngu đi. |
| `FS10` Payoff đủ duyên | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Cân bằng giữa kết tỉnh bơ và phản ứng đời thường. |
| `FS11` Điểm cắt hợp lý | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Cắt gọn sau câu đinh/hành động chốt, 0 giải thích phép tính hay thêm CTA. |
| `FS12` Không tục | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Sạch tuyệt đối, không lách từ. |
| `FS13` Không trùng quá mức | `PASS` | `PASS` | `WARN` | `PASS` | `WARN` | Xem chi tiết [ORIGINALITY-REVIEW.md](ORIGINALITY-REVIEW.md): `0031` gần bối cảnh `0017`/`0050`, `0054` gần mô-típ gọi điện chặn ăn bớt của `0019`. |
| `FS14` Bản sắc Cu Lươn rõ | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Đúng định vị *"chuyện nhỏ bằng móng tay tính như làm ăn bạc tỷ"*. |
| `FS15` Thời lượng khả thi | `PASS` | `WARN` | `PASS` | `PASS` | `WARN` | `FSB-02` và `FSB-05` đạt `3.4/s` nhưng phân loại `VOICE_SENSITIVE` (tràn ở `3.2/s`), cần kiểm chứng voice P6. |
| `FS16` Dựng voice/animation | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Hành động, đạo cụ và biểu cảm tách lớp rõ ràng, khả thi cho 2D Shorts. |
| `FS17` Tự đứng độc lập | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Người xem mới chưa biết series vẫn hiểu trọn vẹn. |
| `FS18` Không cần AI giải thích | `PASS` | `PASS` | `PASS` | `PASS` | `PASS` | Toàn bộ miếng hài tự hoạt động bằng thoại và hình ảnh. |
