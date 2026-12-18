# DIALOGUE INTERNAL EVALUATION — ĐÁNH GIÁ NỘI BỘ 10 ĐOẠN THOẠI (P4.3)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** Producer đã đọc xong [PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md) và [CHARACTER-VOICE-BLIND-TEST.md](CHARACTER-VOICE-BLIND-TEST.md).
- **Nguyên tắc tự kiểm định:** Ghi rõ nhược điểm thật của từng đoạn, không tự động chấm toàn bộ `PASS`, không dùng Python chấm độ duyên.

---

## 1. Bảng ánh xạ `PPB-01`..`PPB-10`

| Mã Blind | Idea ID | Tên ý tưởng | Phiên bản | Nhân vật | Kỹ thuật `PP` chính | Nhịp đổi lợi thế |
| :-: | :-: | :--- | :-: | :--- | :--- | :--- |
| `PPB-01` | `CL-IDEA-0054` | Quỹ Lớp Chuyển Khoản | `A` *(nhanh)* | Cu Lươn, Mẹ Lé | `PP07`, `PP02` | Cu Lươn chủ động xin 50k -> Mẹ Lé đảo thế bằng app -> Cu Lươn tự tụt giá -> Mẹ Lé chốt thưởng nhẹ. |
| `PPB-02` | `CL-IDEA-0037` | Tưới Cây Hứng Ké | `B` *(ít lời)* | Bố Lé, Bác Tám | `PP01`, `PP05` | Bố Lé thử né vòi -> Bác Tám bám chậu thắng nhịp hình thể -> Bác Tám đảo thế yêu cầu giữ yên vòi. |
| `PPB-03` | `CL-IDEA-0051` | Phong Bì Quên Ghi Tên | `A` *(nhanh)* | Bố Lé, Bác Tám, Mẹ Lé | `PP02`, `PP01`, `PP06` | Bác Tám nắm thóp -> Bố Lé chống chế rồi định cứu vãn -> Mẹ Lé xen vào dập tắt cả màn kịch. |
| `PPB-04` | `CL-IDEA-0042` | Cuộn Băng Dính Đen Vạn Năng | `B` *(ít lời)* | Ông Nội, Bố Lé, Bác Tám | `PP01`, `PP06` | Ông Nội áp đặt kính dán -> Bố Lé giấu ngại -> Bác Tám chọc quê -> Ông Nội chốt ngược Bác Tám. |
| `PPB-05` | `CL-IDEA-0031` | Miếng Ngon Gắp Cho Con | `A` *(nhanh)* | Cu Lươn, Bố Lé, Mẹ Lé | `PP03`, `PP06`, `PP07` | Bố Lé ép ăn nạc -> Cu Lươn phản đòn câu chiều cao -> Cu Lươn kéo Mẹ Lé về phe -> Bố Lé mất sạch. |
| `PPB-06` | `CL-IDEA-0054` | Quỹ Lớp Chuyển Khoản | `B` *(ít lời)* | Cu Lươn, Mẹ Lé | `PP07`, `PP01` | Cu Lươn đặt giấy 50k -> Mẹ Lé dí nút gọi không nói lời nào -> Cu Lươn tự gạch sửa xuống 35k. |
| `PPB-07` | `CL-IDEA-0037` | Tưới Cây Hứng Ké | `A` *(nhanh)* | Bố Lé, Bác Tám | `PP01`, `PP05`, `PP07` | Bác Tám chê vòi *"hơn hôm qua"* -> Bố Lé khóa vòi tưởng thắng -> Bác Tám đổi sang ống điều hòa. |
| `PPB-08` | `CL-IDEA-0042` | Cuộn Băng Dính Đen Vạn Năng | `A` *(nhanh)* | Bố Lé, Ông Nội, Bác Tám | `PP02`, `PP01`, `PP08` | Ông Nội áp đảo -> Bố Lé chống chế *"gọng phối màu"* -> Ông Nội dùng callback *"phối cho"* khóa cảnh. |
| `PPB-09` | `CL-IDEA-0031` | Miếng Ngon Gắp Cho Con | `B` *(ít lời)* | Bố Lé, Cu Lươn, Mẹ Lé | `PP04`, `PP06`, `PP08` | Bố Lé gắp nạc -> Cu Lươn & Mẹ Lé chuyền im lặng 1 vòng -> Cu Lươn ăn xong ba chỉ mới chốt callback. |
| `PPB-10` | `CL-IDEA-0051` | Phong Bì Quên Ghi Tên | `B` *(ít lời)* | Bố Lé, Mẹ Lé, Bác Tám | `PP01`, `PP06` | Bố Lé hoảng -> Mẹ Lé xử lý lạnh bằng phong bì rỗng -> Bác Tám im lặng tự kiểm tra phong bì mình. |

