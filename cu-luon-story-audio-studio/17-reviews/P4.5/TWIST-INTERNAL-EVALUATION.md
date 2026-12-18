# TWIST INTERNAL EVALUATION — ĐÁNH GIÁ NỘI BỘ 12 ĐOẠN TWIST & PAYOFF (P4.5)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** Producer/Reviewer đã tự dự đoán trên [TWIST-PREDICTION-TEST.md](TWIST-PREDICTION-TEST.md) và đọc xong [TWIST-BLIND-TEST.md](TWIST-BLIND-TEST.md).
- **Nguyên tắc tự kiểm định:** Ghi rõ nhược điểm thực tế và vị trí có nguy cơ bị đoán trước của từng đoạn; không tự động chấm toàn bộ `PASS`; không khẳng định tuyệt đối về mức độ khó đoán và không tự bịa tỷ lệ khán giả đoán đúng.

---

## 1. Bảng ánh xạ `TWT-01`..`TWT-12` & `PT-01`..`PT-06`

| Mã Blind | Mã dự đoán | Idea ID | Phiên bản | Cơ chế `TW` chính | Chi tiết gieo trước | Loại điểm kết |
| :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| `TWT-01` | `PT-03` | `CL-IDEA-0047` | `A` *(tự nhiên)* | `TW01` | Nhân Viên bình tĩnh không giữ khách | Đảo ngược kỳ vọng mặc cả, đóng gọn bằng bịch đã gói sẵn. |
| `TWT-02` | `PT-05` | `CL-IDEA-0035` | `B` *(đảo chiều)* | `TW08`, `TW02` | Vạch gạch hoa ngay cửa bếp Mẹ Lé đang lau | Bố Lé lén gạt dép bị Mẹ Lé bắt tại trận; Cu Lươn không mách. |
| `TWT-03` | `PT-04` | `CL-IDEA-0058` | `B` *(đảo chiều)* | `TW07`, `TW08` | Ông Nội chưa bấm dừng nút quay đỏ | Bố Lé tưởng xong buột miệng chê bố -> lọt thẳng vào clip đang quay. |
| `TWT-04` | `PT-02` | `CL-IDEA-0045` | `A` *(tự nhiên)* | `TW01`, `TW05` | Chênh lệch giá khai 100k vs giá trả 300k | Bố Lé cuống quá tự khai *"bán ba trăm là lỗ bảy trăm"* (bằng chứng trực tiếp). |
| `TWT-05` | `PT-01` | `CL-IDEA-0057` | `A` *(tự nhiên)* | `TW04` | Bố Lé nhắc con *"tí mẹ ra thu máy"* khi chính mình đang dán mắt vào máy | Cu Lươn cất máy kịp, Mẹ Lé thu đúng máy của Bố Lé. |
| `TWT-06` | `PT-06` | `CL-IDEA-0059` | `B` *(đảo chiều)* | `TW03`, `TW08` | Hộp bánh đặc sản có tem tên dưới đáy | Hóa ra chính hộp bánh hôm qua Bà Hàng Xóm biếu nhà Mẹ Lé. |
| `TWT-07` | `PT-05` | `CL-IDEA-0035` | `A` *(tự nhiên)* | `TW04` | Nồi canh tràn buộc Bố Lé đạp vội dép nhảy vào sàn sạch | Cu Lươn không hỏi mồi trước, chỉ lặng lẽ dựng sẵn cây chổi rồi đi vào. |
| `TWT-08` | `PT-03` | `CL-IDEA-0047` | `B` *(đảo chiều)* | `TW07` | Hai hàng sát vách có túi nho giống hệt | Hàng bên kia cùng nhà Nhân Viên; bà quên trả tiền túi vừa cầm sang. |
| `TWT-09` | `PT-02` | `CL-IDEA-0045` | `B` *(đảo chiều)* | `TW08`, `TW06` | Chiếc hộp giấy đựng cần đặt sẵn trên bàn từ đầu cảnh | Mẹ Lé lật mặt sau hộp đọc tờ hóa đơn `990k`; Bác Tám xác nhận đã cố cứu mặt mũi. |
| `TWT-10` | `PT-04` | `CL-IDEA-0058` | `A` *(tự nhiên)* | `TW07` | Ông Nội nghiêm túc đếm giây đỏ trên màn hình | Ông Nội cố tình quay phim để lát cắt ảnh đẹp, không phải bấm nhầm vì lú. |
| `TWT-11` | `PT-06` | `CL-IDEA-0059` | `A` *(tự nhiên)* | `TW01` | Miệng xua tay nhưng tay kia đỡ sẵn quai túi | Mẹ Lé vờ mang về -> Bà Hàng Xóm giữ chặt ngay quai túi. |
| `TWT-12` | `PT-01` | `CL-IDEA-0057` | `B` *(đảo chiều)* | `TW02`, `TW08` | Màn hình điện thoại Bố Lé đang mở giỏ hàng cần câu | Mẹ Lé biết sẵn nhờ Cu Lươn "gửi nhầm" link bài giảng, bóc thẳng đơn cần câu 10h đêm. |

