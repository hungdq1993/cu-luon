# TIMING ESTIMATES — KIỂM CHỨNG ƯỚC TÍNH THỜI LƯỢNG 11 MICRO-STORY (P1.2)

- **Nhãn bắt buộc:** `ESTIMATED TIMING` *(Ước tính toán học bằng công cụ đếm tự động trực tiếp trên [CREATIVE-BLIND-TEST-V2.md](CREATIVE-BLIND-TEST-V2.md) — **KHÔNG** phải thời lượng đã xác minh bằng bản đọc thử hay audio thực tế).*
- **Không gọi ElevenLabs API / Không tạo audio tại P1.2.**
- **Giả định tốc độ đọc & nhịp (cùng chuẩn với P1.1):**
  - Tốc độ nói tự nhiên miền Bắc (không ép đọc nhanh): **`4.2 tiếng/giây`** (`Thời gian thoại = Số tiếng / 4.2`).
  - Reaction / nhịp ngắt chuyển người nói: **`0.4 giây × Số lần chuyển người nói + 0.5 giây`** (làm tròn 1 chữ số thập phân).
  - Hành động câm độc lập *(tách riêng khỏi lời thoại)*: **`2.0 giây × Số hành động độc lập`**.
- **Đính chính kỹ thuật từ P1.1:** Đã xử lý triệt để lỗi sai lệch số tiếng của `CAL-MS-02` (`57` vs `66` tiếng ở bản P1.1). Toàn bộ bảng dưới đây được đếm tự động bằng Python 3 từ chính văn bản của [CREATIVE-BLIND-TEST-V2.md](CREATIVE-BLIND-TEST-V2.md) và đồng bộ nhất quán giữa mọi tài liệu P1.2.

---

## Bảng tổng hợp `ESTIMATED TIMING` (11 Micro-Story)

| Mã mẫu | Tiêu đề trung tính | Nhóm | Số tiếng thoại | Số lượt thoại | Lượt dài nhất (tiếng) | Số lần chuyển người nói | Số hành động độc lập | Thời gian thoại (s) | Reaction (s) | Hành động độc lập (s) | Tổng dự kiến (`ESTIMATED TIMING`) |
| :-: | :--- | :---: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **`CAL-MS-07`** | *Bát Phở Đầu Ngõ* | Mới #07 | `94` | `8` | `17` | `7` | `1` | `22.4` | `3.3` | `2.0` | **`27.7s`** |
| **`CAL-MS-08`** | *Hộp Bánh Trên Bàn* | Mới #08 | `45` | `5` | `13` | `4` | `4` | `10.7` | `2.1` | `8.0` | **`20.8s`** |
| **`CAL-MS-09`** | *Đôi Tất Thủng* | Mới #09 | `36` | `5` | `12` | `4` | `4` | `8.6` | `2.1` | `8.0` | **`18.7s`** |
| **`CAL-MS-10`** | *Hôm Nay Cháu Mời* | Mới #10 | `66` | `7` | `12` | `5` | `3` | `15.7` | `2.5` | `6.0` | **`24.2s`** |
| **`CAL-MS-11`** | *Tấm Thiệp Trên Bàn* | Mới #11 | `93` | `8` | `18` | `7` | `2` | `22.1` | `3.3` | `4.0` | **`29.4s`** |
| **`CAL-MS-01`** | *Kiểu Nào Cũng Đẹp* | P1.1 Giữ | `42` | `7` | `10` | `6` | `1` | `10.0` | `2.9` | `2.0` | **`14.9s`** |
| **`CAL-MS-02`** | *Hàng Xóm Giúp Nhau* | P1.2 Sửa | `64` | `8` | `13` | `7` | `1` | `15.2` | `3.3` | `2.0` | **`20.5s`** |
| **`CAL-MS-03`** | *Đôi Dép Kỷ Niệm* | P1.2 Sửa | `64` | `7` | `15` | `5` | `2` | `15.2` | `2.5` | `4.0` | **`21.7s`** |
| **`CAL-MS-04`** | *Ai Cầm Chìa Khóa?* | P1.2 Sửa | `45` | `8` | `9` | `7` | `2` | `10.7` | `3.3` | `4.0` | **`18.0s`** |
| **`CAL-MS-05`** | *Trưa Mất Điện* | P1.2 Sửa | `53` | `6` | `15` | `4` | `4` | `12.6` | `2.1` | `8.0` | **`22.7s`** |
| **`CAL-MS-06`** | *Công Quét Sân* | P1.1 Giữ | `66` | `7` | `16` | `5` | `2` | `15.7` | `2.5` | `4.0` | **`22.2s`** |