---

## 2. Tự kiểm định `D01`–`D12` & Nhược điểm thật từng đoạn

*(Chú thích: `OK` = đạt ở mức kịch bản chữ; `WARN` = có rủi ro/nhược điểm cần lưu ý khi dựng hoặc test voice thật; không tự chấm toàn bộ `PASS`).*

| Mã | `D01` Đời thật | `D02` Ăn câu | `D03` Động cơ | `D04` Câu thừa | `D05` Giải thích | `D06` Cá tính | `D07` Đổi thế | `D08` Chất AI | `D09` Hành động | `D10` Timing | `D11` Chi tiết hài | `D12` Nói thật | Nhược điểm thật / Rủi ro cần kiểm tra |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| `PPB-01` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` (`17.3s`) | `OK` | `OK` | `D04`: 8 lượt hơi dài gần sát trần `18s` (`17.3s`); nhịp 50 -> 40 -> 35 có thể cắt bớt 1 bước nếu test voice thấy hơi chậm. |
| `PPB-02` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` (`12.0s`) | `OK` | `OK` | `D10`/Hình ảnh: 6 giây đầu hoàn toàn câm, phụ thuộc 100% diễn hoạt lia vòi – chạy chậu; lượt cuối 12 tiếng sát biên (`NEEDS_VOICE_VERIFICATION`). |
| `PPB-03` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` (`15.6s`) | `OK` | `OK` | `D10`: Lượt cuối của Mẹ Lé (10 tiếng trong `3.3s`) sát biên pause, cần test voice thật; nhịp Bố Lé xé giấy ăn phải diễn nhanh cùng thoại. |
| `PPB-04` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` (`13.9s`) | `OK` | `OK` | `D10`: Lượt cuối Ông Nội (11 tiếng trong `3.6s`) sát biên vì nhịp Ông Nội vốn chậm hơn `3.4 tiếng/s`, dễ bị kéo dài thêm `0.5s` khi thu thật. |
| `PPB-05` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` | `OK` | `OK` | `OK` | `OK` (`16.0s`) | `OK` | `OK` | `D06`: Câu *"Bố thấp là tại bé hay ăn mỡ à?"* cần giữ giọng ngây thơ tò mò, nếu lồng tiếng gắt quá sẽ hơi lố sang hỗn với bố. |
| `PPB-06` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` (`13.5s`) | `OK` | `OK` | Phụ thuộc cận cảnh màn hình chữ "Cô chủ nhiệm" và thao tác gạch số `50 -> 35`; nếu khung hình rộng quá khán giả sẽ không đọc kịp. |
| `PPB-07` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `WARN` (`17.5s`) | `OK` | `OK` | `D10`: Sát ngưỡng `18.0s` (`17.5s`) với 2 lượt 10 tiếng sát biên (`NEEDS_VOICE_VERIFICATION`); cần đảm bảo ống điều hòa lộ rõ trên nền trước khi Bác Tám bê chậu sang. |
| `PPB-08` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` (`17.2s`) | `OK` | `OK` | Câu *"gọng phối màu"* ở ranh giới giữa sĩ diện duyên và hơi khéo lời; cần giọng Bố Lé hơi gượng gạo để giữ chất tự nhiên. |
| `PPB-09` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` | `OK` (`10.9s`) | `OK` | `OK` | Hai lượt gắp chuyền im lặng (`2.2–6.2s`) đòi hỏi ánh mắt và nhịp đặt đũa dứt khoát; nếu diễn chậm sẽ bị trống thoại `4s`. |
| `PPB-10` | `WARN` | `OK` | `FAIL` | `WARN` | `WARN` | `FAIL` | `OK` | `OK` | `OK` | `WARN` (`14.1s`) | `OK` | `OK` | `D01`/`D03`/`D06` (**MẪU TIÊU CỰC — 5.4/10**): Hành vi Mẹ Lé chuẩn bị sẵn phong bì rỗng ruột giấy ghi tên Bố Lé thiếu logic đời thường (đi ăn cưới không có lý do mang sẵn phong bì rỗng) và lệch cá tính Mẹ Lé (thực tế, sòng phẳng, không làm trò gian dối tại đám cưới). Không dùng làm mẫu tích cực; câu 14 tiếng đồng thời sát biên (`NEEDS_VOICE_VERIFICATION`). |

