# DIALOGUE TIMING AUDIT — KIỂM ĐỊNH THỜI LƯỢNG 10 ĐOẠN THOẠI (P4.3)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode dialogue` (không chấm độ hài, không dùng giới hạn cứng 5s của Hook Engine).
- **Giả định dự toán:** `speech_rate = 3.4 tiếng/giây`, `pause = 0.20s` cho mỗi lượt có thoại, khung mục tiêu `10.0–18.0s` (**chưa phải voice thật**).
- **Đối chiếu đồng bộ:** 100% tên nhân vật và lời thoại trong nguồn timestamp đã được đối chiếu khớp tuyệt đối với [PING-PONG-BLIND-TEST.md](PING-PONG-BLIND-TEST.md).

## 1. Tóm tắt kiểm định tổng thể
- **Tổng số đoạn thoại kiểm định:** **`10`** (`PPB-01`..`PPB-10`).
- **Kết quả timing:** **`0/10`** `TIMING_OVERFLOW`, **`5/10`** `PASS`, **`5/10`** `NEEDS_VOICE_VERIFICATION`.
- **Phạm vi thời lượng thực tế:** `10.9s` – `17.5s` (đạt khung `10.0–18.0s` ở đúng `3.4 tiếng/giây`, không tăng tốc độ đọc).

---

## 2. Bảng tổng hợp 10 đoạn thoại P4.3

| Mã Blind | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `PPB-01` | `8` | `47` | `13.82s` | `0.00s` | `1.60s` | `15.42s` | `17.30s` | `PASS` |
| `PPB-02` | `5` | `18` | `5.29s` | `6.00s` | `0.40s` | `11.69s` | `12.00s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-03` | `7` | `43` | `12.65s` | `0.00s` | `1.40s` | `14.05s` | `15.60s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-04` | `6` | `28` | `8.24s` | `4.00s` | `0.80s` | `13.04s` | `13.90s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-05` | `7` | `44` | `12.94s` | `0.00s` | `1.40s` | `14.34s` | `16.00s` | `PASS` |
| `PPB-06` | `6` | `21` | `6.18s` | `6.00s` | `0.60s` | `12.78s` | `13.50s` | `PASS` |
| `PPB-07` | `6` | `51` | `15.00s` | `0.00s` | `1.20s` | `16.20s` | `17.50s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-08` | `7` | `48` | `14.12s` | `0.00s` | `1.40s` | `15.52s` | `17.20s` | `PASS` |
| `PPB-09` | `5` | `19` | `5.59s` | `4.00s` | `0.60s` | `10.19s` | `10.90s` | `PASS` |
| `PPB-10` | `6` | `29` | `8.53s` | `4.00s` | `0.80s` | `13.33s` | `14.10s` | `NEEDS_VOICE_VERIFICATION` |

---

