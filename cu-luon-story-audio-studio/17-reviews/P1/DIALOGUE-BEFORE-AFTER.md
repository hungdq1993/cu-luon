# DIALOGUE BEFORE / AFTER — ĐỐI CHIẾU NÂNG CẤP CHẤT LƯỢNG THOẠI P1.0 → P1.1

Tài liệu ghi nhận các chỉnh sửa trọng tâm khi rà soát toàn bộ 42 cặp thoại, bộ Calibration `A`–`E` và 3 micro-story `CAL-MS-01`..`03` từ bản `v1.0` sang bản `v1.1`.

---

## 1. Nâng cấp 3 Micro-Story (`CAL-MS-01`–`CAL-MS-03`)

| Mẫu | Lỗi ở bản `v1.0` | Bản sửa `v1.1` | Cải thiện cụ thể |
| :-: | :--- | :--- | :--- |
| **`CAL-MS-01`** | Mẹ Lé hỏi *"Anh bật đúng cam chưa?"* làm lộ twist quá sớm; Bố Lé chụp 14 tấm không thấy mặt mình trên camera trước (ngu vô lý); câu cuối *"Ơ... đấy là góc... nghệ thuật!"* sáo mòn. | Bố Lé cố tình đẩy Bà Hàng Xóm sát mép trái để lấy trọn chậu lan nhà mình ở giữa khung hình; kết bằng callback *"Góc trái kìa. Gọn hẳn luôn."* | Loại bỏ lỗi nhân vật ngu vô lý; không lộ twist sớm; nén còn `42 tiếng` (câu dài nhất `10 tiếng`). |
| **`CAL-MS-02`** | ~`130 tiếng` nhồi trong 20–22s; có lượt thoại dài `34 tiếng` giải thích kế hoạch giữ máy giặt & đo cửa thiếu tự nhiên. | Bố Lé dùng đúng câu *"hàng xóm giúp nhau, ai tính công"* để nhờ ngược Bà Hàng Xóm (kế toán) kèm Toán cho Cu Lươn (giơ vở gạch đỏ). | Cắt giảm **~56% số chữ** (từ ~`130 tiếng` xuống `57 tiếng`), lượt dài nhất giảm từ `34` xuống `13 tiếng`; Bố Lé thắng tự nhiên. |
| **`CAL-MS-03`** | Trẻ đi dép người lớn rộng quá dễ đoán; Ông Nội xỏ dép trẻ em phi lý; thoại tự giải thích lại hành động. | Cu Lươn giấu dép nói quá lên là đứt cả đế; Ông Nội mở tủ lôi ra thùng 6 đôi dép tổ ong trắng ôm giảm giá cả lốc năm ngoái. | Loại bỏ hoàn toàn chi tiết phi lý; bỏ tự độc thoại giải thích; khai thác chi tiết sinh hoạt Việt rất thật (`55 tiếng`). |

---

## 2. Mẫu tiêu biểu sửa lỗi AI Dialogue trong `DIALOGUE_STYLE_GUIDE.md` & Calibration `A`–`E`

| Vị trí | `BEFORE` (Bản `v1.0`) | `AFTER` (Bản `v1.1`) | Lỗi đã loại bỏ |
| :--- | :--- | :--- | :--- |
| `CAL-HK-01` | *"Xời, đứng đây, nét hơn cả studio!"* | *"Đứng dịch sang trái. Nữa."* | Bỏ `Xời` sáo mòn, cho câu dẫn bình thường tự nhiên. |
| `CAL-HK-04` | *"Ơ chú, cổng nhà bác mà chú dựng xe như bãi gửi thế?"* | *"Chú dựng xe chắn hết cổng nhà bác rồi đấy."* | Bỏ lạm dụng `Ơ` và câu hỏi gồng cà khịa. |
| `CAL-PP-01` | *"À... gió thổi!"* | *"Gió thổi đấy."* | Bỏ `À...` và dấu `!` thừa. |
| `CAL-PL-03` | Bố Lé: *"Ơ... sao bà ấy gõ đúng thật?!"* | *(Bố Lé đứng im, cứng họng — xóa câu tự nói một mình.)* | Xóa thoại tự nói chuyện một mình để giải thích cho khán giả. |
| `CAL-PL-08` | Hai người *"cười thầm"* nói 1 mình với khán giả. | Đặt câu nói vào hội thoại tự nhiên với vợ/chồng trong bếp. | Xóa lỗi tự độc thoại giải thích. |
| `CAL-SV-03` (BT3) | *"Cho anh thêm ít 'đồ cay' -> mấy câu khen đẹp trai"* | *"Cắt nửa bó hành -> đưa phần lá, lấy phần củ cho tròn."* | Thay câu chơi chữ gượng bằng hiểu nhầm đời thường. |
| `CAL-SV-04` (BT2) | *"Ủa cần câu cá này hôm qua bố đặt..."* | *"Cần câu cá này hôm qua bố đặt bằng máy mẹ mà."* | Bỏ từ `Ủa`, đồng nhất giọng miền Bắc chủ đạo. |
| `CAL-CV-04` | *"Úi giời, nhà cô mới sắm máy rửa bát hả?"* | *"Nhà cô mới sắm máy rửa bát hả? Giàu thế mà giấu chị!"* | Bỏ `Úi giời` lặp sáo. |
| `D37` | *"Bác ngó hộ em thùng hàng tí, shipper sắp tới rồi."* (`11 tiếng`) | *"Bác ngó hộ em thùng hàng tí."* (`7 tiếng`) | Áp dụng **30% Cut Test**: bỏ vế thừa vẫn đủ nghĩa. |

---

## 3. Bảo toàn 3 Golden Samples
- `GOLD-01` (`CAL-PP-08`), `GOLD-02` (`CAL-PP-03`) và `GOLD-03` (`CAL-CV-03`, 2 lượt đầu) được giữ nguyên văn và đưa vào Mục 3 của [../../01-creative-dna/DIALOGUE_STYLE_GUIDE.md](../../01-creative-dna/DIALOGUE_STYLE_GUIDE.md) làm chuẩn tham chiếu nội bộ.
