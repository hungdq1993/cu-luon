# COMEDY DNA CHANGELOG — HIỆU CHỈNH VĂN PHONG P4.1 -> P4.1.1

- **Branch:** `beta` (baseline `df99cfb`)
- **Ngày cập nhật:** `2026-12-18`
- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(Producer review P4.1: `7.6/10` — `CREATIVE REWORK`; không mở rộng P3, không tự duyệt P4.1, không chuyển P4.2)*.

---

## 1. Ghi nhận kết quả chấm Blind Test P4.1 (giữ nguyên bản gốc 15 đoạn)

- Bản gốc 15 đoạn tại [../P4.1/DIALOGUE-BLIND-TEST.md](../P4.1/DIALOGUE-BLIND-TEST.md) được giữ nguyên bất biến để đối chiếu.
- **4 mẫu tham chiếu sáng tạo tạm thời (`8.6–9.2`):** `DBT-12` (`9.2`), `DBT-11` (`9.0`), `DBT-02` (`8.7`), `DBT-07` (`8.6`).
- **Nhóm trung bình (`7.1–8.0`):** `DBT-04` (`8.0`), `DBT-01` (`7.5`), `DBT-08` (`7.4`), `DBT-06` (`7.3`), `DBT-14` (`7.1`).
- **Nhóm dưới chuẩn cần loại bỏ cách viết (`5.6–6.6`):** `DBT-03` (`6.6`), `DBT-10` (`6.4`), `DBT-05` (`6.0`), `DBT-13` (`5.9`), `DBT-09` (`5.7`), `DBT-15` (`5.6`).

---

## 2. Thay đổi định hướng văn phong thử nghiệm ở P4.1.1

| Hạng mục | Bản P4.1 (`df99cfb`) | Hiệu chỉnh P4.1.1 |
| :--- | :--- | :--- |
| **Tỷ trọng cảm nhận** | Tách rời 3 bản A (tỉnh bơ), B (đối đáp gắt), C (dân dã tinh quái). | Thử nghiệm cảm nhận pha trộn **`50%` thái độ tỉnh bơ + `30%` nhịp đối đáp gắt + `20%` hành động tinh quái**, trên nền văn phong dân dã Việt Nam xuyên suốt (định hướng cảm nhận, không phải công thức đếm câu). |
| **Định vị 5 nhân vật chính (đối chiếu Character Bible)** | Đã có hồ sơ DNA 7 vai nhưng một số đoạn P4.1 (như `DBT-09`, `DBT-13`, `DBT-15`) còn trượt sang lối nói dài hoặc giải thích. | Khóa chặt động cơ: **Cu Lươn** lễ phép, giỏi tận dụng lời người lớn; **Bố Lé** khôn lỏi, sĩ diện, chống chế nhanh; **Mẹ Lé** biết thừa, nói ít, chặn đường lui; **Ông Nội** giả vờ ngây ngô, âm thầm tiếp tay, đôi khi tinh quái hơn cháu; **Bác Tám** bắt bài sắc nhưng vẫn giữ tình hàng xóm. |
| **Chặn triệt để 7 thói xấu "chất AI"** | Một số đoạn nhóm 5.6–6.4 vẫn bị dính chơi chữ câu cuối, câu kiểu caption Facebook hoặc tự lẩm bẩm cung cấp bối cảnh. | Cấm tuyệt đối: (1) cố chơi chữ câu cuối; (2) tự giải thích trò đùa; (3) cố dùng từ trending; (4) nói dài để cung cấp bối cảnh; (5) thoại kiểu caption Facebook; (6) nhân vật tự nhiên ngu đi phục vụ twist; (7) câu chốt chung chung có thể lắp vào mọi truyện. |
| **4 câu mẫu cần tránh đã loại bỏ** | Xuất hiện ở `DBT-05`, `DBT-10`, `DBT-15`, `DBT-14`. | Loại bỏ hoàn toàn kiểu viết như: *"Thịt băm đi họp hết rồi à?"*, *"Bám đường rồi về bám cơm."*, *"Gửi tiền nước bằng lời cảm ơn."*, *"Bát canh con giải tỏa sạch sẽ luôn rồi."* |
| **Điểm cắt & tự nhiên** | Một số đoạn còn thêm câu chốt giải thích thừa sau khi miếng hài đã rơi. | Ưu tiên xung đột ngay câu đầu, cho phép hành động thay lời thoại, tự nhiên quan trọng hơn số lượt ping-pong, cắt ngay khi miếng hài đã rơi. |

---

## 3. Phạm vi bàn giao P4.1.1 (`17-reviews/P4.1.1/`)
- [DIALOGUE-BLIND-TEST-V2.md](DIALOGUE-BLIND-TEST-V2.md): 9 đoạn hoàn toàn mới cho 3 ý tưởng (`0033`, `0039`, `0037`) trộn ngẫu nhiên `DB2-01`..`DB2-09`, sạch không điểm/không nhãn A-B-C/không giải thích.
- [INTERNAL-EVALUATION-V2.md](INTERNAL-EVALUATION-V2.md): Bảng ánh xạ đáp án và kết quả tự kiểm tra 7 câu sáng tạo cho từng đoạn.
- Không mở rộng P3, không xây thêm validator Python mới, không tạo ZIP/PR/merge `main`, không tự duyệt P4.1 hay chuyển P4.2.