---

## 3. Đáp án & Phản biện `CHARACTER-VOICE-BLIND-TEST.md`

| Mã CVB | Đáp án nhân vật | Nguồn P4.3 | Đánh giá độ phân biệt giọng văn |
| :-: | :--- | :-: | :--- |
| `CVB-01` | **Bố Lé** | `PPB-05` | Dễ nhận ở nét sĩ diện chữa cháy sau khi thua (*"ăn hộ"*), nhưng nếu thiếu bối cảnh mâm cơm có thể hơi giống giọng người lớn nói chung (`WARN`). |
| `CVB-02` | **Ông Nội** | `PPB-08` | Phân biệt rõ nhất: tiết kiệm thực dụng (*"chắc gấp đôi"*), xưng *"mày"* gọn, cộc, không giải thích vòng vo. |
| `CVB-03` | **Mẹ Lé** | `PPB-06` | Rõ chất thực tế, nói ít, chặn đường lui khô lạnh (*"đỡ tốn pin"*). |
| `CVB-04` | **Bác Tám** | `PPB-02` | Rõ chất tỉnh bơ chỉ đạo ngược hàng xóm (*"hoa mắt quá. Giữ yên một chỗ đi"*). |
| `CVB-05` | **Cu Lươn** | `PPB-05` | Rõ kiểu hỏi ngây thơ nhưng đâm thẳng vào điểm yếu người lớn. |
| `CVB-06` | **Bố Lé** | `PPB-08` | Rất đặc trưng kiểu sĩ diện chống chế nhanh khi bị hỏi bất ngờ (*"gọng phối màu"*). |
| `CVB-07` | **Mẹ Lé** | `PPB-03` | Gọn, thực tế, giải quyết vấn đề trong một câu; tuy nhiên hơi thiên về thông tin nên có thể nhầm với vai vợ/người thân điềm tĩnh khác (`WARN`). |
| `CVB-08` | **Bác Tám** | `PPB-03` | Rõ chất cà khịa tỉnh bơ, câu ngắn 2 nhịp (*"Rơi rồi. Trắng tinh, không chữ"*). |

---

## 4. Nguồn phân bổ mốc thời gian (Timestamp Source cho Timing Tool)

*(Mọi dòng thoại dưới đây khớp 100% tên nhân vật và lời thoại với [PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md) và được kiểm định tự động bởi `16-tools/hook_timing_calculator.py --mode dialogue`).*

<!-- TIMING_SOURCE_START -->
## `PPB-01`
- `0.0–2.5s` | **Cu Lươn:** *(khoanh tay lễ phép)* Mẹ ơi, đóng quỹ lớp năm chục.
- `2.5–4.7s` | **Mẹ Lé:** *(mở ứng dụng ngân hàng)* Đọc số tài khoản cô đây.
- `4.7–6.6s` | **Cu Lươn:** *(chớp mắt)* Cô thu tiền mặt ạ!
- `6.6–8.5s` | **Mẹ Lé:** *(vẫn bấm máy)* Để mẹ nhắn hỏi cô.
- `8.5–10.4s` | **Cu Lươn:** *(vội xua tay)* Khoan! Bốn chục thôi ạ.
- `10.4–11.4s` | **Mẹ Lé:** *(ngước lên nhìn con)* Thật không?
- `11.4–14.5s` | **Cu Lươn:** *(gãi tai)* Ba lăm ạ. Phần dư là quỹ ăn vặt.
- `14.5–17.3s` | **Mẹ Lé:** *(đặt hai tờ tiền lên bàn)* Đây bốn chục. Năm nghìn thưởng khai nhanh.

