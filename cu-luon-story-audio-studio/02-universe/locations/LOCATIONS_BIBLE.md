# LOCATIONS BIBLE — HỆ THỐNG 10 BỐI CẢNH THƯỜNG XUYÊN (VŨ TRỤ CU LƯƠN)

- **Phiên bản:** `v1.0` (`PROPOSED` / `WAITING_APPROVAL` — chỉ mô tả ở tầng kể chuyện, **không thiết kế hình ảnh, không render, không tạo asset**).
- **Đối chiếu Animation Studio downstream (Read-Only):** Xác minh từ `vn-shorts-studio-pro-v1.0.0.zip` và skill cục bộ `/Users/an_xun_113/.gemini/config/skills/vu-tru-cu-luon/templates/` (`sets_culuon.js`, `set_phong_kham.js`, `set_tap_hoa_noel.js`).

---

## Bảng tóm tắt 10 bối cảnh & trạng thái Animation Studio

| Mã | Bối cảnh | Khả năng tái sử dụng | Trạng thái Animation Studio (Read-Only) |
| :-: | :--- | :---: | :--- |
| `LOC-01` | Nhà Cu Lươn (tổng thể) | Rất cao | **CÓ MỘT PHẦN** (`buildFamilyDiningSet`, `buildGrandpaBedroomSet` trong `sets_culuon.js`) |
| `LOC-02` | Phòng khách | Rất cao | **CÓ TƯƠNG ĐƯƠNG** (dùng chung không gian `buildFamilyDiningSet` trong `sets_culuon.js`; chưa tách phòng khách riêng) |
| `LOC-03` | Gian bếp | Cao | **CHƯA CÓ SẴN** (cần dựng mới ở downstream nếu tách khỏi bàn ăn) |
| `LOC-04` | Sân và cổng | Rất cao | **CÓ SẴN** (`buildAlleyGateSet` trong `sets_culuon.js`) |
| `LOC-05` | Đầu ngõ | Rất cao | **CÓ SẴN** (`buildAlleyGateSet` trong `sets_culuon.js`; thêm góc ngõ Noel `drawAlleyCornerNoelBg` trong `set_tap_hoa_noel.js`) |
| `LOC-06` | Nhà Bác Tám | Cao | **CHƯA CÓ SẴN** (chưa có nội thất nhà Bác Tám riêng; chỉ có thềm/ngõ chung) |
| `LOC-07` | Quán nước | Rất cao | **CHƯA CÓ SẴN** (cần dựng mới ở downstream cho quán trà đá / cà phê đầu ngõ) |
| `LOC-08` | Tiệm tạp hóa | Cao | **CÓ BIẾN THỂ** (`drawWideStorefrontNoel` trong `set_tap_hoa_noel.js` — biến thể Noel 2D Toon-Flat; bản ngày thường chưa tách riêng) |
| `LOC-09` | Chợ | Trung bình – Cao | **CHƯA CÓ SẴN** (cần dựng mới ở downstream) |
| `LOC-10` | Địa điểm dịch vụ | Rất cao | **CÓ MỘT PHẦN** (`buildBankLobbySet` trong `sets_culuon.js`, `buildHerbalClinicSet` trong `set_phong_kham.js`; các dịch vụ khác như quán phở, tiệm cắt tóc chưa có sẵn) |

---

## Chi tiết 10 bối cảnh (`LOC-01`..`LOC-10`)

### `LOC-01` — Nhà Cu Lươn (Tổng thể không gian gia đình)
- **Vai trò kể chuyện:** Không gian trung tâm của 4 thành viên gia đình (`Cu Lươn`, `Bố Lé`, `Mẹ Lé`, `Ông Nội`); nơi phơi bày sự tương phản giữa bộ mặt sĩ diện ngoài đường và thực tế chi tiêu trong nhà.
- **Nhân vật thường xuất hiện:** Cu Lươn, Bố Lé, Mẹ Lé, Ông Nội; thỉnh thoảng có Bà Hàng Xóm hoặc Bác Tám ghé cửa.
- **Mâu thuẫn có thể khai thác:** Quy tắc sinh hoạt gia đình, quỹ đen, phân công việc nhà, tiết kiệm điện/nước, kiểm tra bài vở.
- **Đạo cụ có giá trị gây cười:** Công tơ/điều khiển điều hòa, cuốn sổ ghi tiền mừng, hóa đơn tiền điện, chậu cây vỡ, thùng đồ tích trữ của Ông Nội.
- **Quan hệ với bối cảnh khác:** Bao trùm `LOC-02` (Phòng khách), `LOC-03` (Gian bếp) và nối trực tiếp ra `LOC-04` (Sân và cổng).
- **Khả năng tái sử dụng:** Rất cao — phù hợp hàng trăm tập gia đình.
- **Trạng thái Animation Studio:** `CÓ MỘT PHẦN` (`buildFamilyDiningSet` và `buildGrandpaBedroomSet` trong `sets_culuon.js`).