## 3. Chi tiết từng lượt thoại — 10 đoạn P4.3

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `PPB-01` | `1` | Cu Lươn | Mẹ ơi, đóng quỹ lớp năm chục. (`7`) | khoanh tay lễ phép | — | `0.20s` | `0.0–2.5s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-01` | `2` | Mẹ Lé | Đọc số tài khoản cô đây. (`6`) | mở ứng dụng ngân hàng | — | `0.20s` | `2.5–4.7s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-01` | `3` | Cu Lươn | Cô thu tiền mặt ạ! (`5`) | chớp mắt | — | `0.20s` | `4.7–6.6s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-01` | `4` | Mẹ Lé | Để mẹ nhắn hỏi cô. (`5`) | vẫn bấm máy | — | `0.20s` | `6.6–8.5s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-01` | `5` | Cu Lươn | Khoan! Bốn chục thôi ạ. (`5`) | vội xua tay | — | `0.20s` | `8.5–10.4s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-01` | `6` | Mẹ Lé | Thật không? (`2`) | ngước lên nhìn con | — | `0.20s` | `10.4–11.4s` | `1.00s` | `0.59s` | `PASS` |
| `PPB-01` | `7` | Cu Lươn | Ba lăm ạ. Phần dư là quỹ ăn vặt. (`9`) | gãi tai | — | `0.20s` | `11.4–14.5s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-01` | `8` | Mẹ Lé | Đây bốn chục. Năm nghìn thưởng khai nhanh. (`8`) | đặt hai tờ tiền lên bàn | — | `0.20s` | `14.5–17.3s` | `2.80s` | `2.35s` | `PASS` |
| `PPB-02` | `1` | Bác Tám | — | — | lẳng lặng kê chậu quất sát mép tường hứng đúng dòng nước rơi | `0.00s` | `0.0–2.0s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-02` | `2` | Bố Lé | — | — | ngó thấy, cố tình lia vòi sang trái — Bác Tám lập tức nhích chậu quất sang trái khớp từng phân | `0.00s` | `2.0–4.0s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-02` | `3` | Bố Lé | — | — | lia mạnh vòi sang phải rồi xoay ngược ra sát góc cổng — Bác Tám vẫn im re bê chậu chạy theo | `0.00s` | `4.0–6.0s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-02` | `4` | Bố Lé | Bác tập thể dục đấy à? (`6`) | dừng vòi, chống hông nhìn qua tường | — | `0.20s` | `6.0–8.2s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-02` | `5` | Bác Tám | Chú tưới kiểu này hoa mắt quá. Giữ yên một chỗ đi. (`12`) | đặt chậu quất xuống, rút khăn lau mồ hôi | — | `0.20s` | `8.2–12.0s` | `3.80s` | `3.53s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-03` | `1` | Bác Tám | Định rút lại à? (`4`) | đứng sau lưng, vỗ vai | — | `0.20s` | `0.0–1.6s` | `1.60s` | `1.18s` | `PASS` |
| `PPB-03` | `2` | Bố Lé | Đâu, em xem nó rơi chưa! (`6`) | giật mình, rụt tay | — | `0.20s` | `1.6–3.8s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-03` | `3` | Bác Tám | Rơi rồi. Trắng tinh, không chữ. (`6`) | ghé nhìn xuống khe hòm | — | `0.20s` | `3.8–6.0s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-03` | `4` | Bố Lé | Chết, em quên ghi tên! (`5`) | hạ giọng cuống quýt | — | `0.20s` | `6.0–7.9s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-03` | `5` | Bác Tám | Không sao, coi như làm từ thiện. (`7`) | gật gù tỉnh bơ | — | `0.20s` | `7.9–10.4s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-03` | `6` | Bố Lé | Em viết tên thả theo! (`5`) | rút bút bi, xé vội mẩu giấy ăn | — | `0.20s` | `10.4–12.3s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-03` | `7` | Mẹ Lé | Thôi, em nhắn thẳng giờ thả cho nhà trai rồi. (`10`) | bước tới giơ màn hình tin nhắn vừa gửi | — | `0.20s` | `12.3–15.6s` | `3.30s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-04` | `1` | Ông Nội | — | — | ngồi ghế, chăm chú quấn ba vòng băng dính đen dày cộp vào cầu kính rồi bẻ thử cạch một cái | `0.00s` | `0.0–2.0s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-04` | `2` | Ông Nội | Đeo đi. Bền hơn mới. (`5`) | chìa kính ra | — | `0.20s` | `2.0–3.9s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-04` | `3` | Bố Lé | — | — | miễn cưỡng đeo lên soi gương, thấy cục đen to tướng giữa hai mắt liền vội giơ tay che khi Bác Tám đi ngang cửa | `0.00s` | `3.9–5.9s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-04` | `4` | Bác Tám | Chú đụng đầu đâu mà dán cao dán thế? (`9`) | đứng khựng lại trước cửa, nheo mắt nhìn kỹ | — | `0.20s` | `5.9–9.0s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-04` | `5` | Bố Lé | Kính đấy bác. (`3`) | hạ tay xuống, cười gượng | — | `0.20s` | `9.0–10.3s` | `1.30s` | `0.88s` | `PASS` |
| `PPB-04` | `6` | Ông Nội | Đừng cười, năm nữa kính chú gãy lại sang xin tôi. (`11`) | bình thản cất cuộn băng dính vào ngăn kéo | — | `0.20s` | `10.3–13.9s` | `3.60s` | `3.24s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-05` | `1` | Cu Lươn | Miếng này con giữ trước! (`5`) | giơ đũa chặn trên miếng ba chỉ | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-05` | `2` | Bố Lé | Ăn nạc mới lớn nhanh. (`5`) | gạt đũa con, gắp miếng nạc khô sang bát con | — | `0.20s` | `1.9–3.8s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-05` | `3` | Cu Lươn | Bố thấp là tại bé hay ăn mỡ à? (`9`) | đặt bát xuống, nhìn nghiêm túc | — | `0.20s` | `3.8–6.9s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-05` | `4` | Bố Lé | Linh tinh! Bố ăn cho đỡ phí! (`7`) | khựng đũa | — | `0.20s` | `6.9–9.4s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-05` | `5` | Cu Lươn | Thế nhường mẹ, mẹ hay kêu phí nhất. (`8`) | gắp nhanh miếng ba chỉ bỏ bát Mẹ Lé | — | `0.20s` | `9.4–12.2s` | `2.80s` | `2.35s` | `PASS` |
| `PPB-05` | `6` | Mẹ Lé | Ừ, ngon thật. (`3`) | cắn gọn miếng ba chỉ | — | `0.20s` | `12.2–13.5s` | `1.30s` | `0.88s` | `PASS` |
| `PPB-05` | `7` | Bố Lé | Đưa miếng nạc đây bố ăn hộ. (`7`) | nhìn đĩa trống, quay sang bát con | — | `0.20s` | `13.5–16.0s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-06` | `1` | Cu Lươn | Quỹ lớp tháng này ạ. (`5`) | đứng khoanh tay nghiêm chỉnh | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-06` | `2` | Mẹ Lé | — | — | liếc tờ giấy, lặng lẽ mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình lên với ngón tay lơ lửng trên nút gọi | `0.00s` | `1.9–3.9s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-06` | `3` | Cu Lươn | — | — | nhìn ngón tay hai giây, lẳng lặng cầm bút gạch số cũ rồi sửa thành 35 | `0.00s` | `3.9–5.9s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-06` | `4` | Mẹ Lé | — | — | vẫn giữ nguyên ngón tay trên nút gọi, nhướn mày một cái | `0.00s` | `5.9–7.9s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-06` | `5` | Cu Lươn | Thật đấy, không bớt được nữa đâu! (`7`) | thở dài, viết thêm chữ đủ bên cạnh rồi đẩy tờ giấy lại | — | `0.20s` | `7.9–10.4s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-06` | `6` | Mẹ Lé | Ừ, lần sau khai luôn đỡ tốn pin mẹ. (`9`) | tắt màn hình, rút ba mươi lăm nghìn đưa con | — | `0.20s` | `10.4–13.5s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-07` | `1` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | `0.20s` | `0.0–3.1s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-07` | `2` | Bố Lé | Sao bác biết hôm qua nó mạnh? (`7`) | khựng tay, ngó sang | — | `0.20s` | `3.1–5.6s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-07` | `3` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất kê sát mép tường | — | `0.20s` | `5.6–8.9s` | `3.30s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-07` | `4` | Bố Lé | Nước nhà em yếu thật, thôi em nghỉ! (`8`) | vặn khóa vòi nước cái rụp | — | `0.20s` | `8.9–11.7s` | `2.80s` | `2.35s` | `PASS` |
| `PPB-07` | `5` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé | — | `0.20s` | `11.7–14.2s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-07` | `6` | Bố Lé | Bác tính cả giờ bật điều hòa nhà em à?! (`10`) | nhìn ống điều hòa nhỏ tong tỏng xuống đúng gốc quất | — | `0.20s` | `14.2–17.5s` | `3.30s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-08` | `1` | Bố Lé | Ối bố, con định thay gọng! (`6`) | hốt hoảng | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-08` | `2` | Ông Nội | Thay gì? Quấn thế này chắc gấp đôi. (`8`) | miết chặt băng dính, không ngẩng lên | — | `0.20s` | `2.2–5.0s` | `2.80s` | `2.35s` | `PASS` |
| `PPB-08` | `3` | Bố Lé | Đen xì thế ai nhìn được! (`6`) | nhăn mặt | — | `0.20s` | `5.0–7.2s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-08` | `4` | Ông Nội | Nhìn đường chứ nhìn mặt mày đâu. (`7`) | đặt kính lên mũi con | — | `0.20s` | `7.2–9.7s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-08` | `5` | Bác Tám | Chà, kính kiểu mới à chú? (`6`) | bước qua cửa, khựng lại | — | `0.20s` | `9.7–11.9s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-08` | `6` | Bố Lé | Vâng, gọng phối màu bác ạ. (`6`) | chỉnh gọng, ưỡn ngực | — | `0.20s` | `11.9–14.1s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-08` | `7` | Ông Nội | Còn nửa cuộn, chú gãy sang tôi phối cho. (`9`) | giơ cuộn băng dính đen lên | — | `0.20s` | `14.1–17.2s` | `3.10s` | `2.65s` | `PASS` |
| `PPB-09` | `1` | Bố Lé | Gắp cho con miếng ngon nhất. (`6`) | liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-09` | `2` | Cu Lươn | — | — | không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé | `0.00s` | `2.2–4.2s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-09` | `3` | Mẹ Lé | — | — | không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé | `0.00s` | `4.2–6.2s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-09` | `4` | Bố Lé | Ơ, thế miếng này của ai? (`6`) | nhìn miếng nạc quay đúng một vòng về bát mình | — | `0.20s` | `6.2–8.4s` | `2.20s` | `1.76s` | `PASS` |
| `PPB-09` | `5` | Cu Lươn | Của bố ạ. Miếng ngon nhất mà. (`7`) | đã kịp nhai gọn miếng ba chỉ, gật đầu lễ phép | — | `0.20s` | `8.4–10.9s` | `2.50s` | `2.06s` | `PASS` |
| `PPB-10` | `1` | Bố Lé | Thôi xong. Quên ghi tên. (`5`) | nói khẽ sang bên cạnh | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-10` | `2` | Mẹ Lé | Thì bỏ thêm cái nữa. (`5`) | không quay lại, vẫn vẫy tay cười chào khách | — | `0.20s` | `1.9–3.8s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-10` | `3` | Bố Lé | Mất thêm năm trăm á? (`5`) | chớp mắt nhìn khe hòm | — | `0.20s` | `3.8–5.7s` | `1.90s` | `1.47s` | `PASS` |
| `PPB-10` | `4` | Mẹ Lé | Cái này ruột giấy. Ghi tên sẵn rồi, bỏ vào cho đỡ mất công. (`14`) | nhét một chiếc phong bì rỗng đã ghi sẵn tên vào tay chồng | — | `0.20s` | `5.7–10.1s` | `4.40s` | `4.12s` | `NEEDS_VOICE_VERIFICATION` |
| `PPB-10` | `5` | Bố Lé | — | — | nhìn chiếc phong bì rỗng rồi liếc sang Bác Tám đứng ngay bên cạnh | `0.00s` | `10.1–12.1s` | `2.00s` | `0.00s` | `PASS` |
| `PPB-10` | `6` | Bác Tám | — | — | gật gù rất nghiêm túc rồi lẳng lặng thò tay vào túi rút phong bì của mình ra soi lại tên | `0.00s` | `12.1–14.1s` | `2.00s` | `0.00s` | `PASS` |