## `PPB-02`
- `0.0–2.0s` | **Bác Tám:** *(lẳng lặng kê chậu quất sát mép tường hứng đúng dòng nước rơi)*
- `2.0–4.0s` | **Bố Lé:** *(ngó thấy, cố tình lia vòi sang trái — Bác Tám lập tức nhích chậu quất sang trái khớp từng phân)*
- `4.0–6.0s` | **Bố Lé:** *(lia mạnh vòi sang phải rồi xoay ngược ra sát góc cổng — Bác Tám vẫn im re bê chậu chạy theo)*
- `6.0–8.2s` | **Bố Lé:** *(dừng vòi, chống hông nhìn qua tường)* Bác tập thể dục đấy à?
- `8.2–12.0s` | **Bác Tám:** *(đặt chậu quất xuống, rút khăn lau mồ hôi)* Chú tưới kiểu này hoa mắt quá. Giữ yên một chỗ đi.

## `PPB-03`
- `0.0–1.6s` | **Bác Tám:** *(đứng sau lưng, vỗ vai)* Định rút lại à?
- `1.6–3.8s` | **Bố Lé:** *(giật mình, rụt tay)* Đâu, em xem nó rơi chưa!
- `3.8–6.0s` | **Bác Tám:** *(ghé nhìn xuống khe hòm)* Rơi rồi. Trắng tinh, không chữ.
- `6.0–7.9s` | **Bố Lé:** *(hạ giọng cuống quýt)* Chết, em quên ghi tên!
- `7.9–10.4s` | **Bác Tám:** *(gật gù tỉnh bơ)* Không sao, coi như làm từ thiện.
- `10.4–12.3s` | **Bố Lé:** *(rút bút bi, xé vội mẩu giấy ăn)* Em viết tên thả theo!
- `12.3–15.6s` | **Mẹ Lé:** *(bước tới giơ màn hình tin nhắn vừa gửi)* Thôi, em nhắn thẳng giờ thả cho nhà trai rồi.

## `PPB-04`
- `0.0–2.0s` | **Ông Nội:** *(ngồi ghế, chăm chú quấn ba vòng băng dính đen dày cộp vào cầu kính rồi bẻ thử cạch một cái)*
- `2.0–3.9s` | **Ông Nội:** *(chìa kính ra)* Đeo đi. Bền hơn mới.
- `3.9–5.9s` | **Bố Lé:** *(miễn cưỡng đeo lên soi gương, thấy cục đen to tướng giữa hai mắt liền vội giơ tay che khi Bác Tám đi ngang cửa)*
- `5.9–9.0s` | **Bác Tám:** *(đứng khựng lại trước cửa, nheo mắt nhìn kỹ)* Chú đụng đầu đâu mà dán cao dán thế?
- `9.0–10.3s` | **Bố Lé:** *(hạ tay xuống, cười gượng)* Kính đấy bác.
- `10.3–13.9s` | **Ông Nội:** *(bình thản cất cuộn băng dính vào ngăn kéo)* Đừng cười, năm nữa kính chú gãy lại sang xin tôi.

## `PPB-05`
- `0.0–1.9s` | **Cu Lươn:** *(giơ đũa chặn trên miếng ba chỉ)* Miếng này con giữ trước!
- `1.9–3.8s` | **Bố Lé:** *(gạt đũa con, gắp miếng nạc khô sang bát con)* Ăn nạc mới lớn nhanh.
- `3.8–6.9s` | **Cu Lươn:** *(đặt bát xuống, nhìn nghiêm túc)* Bố thấp là tại bé hay ăn mỡ à?
- `6.9–9.4s` | **Bố Lé:** *(khựng đũa)* Linh tinh! Bố ăn cho đỡ phí!
- `9.4–12.2s` | **Cu Lươn:** *(gắp nhanh miếng ba chỉ bỏ bát Mẹ Lé)* Thế nhường mẹ, mẹ hay kêu phí nhất.
- `12.2–13.5s` | **Mẹ Lé:** *(cắn gọn miếng ba chỉ)* Ừ, ngon thật.
- `13.5–16.0s` | **Bố Lé:** *(nhìn đĩa trống, quay sang bát con)* Đưa miếng nạc đây bố ăn hộ.

## `PPB-06`
- `0.0–1.9s` | **Cu Lươn:** *(đứng khoanh tay nghiêm chỉnh)* Quỹ lớp tháng này ạ.
- `1.9–3.9s` | **Mẹ Lé:** *(liếc tờ giấy, lặng lẽ mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình lên với ngón tay lơ lửng trên nút gọi)*
- `3.9–5.9s` | **Cu Lươn:** *(nhìn ngón tay hai giây, lẳng lặng cầm bút gạch số cũ rồi sửa thành 35)*
- `5.9–7.9s` | **Mẹ Lé:** *(vẫn giữ nguyên ngón tay trên nút gọi, nhướn mày một cái)*
- `7.9–10.4s` | **Cu Lươn:** *(thở dài, viết thêm chữ đủ bên cạnh rồi đẩy tờ giấy lại)* Thật đấy, không bớt được nữa đâu!
- `10.4–13.5s` | **Mẹ Lé:** *(tắt màn hình, rút ba mươi lăm nghìn đưa con)* Ừ, lần sau khai luôn đỡ tốn pin mẹ.