### `LOC-02` — Phòng khách
- **Vai trò kể chuyện:** "Sân khấu chính" cho các màn đối thoại ngắn 1 bối cảnh trong nhà — nơi giao thoa giữa TV của Ông Nội, bàn trà/bàn ăn của cả nhà và nơi tiếp khách ghé chơi.
- **Nhân vật thường xuất hiện:** Cu Lươn, Bố Lé, Mẹ Lé, Ông Nội (đủ 4 người hoặc cặp đôi 2–3 người).
- **Mâu thuẫn có thể khai thác:** Tranh điều khiển TV (`GOLD-01`), hộp bánh quy sắt đựng kim chỉ (`CAL-MS-08`), tính tiền công quét sân (`CAL-MS-06`), mở tủ kho dép tổ ong (`CAL-MS-03`), đọc thiệp mời tân gia (`CAL-MS-11`).
- **Đạo cụ có giá trị gây cười:** Điều khiển TV, hộp bánh quy sắt màu xanh, tủ gỗ cũ của Ông Nội, tờ 20k trên bàn, phong bì thiệp đỏ & sổ ghi mừng.
- **Quan hệ với bối cảnh khác:** Nối thẳng vào `LOC-03` (Gian bếp — Mẹ Lé bước từ bếp ra ở `CAL-MS-08`) và nhìn thẳng ra `LOC-04` (Sân và cổng).
- **Khả năng tái sử dụng:** Rất cao — bối cảnh tiết kiệm chi phí nhất cho Shorts 15–30s.
- **Trạng thái Animation Studio:** `CÓ TƯƠNG ĐƯƠNG` (`buildFamilyDiningSet` trong `sets_culuon.js` có bàn ăn/phòng sinh hoạt chung; chưa tách set phòng khách có sofa/TV riêng).

### `LOC-03` — Gian bếp
- **Vai trò kể chuyện:** Không gian "lãnh địa" của Mẹ Lé — nơi diễn ra chuyện cơm nước, rửa bát, bóc mẽ đồ ăn thừa, hộp bánh cúng và các pha lén ăn vụng.
- **Nhân vật thường xuất hiện:** Mẹ Lé (chủ đạo), Cu Lươn, Bố Lé; thỉnh thoảng Ông Nội.
- **Mâu thuẫn có thể khai thác:** Đùn đẩy rửa bát (`GOLD-02`), phát hiện mùi đồ nướng ngoài quán (`CAL-PP-01`), chia thức ăn, đồ gia dụng Mẹ Lé mua giảm giá.
- **Đạo cụ có giá trị gây cười:** Đống bát chưa rửa, tủ lạnh, hộp đựng đồ thừa, nồi cơm, đồ gia dụng khuyến mãi, gói khăn lạnh rơi trên bàn.
- **Quan hệ với bối cảnh khác:** Kề sát `LOC-02` (Phòng khách), giúp Mẹ Lé xuất hiện đúng lúc ở góc cửa mà không cần chuyển cảnh.
- **Khả năng tái sử dụng:** Cao.
- **Trạng thái Animation Studio:** `CHƯA CÓ SẴN` (cần dựng mới nếu cần góc bếp riêng ngoài bàn ăn `buildFamilyDiningSet`).

### `LOC-04` — Sân và cổng
- **Vai trò kể chuyện:** Vùng biên giữa "trong nhà" và "ngoài xóm" — nơi xảy ra các pha khóa cửa quên chìa, hàng xóm ghé cổng nhờ vả, khoe chậu lan hoặc chụp ảnh.
- **Nhân vật thường xuất hiện:** Bố Lé, Mẹ Lé, Cu Lươn, Bà Hàng Xóm, Bác Tám.
- **Mâu thuẫn có thể khai thác:** Quên chìa khóa cổng (`CAL-MS-04`), chụp ảnh áo dài vướng chậu lan (`CAL-MS-01`), nhờ bê chậu cây 70kg (`CAL-MS-02`), đỗ xe chắn cổng (`CAL-HK-04`), nhét nhầm thiệp qua khe cổng.
- **Đạo cụ có giá trị gây cười:** Chùm chìa khóa, chậu lan mới mua, chậu cây xi măng 70kg, khe cổng sắt, xe máy dựng chắn lối.
- **Quan hệ với bối cảnh khác:** Cầu nối trực tiếp giữa `LOC-01` (Nhà Cu Lươn) và `LOC-05` (Đầu ngõ).
- **Khả năng tái sử dụng:** Rất cao.
- **Trạng thái Animation Studio:** `CÓ SẴN` (`buildAlleyGateSet` trong `sets_culuon.js`).