---

## Kiểm tra tuân thủ nguyên tắc nén thoại (`DIALOGUE_STYLE_GUIDE.md` mục 6)

1. **Khung thời lượng mục tiêu (15–30 giây):**
   - Toàn bộ 10/11 mẫu nằm trong `18.0s–29.4s`; riêng `CAL-MS-01` ước tính `14.9s` (sát ngưỡng 15s, nếu hành động nín thở + ngắm chụp kéo `2.5s` sẽ thành `15.4s`). Không mẫu nào vượt `30s`.
2. **Độ dài lượt thoại tối đa:**
   - **0/11 mẫu** có lượt thoại vượt `20 tiếng`.
   - 3 lượt nằm trong khoảng `16–18 tiếng` (đều đã rà soát lý do diễn xuất):
     - `CAL-MS-06` lượt 5 (`16 tiếng`): Mẹ Lé liệt kê 2 khoản cơm + giặt rồi callback *"Tính giá người nhà năm chục thôi."*
     - `CAL-MS-07` lượt 7 (`17 tiếng`): Bố Lé lật ngược phép trừ *"Thế bát thường không hành, không nước béo thì trừ mười nghìn, còn hai lăm đúng không?"* — cần đủ hai vế đối xứng với lượt 6 của Nhân Viên.
     - `CAL-MS-11` lượt 1 (`17 tiếng`) & lượt 5 (`18 tiếng`): Thiết lập sổ ghi mừng và kế hoạch kéo cả nhà đi ăn cỗ cho hòa vốn — cần đủ danh sách người đi để tạo độ cường điệu.
3. **Tỉ trọng hành động câm (đặc biệt `CAL-MS-08`, `CAL-MS-09`, `CAL-MS-05`):**
   - `CAL-MS-09` (*Đôi Tất Thủng*) chỉ dùng `36 tiếng` thoại và `4` hành động câm độc lập (`8.0s` diễn xuất thị giác), phù hợp yêu cầu hài hình thể hoạt động tốt khi tắt tiếng.

---

## Chi tiết đếm từng lượt thoại (tách riêng lời thoại khỏi chỉ dẫn)

### `CAL-MS-07` — Bát Phở Đầu Ngõ (`94 tiếng` | `8 lượt` | `ESTIMATED TIMING: 27.7s`)
- L1 [BỐ LÉ] (`10t`): *"Cho bát tái chín, nhiều thịt ít bánh nhé em."*
- L2 [NHÂN VIÊN] (`4t`): *"Bốn lăm nghìn ạ."*
- L3 [BỐ LÉ] (`7t`): *"Phở thường có ba lăm thôi mà?"*
- L4 [NHÂN VIÊN] (`15t`): *"Nhiều thịt thêm mười nghìn. Hay anh lấy nhiều bánh không thịt, hai chục thôi."*
- L5 [BỐ LÉ] (`14t`): *"Thôi, cho bát thường ba lăm. Thêm đĩa hành chần với chén nước béo."*
- L6 [NHÂN VIÊN] (`12t`): *"Hành chần năm nghìn, nước béo năm nghìn. Tổng bốn lăm ạ."*
- L7 [BỐ LÉ] (`17t`): *"Thế bát thường không hành, không nước béo thì trừ mười nghìn, còn hai lăm đúng không?"*
- L8 [NHÂN VIÊN] (`15t`): *"Thôi, em tặng anh đĩa hành. Anh ngồi xuống đi kẻo khách khác nghe thấy."*

### `CAL-MS-08` — Hộp Bánh Trên Bàn (`45 tiếng` | `5 lượt` | `ESTIMATED TIMING: 20.8s`)
- L1 [BỐ LÉ] (`9t`): *"Đừng mở. Hộp kim chỉ của mẹ mày đấy."*
- L2 [CU LƯƠN] (`8t`): *"Kim chỉ hôm nay giòn phết bố ạ."*
- L3 [BỐ LÉ] (`7t`): *"Bánh thật à? Đưa bố một cái."*
- L4 [MẸ LÉ] (`8t`): *"Ai mở hộp bánh cúng của mẹ thế?!"*
- L5 [CU LƯƠN] (`13t`): *"Con bảo hộp kim chỉ mà bố cứ đòi mở kiểm tra ạ."*