---

## 2. Tự kiểm định `T01`–`T15` & Điểm yếu thực tế từng đoạn

*(Chú thích: `OK` = đạt ở cấp độ kịch bản chữ; `WARN` = có rủi ro bị đoán trước, phụ thuộc góc máy hoặc điểm yếu cần Producer đánh giá. Không tự chấm toàn bộ `PASS`).*

| Mã | `T01` Hook | `T02` Trả hứa | `T03` Dễ đoán | `T04` Gieo dấu | `T05` Logic | `T06` Đủ tin | `T07` Động cơ | `T08` Bỏ cuối | `T09` Tin mới | `T10` Không giải | `T11` Đúng Bible | `T12` Không lặp | `T13` Xem lại | `T14` Không lố | `T15` Bỏ twist | Điểm yếu thực tế / Nguy cơ cần lưu ý |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| `TWT-01` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Khán giả quen mô-típ mặc cả có thể đoán Bà Hàng Xóm sẽ quay lại mua; sức nặng nằm ở cú *"em gói sẵn rồi ạ"*. |
| `TWT-02` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T04`/`T08`: Cần cho thấy Mẹ Lé đang cầm chổi lau gần cửa bếp từ đầu để cú bắt lỗi không đột ngột; câu cuối của Cu Lươn cần cân nhắc xem bỏ đi có gọn hơn không. |
| `TWT-03` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | Nhịp chuyển từ lúc Cu Lươn báo *"quay phim"* tới câu lẩm bẩm của Bố Lé phải đủ tự nhiên kẻo thấy Bố Lé phản ứng hơi vội. |
| `TWT-04` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Khi Bác Tám nâng lên 300k, người xem tinh ý có thể đoán Bố Lé sắp lỡ miệng; bù lại bằng chứng *"lỗ bảy trăm"* giải quyết dứt điểm lỗi logic của `CBT-09`. |
| `TWT-05` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Kết tự nhiên khá dễ đoán khi nghe tiếng bước chân Mẹ Lé; giữ được duyên nhờ câu chống chế *"xem thời sự"* ở cuối. |
| `TWT-06` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` | `OK` | `T04`/`T14`: Nếu không có cận cảnh hộp bánh đẹp/có tem ở lượt 3 thì cú lật hộp quay vòng hơi mạnh tay với chất đời thường; dài sát trần `25s` (`~24s`). |
| `TWT-07` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Đã bỏ câu hỏi mồi nhưng mô-típ *"tự phá luật của mình"* vẫn dễ được người xem dự đoán một phần; ăn điểm ở nhịp câm dựng chổi gọn của Cu Lươn. |
| `TWT-08` | `OK` | `OK` | `OK` | `WARN` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` | `OK` | `T04`/`T05`/`T14`: Chi tiết *"quên trả tiền"* ở hàng bên kia có rủi ro khiến Bà Hàng Xóm trông hơi quá đà (cầm đồ chưa trả tiền); cần diễn rõ kiểu cầm sang so giá chứ không phải ăn cắp. |
| `TWT-09` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T08`: 10 lượt thoại dày (`~23s`); câu cuối của Bác Tám tạo thông tin mới về động cơ nhưng cần kiểm tra thực tế xem cắt ngay sau câu Mẹ Lé đọc hóa đơn `990k` có gắt hơn không. |
| `TWT-10` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Khán giả dễ đoán Ông Nội bấm nhầm quay phim; điểm gỡ lại là Ông Nội cố tình quay để cắt ảnh đẹp (giữ đúng Character Bible không đồng nhất tuổi già với lú lẫn). |
| `TWT-11` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T03`: Tình huống đời thường rất quen nên dễ đoán Bà Hàng Xóm sẽ giữ túi lại; giá trị nằm ở nhịp giữ quai túi và câu chốt khô của Mẹ Lé. |
| `TWT-12` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `T04`: Chi tiết *"nãy con gửi nhầm link bài"* xuất hiện ở câu cuối chưa được gieo hình ảnh trước đó; nếu thêm 1 nhịp Cu Lươn bấm gửi máy ở lượt 2 sẽ chặt hơn. |

---

## 3. Nguồn phân bổ mốc thời gian (Timestamp Source cho Timing Sensitivity Tool)

*(Khớp 100% tên nhân vật và lời thoại với [TWIST-BLIND-TEST.md](TWIST-BLIND-TEST.md); kiểm định 3 mức `3.2 / 3.4 / 3.6 tiếng/s` bằng `16-tools/hook_timing_calculator.py --mode twist`).*

<!-- TIMING_SOURCE_START -->
## `TWT-01`
- `0.0–1.9s` | **Bà Hàng Xóm:** *(chỉ túi nho)* Tám chục bán không cô?
- `1.9–5.6s` | **Nhân Viên:** *(cười tươi)* Dạ nho nhập đúng một trăm, em không bớt được ạ.
- `5.6–8.1s` | **Bà Hàng Xóm:** *(đặt túi nho xuống, quay lưng bước chậm ra cửa rồi ngoái lại)* Đắt quá, tôi sang hàng bên kia.
- `8.1–10.3s` | **Nhân Viên:** *(cười vẫy tay cực lễ phép)* Dạ bác đi thong thả ạ!
- `10.3–13.1s` | **Bà Hàng Xóm:** *(khựng lại ngay bậc cửa, ngó ra đường hai giây rồi lặng lẽ quay vào đặt tờ một trăm lên quầy)* Hàng bên kia nghỉ. Gói tôi túi này.
- `13.1–15.3s` | **Nhân Viên:** *(đã bỏ sẵn túi nho vào bịch từ nãy, đưa ra)* Dạ em gói sẵn rồi ạ.

## `TWT-02`
- `0.0–4.0s` | **Bố Lé:** *(chỉ vạch gạch hoa)* Từ nay ai để dép lệch vạch này thì tự quét sân!
- `4.0–5.5s` | **Cu Lươn:** *(đang ngồi buộc dây giày, gật đầu bình thường)* Vâng, con nhớ rồi.
- `5.5–8.6s` | **Mẹ Lé:** *(gọi vọng từ trong bếp)* Anh ơi, nồi canh sôi tràn bếp rồi kìa!
- `8.6–10.2s` | **Bố Lé:** *(hốt hoảng đạp vội gót dép nhảy thẳng vào sàn nhà sạch, làm hai chiếc dép văng xiên xẹo ra ngoài vạch gạch)*
- `10.2–11.8s` | **Bố Lé:** *(tắt bếp quay ra thấy dép lệch, lén dùng mũi chân gạt thẳng lại rồi ho khẽ quay vào phòng)*
- `11.8–16.2s` | **Mẹ Lé:** *(đứng ngay sau cửa chìa cây chổi ra)* Dép anh đá lệch từ nãy, còn vạch gạch đó em vừa lau xong.
- `16.2–19.6s` | **Cu Lươn:** *(ngồi trên ghế ngẩng lên rất ngoan)* Con không mách đâu, tại mẹ đứng ngay cửa bếp.

## `TWT-03`
- `0.0–1.5s` | **Bố Lé:** *(cười cứng hàm)* Xong chưa bố ơi?
- `1.5–4.0s` | **Ông Nội:** *(nheo mắt nhìn màn hình cực nghiêm túc)* Đứng yên! Đang đếm đến sáu rồi!
- `4.0–6.8s` | **Mẹ Lé:** *(giữ nguyên nụ cười)* Chụp ảnh mà hẹn giờ lâu thế ạ?
- `6.8–9.0s` | **Ông Nội:** *(giữ chắc máy)* Bảy... tám... chín... cười tươi lên!
- `9.0–11.5s` | **Cu Lươn:** *(chạy lại ngó màn hình, khựng lại)* Ông ơi, ông bấm quay phim rồi!
- `11.5–14.0s` | **Bố Lé:** *(thở phào xoa má, lẩm bẩm)* Mỏi hết hàm, tưởng ông biết chụp...
- `14.0–17.7s` | **Ông Nội:** *(vẫn chưa bấm dừng, bình thản xoay màn hình lại)* Đấy, câu nói xấu bố vừa vào hết tiếng rồi nhé.

## `TWT-04`
- `0.0–2.2s` | **Bác Tám:** *(mắt sáng, cười tủm)* Cần xịn thế! Bao nhiêu chú?
- `2.2–4.1s` | **Bố Lé:** *(liếc Mẹ Lé, hạ giọng)* Thanh lý, trăm nghìn thôi.
- `4.1–6.0s` | **Bác Tám:** *(đặt tiền lên bàn, tỉnh bơ)* Hai trăm, để bác nhé!
- `6.0–7.9s` | **Mẹ Lé:** *(sáng mắt bước tới)* Bán luôn! Lãi hẳn trăm!
- `7.9–9.1s` | **Bố Lé:** *(ôm chặt cần vào ngực)* Không bán được!
- `9.1–11.3s` | **Bác Tám:** *(đặt thêm tờ nữa chồng lên)* Ba trăm. Chiều bác đi câu.
- `11.3–13.8s` | **Mẹ Lé:** *(chìa tay định cầm tiền)* Mua trăm bán ba trăm, tiếc gì?!
- `13.8–16.6s` | **Bố Lé:** *(toát mồ hôi lùi một bước, hạ giọng)* Bán ba trăm là lỗ bảy trăm đấy!
- `16.6–20.0s` | **Bác Tám:** *(Mẹ Lé dừng tay quay sang nhìn Bố Lé; Bác Tám lẳng lặng cất tiền)* Thôi bác về, vợ chồng chú bàn lãi lỗ nhé.

## `TWT-05`
- `0.0–3.4s` | **Bố Lé:** *(mắt vẫn dán màn hình, giọng nghiêm)* Cu Lươn, tắt máy đi ngủ! Xem nhiều hỏng mắt!
- `3.4–5.6s` | **Cu Lươn:** *(ngồi nguyên chỗ)* Con xem nốt hai phút ạ.
- `5.6–9.3s` | **Bố Lé:** *(không rời mắt khỏi màn hình)* Một phút cũng không! Tí mẹ ra thu máy đừng kêu!
- `9.3–10.9s` | **Cu Lươn:** *(nghe tiếng bước chân Mẹ Lé từ bếp đi ra, lập tức đặt gọn máy lên bàn mở vở ngồi thẳng lưng)*
- `10.9–13.4s` | **Mẹ Lé:** *(bước vào nhìn một giây rồi rút thẳng điện thoại trên tay Bố Lé)* Của anh hết hai phút rồi đấy.
- `13.4–15.9s` | **Bố Lé:** *(tay vẫn giơ không, mắt nhìn khoảng không)* Ơ, anh đang xem thời sự mà!

## `TWT-06`
- `0.0–3.7s` | **Bà Hàng Xóm:** *(xua tay)* Ôi khách sáo quá, nhà chị không ăn đồ ngọt đâu!
- `3.7–6.8s` | **Mẹ Lé:** *(mỉm cười)* Ít đường lắm chị, ăn với trà hợp lắm.
- `6.8–11.2s` | **Bà Hàng Xóm:** *(nhấc nhẹ túi bánh ước lượng)* Thôi chị ngại lắm... mà em mua hàng nào thế, hộp đẹp nhỉ?
- `11.2–13.4s` | **Mẹ Lé:** *(vờ kéo nhẹ quai túi lại)* Thế để em mang về ạ.
- `13.4–16.8s` | **Bà Hàng Xóm:** *(giữ chặt quai túi không buông)* Thôi nhận cho em vui... mà hộp này đắt không?
- `16.8–23.0s` | **Mẹ Lé:** *(cười nhẹ)* Không đắt đâu chị. Hộp này hôm qua chị biếu nhà em, chắc chị quên bóc tem tên dưới đáy.
- `23.0–24.6s` | **Bà Hàng Xóm:** *(lật đáy hộp bánh lên thấy mẩu tem tên mình, đứng hình)*

## `TWT-07`
- `0.0–4.0s` | **Bố Lé:** *(chỉ vạch gạch hoa)* Từ nay ai để dép lệch vạch này thì tự quét sân!
- `4.0–5.5s` | **Cu Lươn:** *(đang ngồi buộc dây giày, gật đầu bình thường)* Vâng, con nhớ rồi.
- `5.5–8.6s` | **Mẹ Lé:** *(gọi vọng từ trong bếp)* Anh ơi, nồi canh sôi tràn bếp rồi kìa!
- `8.6–10.2s` | **Bố Lé:** *(hốt hoảng đạp vội gót dép nhảy thẳng vào sàn nhà sạch, làm hai chiếc dép văng xiên xẹo ra ngoài vạch gạch)*
- `10.2–11.8s` | **Cu Lươn:** *(Bố Lé tắt bếp đi ra nhìn đôi dép nằm lệch; Cu Lươn đã dựng sẵn cây chổi ngay sát vạch gạch rồi lẳng lặng đi vào nhà không nói nửa lời)*
- `11.8–13.0s` | **Bố Lé:** *(nhìn cây chổi, thở dài cầm lên)* Ừ... thì quét.

## `TWT-08`
- `0.0–1.9s` | **Bà Hàng Xóm:** *(chỉ túi nho)* Tám chục bán không cô?
- `1.9–5.6s` | **Nhân Viên:** *(cười tươi)* Dạ nho nhập đúng một trăm, em không bớt được ạ.
- `5.6–8.1s` | **Bà Hàng Xóm:** *(đặt túi nho xuống, quay lưng bước chậm ra cửa rồi ngoái lại)* Đắt quá, tôi sang hàng bên kia.
- `8.1–10.3s` | **Nhân Viên:** *(cười vẫy tay cực lễ phép)* Dạ bác đi thong thả ạ!
- `10.3–14.7s` | **Bà Hàng Xóm:** *(đi ra ngoài lát sau quay lại, giơ túi nho y hệt)* Bên kia bán tám chục thật. Cô bán tôi thêm túi tám chục nhé?
- `14.7–20.3s` | **Nhân Viên:** *(nhìn túi nho trên tay bà, cười lễ phép)* Dạ hàng bên kia nhà em luôn ạ, mẹ em vừa nhắn bác quên trả tiền túi đấy.

## `TWT-09`
- `0.0–2.2s` | **Bác Tám:** *(mắt sáng, cười tủm)* Cần xịn thế! Bao nhiêu chú?
- `2.2–4.1s` | **Bố Lé:** *(liếc Mẹ Lé, hạ giọng)* Thanh lý, trăm nghìn thôi.
- `4.1–6.0s` | **Bác Tám:** *(đặt tiền lên bàn, tỉnh bơ)* Hai trăm, để bác nhé!
- `6.0–7.9s` | **Mẹ Lé:** *(sáng mắt bước tới)* Bán luôn! Lãi hẳn trăm!
- `7.9–9.1s` | **Bố Lé:** *(ôm chặt cần vào ngực)* Không bán được!
- `9.1–11.3s` | **Bác Tám:** *(đặt thêm tờ nữa chồng lên)* Ba trăm. Chiều bác đi câu.
- `11.3–13.8s` | **Mẹ Lé:** *(chìa tay định cầm tiền)* Mua trăm bán ba trăm, tiếc gì?!
- `13.8–16.6s` | **Bố Lé:** *(cắn răng giữ sĩ diện)* Cần này em hứa tặng ông anh rồi!
- `16.6–20.3s` | **Mẹ Lé:** *(bình tĩnh nhấc hộp đựng cần lật mặt sau)* Thế gửi em tờ hóa đơn chín trăm chín này nhé.
- `20.3–23.7s` | **Bác Tám:** *(bật cười đứng dậy)* Đấy, trả ba trăm cho đỡ ngại mà không chịu.

## `TWT-10`
- `0.0–1.5s` | **Bố Lé:** *(cười cứng hàm)* Xong chưa bố ơi?
- `1.5–4.0s` | **Ông Nội:** *(nheo mắt nhìn màn hình cực nghiêm túc)* Đứng yên! Đang đếm đến sáu rồi!
- `4.0–6.8s` | **Mẹ Lé:** *(giữ nguyên nụ cười)* Chụp ảnh mà hẹn giờ lâu thế ạ?
- `6.8–9.0s` | **Ông Nội:** *(giữ chắc máy)* Bảy... tám... chín... cười tươi lên!
- `9.0–12.1s` | **Cu Lươn:** *(chạy lại ngó màn hình, khựng lại)* Ông ơi, chấm đỏ là đang quay phim ạ.
- `12.1–16.5s` | **Ông Nội:** *(gật gù bình thản)* Ừ, biết rồi. Quay đỡ phải chụp lại, lát cắt ảnh đẹp thì lấy.
- `16.5–19.9s` | **Bố Lé:** *(xoa hai bên má)* Thế sao bố bắt cả nhà đứng im mười giây?!

## `TWT-11`
- `0.0–3.7s` | **Bà Hàng Xóm:** *(xua tay)* Ôi khách sáo quá, nhà chị không ăn đồ ngọt đâu!
- `3.7–6.8s` | **Mẹ Lé:** *(mỉm cười)* Ít đường lắm chị, ăn với trà hợp lắm.
- `6.8–11.2s` | **Bà Hàng Xóm:** *(nhấc nhẹ túi bánh ước lượng)* Thôi chị ngại lắm... mà em mua hàng nào thế, hộp đẹp nhỉ?
- `11.2–15.6s` | **Mẹ Lé:** *(vờ kéo nhẹ quai túi lại)* Thế chị không ăn ngọt thì em mang về cho ông nội vậy.
- `15.6–19.6s` | **Bà Hàng Xóm:** *(giữ chặt quai túi không buông)* Ấy khoan! Em mất công sang rồi, chị nhận cho em vui!
- `19.6–21.8s` | **Mẹ Lé:** *(buông tay, cười tỉnh bơ)* Vâng, miễn chị vui là được.

## `TWT-12`
- `0.0–3.4s` | **Bố Lé:** *(mắt vẫn dán màn hình, giọng nghiêm)* Cu Lươn, tắt máy đi ngủ! Xem nhiều hỏng mắt!
- `3.4–5.6s` | **Cu Lươn:** *(ngồi nguyên chỗ)* Con xem nốt hai phút ạ.
- `5.6–9.3s` | **Bố Lé:** *(không rời mắt khỏi màn hình)* Một phút cũng không! Tí mẹ ra thu máy đừng kêu!
- `9.3–10.9s` | **Cu Lươn:** *(nghe bước chân Mẹ Lé, cất máy mở vở cực nhanh; Mẹ Lé bước ra thu ngay điện thoại Bố Lé)*
- `10.9–12.8s` | **Bố Lé:** *(ấm ức chỉ sang con)* Nó vừa mới cất đấy!
- `12.8–17.5s` | **Mẹ Lé:** *(liếc màn hình máy Bố Lé)* Nó xem bài giảng, còn anh đang chốt đơn cần câu lúc mười giờ đêm.
- `17.5–21.2s` | **Cu Lươn:** *(gật đầu lễ phép)* Nãy con gửi nhầm link bài cho mẹ hỏi hộ ạ.
<!-- TIMING_SOURCE_END -->