### `LOC-05` — Đầu ngõ
- **Vai trò kể chuyện:** "Quảng trường thu nhỏ" của xóm — nơi tin đồn lan nhanh, nơi sĩ diện được đem ra so đo công khai giữa các nhà.
- **Nhân vật thường xuất hiện:** Bố Lé, Bác Tám, Bà Hàng Xóm, Ông Nội, Cu Lươn.
- **Mâu thuẫn có thể khai thác:** Mất điện trưa hè thi gan chịu nóng (`CAL-MS-05`), tranh ghế mát gốc cây (`CAL-PP-10`), khoe xe mới/đồ mới, hỏi thăm lương thưởng (`CAL-PP-07`).
- **Đạo cụ có giá trị gây cười:** Quạt tích điện mini, tờ bìa cát-tông, ghế nhựa dưới gốc cây, chiếc lá khô giả kiến lửa, bảng thông báo tổ dân phố.
- **Quan hệ với bối cảnh khác:** Nối `LOC-04` (Sân và cổng), `LOC-06` (Nhà Bác Tám), `LOC-07` (Quán nước) và `LOC-08` (Tiệm tạp hóa).
- **Khả năng tái sử dụng:** Rất cao.
- **Trạng thái Animation Studio:** `CÓ SẴN` (`buildAlleyGateSet` trong `sets_culuon.js`; có thêm biến thể góc ngõ Noel `drawAlleyCornerNoelBg` trong `set_tap_hoa_noel.js`).

### `LOC-06` — Nhà Bác Tám
- **Vai trò kể chuyện:** "Sân nhà" của Bác Tám — nơi Bố Lé sang chơi, mượn đồ, ăn ké hoặc dễ gặp sự cố mất mặt trước chủ nhà lọc lõi.
- **Nhân vật thường xuất hiện:** Bác Tám (chủ nhà), Bố Lé, Cu Lươn, Bà Hàng Xóm.
- **Mâu thuẫn có thể khai thác:** Cởi giày ngoài thềm lộ đôi tất thủng (`CAL-MS-09`), sang hỏi thăm sức khỏe đúng giờ cơm (`GOLD-03`), mượn thang/kìm bị nhắc nợ cũ (`CAL-HK-02`).
- **Đạo cụ có giá trị gây cười:** Thềm gạch mới lau, đôi dép đi trong nhà, bộ ấm trà, mâm cơm đang ăn dở, tủ đồ nghề (thang, kìm).
- **Quan hệ với bối cảnh khác:** Nằm ngay trong cùng con ngõ với `LOC-04` và `LOC-05`.
- **Khả năng tái sử dụng:** Cao.
- **Trạng thái Animation Studio:** `CHƯA CÓ SẴN` (chưa có template nội thất/thềm nhà Bác Tám riêng trong `templates/`).

### `LOC-07` — Quán nước (Trà đá / Cà phê đầu ngõ)
- **Vai trò kể chuyện:** Nơi gặp gỡ xã giao có tính tiền — đất diễn lý tưởng cho các màn tranh trả tiền sĩ diện, thanh toán QR, và chém gió thời sự.
- **Nhân vật thường xuất hiện:** Bố Lé, Bác Tám, Nhân Viên; thỉnh thoảng Bà Hàng Xóm hoặc Ông Nội.
- **Mâu thuẫn có thể khai thác:** Vỗ ngực mời nước rồi thiếu số dư (`CAL-MS-10`), xin thêm trà đá/Wi-Fi, tranh luận giá cả.
- **Đạo cụ có giá trị gây cười:** Mã QR để bàn, điện thoại hiện thông báo lỗi màu đỏ, ví mỏng còn hai tờ 5 nghìn, hóa đơn, ly trà đá/cà phê.
- **Quan hệ với bối cảnh khác:** Nằm ngay sát `LOC-05` (Đầu ngõ), kết nối dễ với `LOC-10` (Địa điểm dịch vụ).
- **Khả năng tái sử dụng:** Rất cao.
- **Trạng thái Animation Studio:** `CHƯA CÓ SẴN` (cần dựng mới ở downstream).