### `CAL-MS-09` — Đôi Tất Thủng (`36 tiếng` | `5 lượt` | `ESTIMATED TIMING: 18.7s`)
- L1 [BÁC TÁM] (`12t`): *"Vào nhà đi chú. Bỏ giày ngoài thềm nhé, bác mới lau."*
- L2 [BỐ LÉ] (`7t`): *"Vâng, nhà bác lúc nào cũng sạch."*
- L3 [BÁC TÁM] (`5t`): *"Chân chú làm sao thế?"*
- L4 [BỐ LÉ] (`6t`): *"À, cháu hơi lạnh bàn chân."*
- L5 [BÁC TÁM] (`6t`): *"Đi dép này vào cho ấm."*

### `CAL-MS-10` — Hôm Nay Cháu Mời (`66 tiếng` | `7 lượt` | `ESTIMATED TIMING: 24.2s`)
- L1 [BỐ LÉ] (`8t`): *"Bác cất ví đi! Hôm nay cháu mời."*
- L2 [NHÂN VIÊN] (`10t`): *"Dạ hai ly của anh hết sáu mươi nghìn ạ."*
- L3 [BỐ LÉ] (`11t`): *"Giờ ai dùng tiền mặt nữa. Cho anh mã chuyển khoản."*
- L4 [BỐ LÉ] (`8t`): *"Mạng quán em yếu quá, không quay được."*
- L5 [NHÂN VIÊN] (`12t`): *"Dạ Wi-Fi quán em mở sẵn, không có mật khẩu ạ."*
- L6 [BỐ LÉ] (`6t`): *"À, máy anh vừa sập nguồn."*
- L7 [BÁC TÁM] (`11t`): *"Thôi để bác trả. Mạng quán này đúng là yếu thật."*

### `CAL-MS-11` — Tấm Thiệp Trên Bàn (`93 tiếng` | `8 lượt` | `ESTIMATED TIMING: 29.4s`)
- L1 [BỐ LÉ] (`17t`): *"Nhà ông Hùng mời tân gia. Để xem năm ngoái ông ấy mừng nhà mình bao nhiêu."*
- L2 [CU LƯƠN] (`6t`): *"Ghi ba trăm nghìn này bố."*
- L3 [BỐ LÉ] (`10t`): *"Ba trăm, nhưng dắt theo tận bốn người ăn cỗ."*
- L4 [CU LƯƠN] (`8t`): *"Thế mai nhà mình đi mấy người ạ?"*
- L5 [BỐ LÉ] (`18t`): *"Mừng đúng ba trăm. Nhưng mai kéo cả ông nội, bố, mẹ với mày đi cho hòa vốn!"*
- L6 [CU LƯƠN] (`11t`): *"Thế con nhịn ăn sáng từ bây giờ luôn nhé bố!"*
- L7 [MẸ LÉ] (`14t`): *"Thiệp này mời nhà bác Tám. Người ta nhét nhầm khe cổng nhà mình."*
- L8 [CU LƯƠN] (`9t`): *"Thế mai con có được ăn sáng không bố?"*

### `CAL-MS-01` — Kiểu Nào Cũng Đẹp (`42 tiếng` | `7 lượt` | `ESTIMATED TIMING: 14.9s`)
- L1 [BÀ HÀNG XÓM] (`10t`): *"Chú chụp hộ chị kiểu nào nhìn gọn người nhé."*
- L2 [BỐ LÉ] (`5t`): *"Đứng dịch sang trái. Nữa."*
- L3 [BÀ HÀNG XÓM] (`4t`): *"Hết đường rồi chú."*
- L4 [BỐ LÉ] (`6t`): *"Hóp bụng. Nín thở. Giữ nguyên."*
- L5 [MẸ LÉ] (`8t`): *"Chậu lan nhà mình lên hình đẹp phết."*
- L6 [BÀ HÀNG XÓM] (`3t`): *"Thế chị đâu?"*
- L7 [BỐ LÉ] (`6t`): *"Góc trái kìa. Gọn hẳn luôn."*

### `CAL-MS-02` — Hàng Xóm Giúp Nhau (`64 tiếng` | `8 lượt` | `ESTIMATED TIMING: 20.5s`)
- L1 [BÀ HÀNG XÓM] (`10t`): *"Chú bê hộ chị chậu này lên tầng ba tí."*
- L2 [BỐ LÉ] (`5t`): *"Bảy chục cân đấy chị."*
- L3 [BÀ HÀNG XÓM] (`11t`): *"Đàn ông sức dài vai rộng, hàng xóm ai tính công."*
- L4 [BỐ LÉ] (`9t`): *"Chuẩn. Thằng cu nhà em đang cần kèm Toán."*
- L5 [BÀ HÀNG XÓM] (`3t`): *"Liên quan gì?"*
- L6 [BỐ LÉ] (`13t`): *"Chị từng làm kế toán mà. Hàng xóm giúp nhau, ai tính công."*
- L7 [CU LƯƠN] (`8t`): *"Bác ơi, ba cộng bảy bằng mấy ạ?"*
- L8 [BÀ HÀNG XÓM] (`5t`): *"Cũng nhẹ, tự bê được."*