## `PPB-07`
- `0.0–3.1s` | **Bác Tám:** *(gọi vọng qua tường)* Vòi nhà chú nay yếu hơn hôm qua đấy!
- `3.1–5.6s` | **Bố Lé:** *(khựng tay, ngó sang)* Sao bác biết hôm qua nó mạnh?
- `5.6–8.9s` | **Bác Tám:** *(chỉ chậu quất kê sát mép tường)* Hôm qua năm phút đầy gốc. Nay mới ướt mặt.
- `8.9–11.7s` | **Bố Lé:** *(vặn khóa vòi nước cái rụp)* Nước nhà em yếu thật, thôi em nghỉ!
- `11.7–14.2s` | **Bác Tám:** *(bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé)* Không sao, bên này vẫn nhỏ đều.
- `14.2–17.5s` | **Bố Lé:** *(nhìn ống điều hòa nhỏ tong tỏng xuống đúng gốc quất)* Bác tính cả giờ bật điều hòa nhà em à?!

## `PPB-08`
- `0.0–2.2s` | **Bố Lé:** *(hốt hoảng)* Ối bố, con định thay gọng!
- `2.2–5.0s` | **Ông Nội:** *(miết chặt băng dính, không ngẩng lên)* Thay gì? Quấn thế này chắc gấp đôi.
- `5.0–7.2s` | **Bố Lé:** *(nhăn mặt)* Đen xì thế ai nhìn được!
- `7.2–9.7s` | **Ông Nội:** *(đặt kính lên mũi con)* Nhìn đường chứ nhìn mặt mày đâu.
- `9.7–11.9s` | **Bác Tám:** *(bước qua cửa, khựng lại)* Chà, kính kiểu mới à chú?
- `11.9–14.1s` | **Bố Lé:** *(chỉnh gọng, ưỡn ngực)* Vâng, gọng phối màu bác ạ.
- `14.1–17.2s` | **Ông Nội:** *(giơ cuộn băng dính đen lên)* Còn nửa cuộn, chú gãy sang tôi phối cho.

## `PPB-09`
- `0.0–2.2s` | **Bố Lé:** *(liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn)* Gắp cho con miếng ngon nhất.
- `2.2–4.2s` | **Cu Lươn:** *(không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé)*
- `4.2–6.2s` | **Mẹ Lé:** *(không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé)*
- `6.2–8.4s` | **Bố Lé:** *(nhìn miếng nạc quay đúng một vòng về bát mình)* Ơ, thế miếng này của ai?
- `8.4–10.9s` | **Cu Lươn:** *(đã kịp nhai gọn miếng ba chỉ, gật đầu lễ phép)* Của bố ạ. Miếng ngon nhất mà.

## `PPB-10`
- `0.0–1.9s` | **Bố Lé:** *(nói khẽ sang bên cạnh)* Thôi xong. Quên ghi tên.
- `1.9–3.8s` | **Mẹ Lé:** *(không quay lại, vẫn vẫy tay cười chào khách)* Thì bỏ thêm cái nữa.
- `3.8–5.7s` | **Bố Lé:** *(chớp mắt nhìn khe hòm)* Mất thêm năm trăm á?
- `5.7–10.1s` | **Mẹ Lé:** *(nhét một chiếc phong bì rỗng đã ghi sẵn tên vào tay chồng)* Cái này ruột giấy. Ghi tên sẵn rồi, bỏ vào cho đỡ mất công.
- `10.1–12.1s` | **Bố Lé:** *(nhìn chiếc phong bì rỗng rồi liếc sang Bác Tám đứng ngay bên cạnh)*
- `12.1–14.1s` | **Bác Tám:** *(gật gù rất nghiêm túc rồi lẳng lặng thò tay vào túi rút phong bì của mình ra soi lại tên)*
<!-- TIMING_SOURCE_END -->