### `LOC-08` — Tiệm tạp hóa
- **Vai trò kể chuyện:** Điểm mua bán đồ lặt vặt hằng ngày của cả xóm — nơi diễn ra mặc cả nhỏ, mua chịu, đổi tiền lẻ, khuyến mãi và quà vặt của Cu Lươn.
- **Nhân vật thường xuất hiện:** Cu Lươn, Bố Lé, Mẹ Lé, Bà Hàng Xóm, Nhân Viên (hoặc chủ tiệm theo `TEMPORARY ROLE`).
- **Mâu thuẫn có thể khai thác:** Mua chịu ghi sổ, săn hàng khuyến mãi, mua quà vặt giấu mẹ, kiểm tra hạn sử dụng.
- **Đạo cụ có giá trị gây cười:** Quầy bánh kẹo, biển khuyến mãi chữ nhỏ, sổ ghi nợ, cân nhỏ, túi nilon.
- **Quan hệ với bối cảnh khác:** Nằm ở khu vực `LOC-05` (Đầu ngõ).
- **Khả năng tái sử dụng:** Cao.
- **Trạng thái Animation Studio:** `CÓ BIẾN THỂ` (`set_tap_hoa_noel.js` có `drawWideStorefrontNoel` phong cách 2D Toon-Flat bản Noel; bản ngày thường chưa tách riêng).

### `LOC-09` — Chợ
- **Vai trò kể chuyện:** Sân chơi của Mẹ Lé, Bà Hàng Xóm và Bố Lé khi đi mua thực phẩm — nơi mặc cả từng bó hành, quả ớt, so giá và thử độ khéo ăn nói.
- **Nhân vật thường xuất hiện:** Mẹ Lé, Bà Hàng Xóm, Bố Lé, Nhân Viên (vai người bán hàng `TEMPORARY ROLE`).
- **Mâu thuẫn có thể khai thác:** Xin thêm hành ớt quá đà (`CAL-PP-04`), cân điêu/cân đủ, tranh đồ giảm giá cuối buổi, gặp hàng xóm giữa chợ.
- **Đạo cụ có giá trị gây cười:** Cân đồng hồ, mớ rau/hành lá, túi đi chợ, tờ tiền lẻ, biển giảm giá viết tay.
- **Quan hệ với bối cảnh khác:** Kết nối trực tiếp về `LOC-03` (Gian bếp) khi mang đồ về nhà.
- **Khả năng tái sử dụng:** Trung bình – Cao.
- **Trạng thái Animation Studio:** `CHƯA CÓ SẴN` (cần dựng mới ở downstream).

### `LOC-10` — Địa điểm dịch vụ (Quán phở, Ngân hàng, Tiệm cắt tóc, Phòng khám...)
- **Vai trò kể chuyện:** Không gian mở rộng không giới hạn cho `CL-CHR-007` (Nhân Viên — Mô hình B `TEMPORARY ROLE`) đối đầu với sự khôn vặt/sĩ diện của cư dân Xóm Ai Cũng Khôn.
- **Nhân vật thường xuất hiện:** Nhân Viên (`CL-CHR-007` chủ đạo), Bố Lé, Mẹ Lé, Cu Lươn, Bác Tám, Ông Nội, Bà Hàng Xóm.
- **Mâu thuẫn có thể khai thác:** Đấu khẩu bảng giá phở (`CAL-MS-07`), cắt tóc đòi giống ảnh diễn viên (`CAL-PP-09`), đọc nhầm biển khuyến mãi chữ nhỏ (`CAL-HK-10`), giao dịch quầy ngân hàng.
- **Đạo cụ có giá trị gây cười:** Bảng giá niêm yết, quyển sổ order, biển khuyến mãi chữ nhỏ, ảnh mẫu tóc, quầy giao dịch/máy tính tiền.
- **Quan hệ với bối cảnh khác:** Nằm ngoài phạm vi ngõ xóm, tạo sự đổi gió thị giác sau chuỗi tập diễn ra trong nhà.
- **Khả năng tái sử dụng:** Rất cao (mỗi dịch vụ là một tập mới dùng chung rig `teller`).
- **Trạng thái Animation Studio:** `CÓ MỘT PHẦN` (`buildBankLobbySet` trong `sets_culuon.js` và `buildHerbalClinicSet` trong `set_phong_kham.js`; quán phở, tiệm cắt tóc chưa có sẵn).