### `CAL-MS-03` — Đôi Dép Kỷ Niệm (`64 tiếng` | `7 lượt` | `ESTIMATED TIMING: 21.7s`)
- L1 [CU LƯƠN] (`11t`): *"Ông ơi, dép hỏng rồi. Mua con đôi siêu nhân nhé."*
- L2 [ÔNG NỘI] (`5t`): *"Đưa đây. Năm phút xong."*
- L3 [CU LƯƠN] (`13t`): *"Đứt cả đế, mà chân con lớn lên cỡ ba sáu rồi ông."*
- L4 [ÔNG NỘI] (`4t`): *"Ba sáu rồi à?"*
- L5 [CU LƯƠN] (`9t`): *"Vâng! Bạn con đi dép siêu nhân hết rồi."*
- L6 [ÔNG NỘI] (`7t`): *"May quá. Ông tính sẵn cả rồi."*
- L7 [ÔNG NỘI] (`15t`): *"Năm ngoái giảm giá, ông mua đủ cỡ. Xỏ đi, không sợ chật nữa nhé."*

### `CAL-MS-04` — Ai Cầm Chìa Khóa? (`45 tiếng` | `8 lượt` | `ESTIMATED TIMING: 18.0s`)
- L1 [MẸ LÉ] (`4t`): *"Chìa khóa đâu anh?"*
- L2 [BỐ LÉ] (`4t`): *"Đưa em rồi mà."*
- L3 [MẸ LÉ] (`9t`): *"Đưa lúc nào? Lúc ra khỏi cửa anh khóa."*
- L4 [CU LƯƠN] (`2t`): *"Bố ơi—"*
- L5 [BỐ LÉ] (`6t`): *"Người lớn đang nói chuyện, im!"*
- L6 [MẸ LÉ] (`7t`): *"Anh lại để quên trong nhà rồi!"*
- L7 [BỐ LÉ] (`8t`): *"Không thể. Thôi để gọi thợ phá khóa."*
- L8 [CU LƯƠN] (`5t`): *"Nãy bố bảo im mà."*

### `CAL-MS-05` — Trưa Mất Điện (`53 tiếng` | `6 lượt` | `ESTIMATED TIMING: 22.7s`)
- L1 [BỐ LÉ] (`11t`): *"Mất điện mà cứ ngồi phẩy thế mỏi tay không bác?"*
- L2 [BÁC TÁM] (`12t`): *"Quạt kia được mấy phút. Ngồi đây đón gió trời sướng hơn."*
- L3 [BÁC TÁM] (`3t`): *"Mát không chú?"*
- L4 [BỐ LÉ] (`7t`): *"Quạt xịn nó chạy êm. Gió nhẹ."*
- L5 [BÁC TÁM] (`5t`): *"Ừ. Ngoài này mát thật."*
- L6 [MẸ LÉ] (`15t`): *"Có điện từ năm phút trước rồi. Hai ông phơi nắng ngoài đấy làm gì?"*

### `CAL-MS-06` — Công Quét Sân (`66 tiếng` | `7 lượt` | `ESTIMATED TIMING: 22.2s`)
- L1 [CU LƯƠN] (`10t`): *"Mẹ ơi, con quét xong sân rồi. Hai chục nhé."*
- L2 [MẸ LÉ] (`2t`): *"Ai thuê?"*
- L3 [CU LƯƠN] (`14t`): *"Con tự làm cho mẹ đỡ mệt. Tính giá người nhà hai chục thôi."*
- L4 [MẸ LÉ] (`8t`): *"Hợp lý. Tự giác thế mẹ trả luôn."*
- L5 [MẸ LÉ] (`16t`): *"Cơm trưa ba chục. Giặt quần áo hai chục. Tính giá người nhà năm chục thôi."*
- L6 [CU LƯƠN] (`7t`): *"Con còn nợ mẹ ba chục ạ?"*
- L7 [MẸ LÉ] (`9t`): *"Đúng rồi. Lau nốt cái bàn trừ mười nghìn."*
