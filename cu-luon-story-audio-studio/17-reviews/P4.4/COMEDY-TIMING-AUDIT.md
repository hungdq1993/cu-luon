# COMEDY TIMING AUDIT — KIỂM ĐỊNH THỜI LƯỢNG 14 ĐOẠN THOẠI (P4.4)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode comedy` (không chấm độ hài, không dùng giới hạn cứng 5s của Hook Engine).
- **Giả định dự toán (`ESTIMATED` — `NEEDS_VOICE_VERIFICATION`):** `speech_rate = 3.4 tiếng/giây`, `pause = 0.20s` cho mỗi lượt có thoại, khung mục tiêu `10.0–20.0s` (**chưa phải voice thật**).
- **Đối chiếu đồng bộ:** 100% tên nhân vật và lời thoại trong nguồn timestamp đã được đối chiếu khớp tuyệt đối với [COMEDY-BLIND-TEST.md](COMEDY-BLIND-TEST.md).

## 1. Tóm tắt kiểm định tổng thể
- **Tổng số đoạn kiểm định:** **`14`** (`CBT-01`..`CBT-14`).
- **Kết quả timing:** **`0/14`** `TIMING_OVERFLOW`, **`5/14`** `PASS`, **`9/14`** `NEEDS_VOICE_VERIFICATION`.
- **Phạm vi thời lượng thực tế (`ESTIMATED`):** `10.2s` – `19.9s` (đạt khung `10.0–20.0s` ở đúng `3.4 tiếng/giây`, không tăng tốc độ đọc).

---

## 2. Bảng tổng hợp 14 đoạn (P4.4)

| Mã Blind | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `CBT-01` | `6` | `27` | `7.94s` | `3.60s` | `0.80s` | `12.34s` | `13.30s` | `PASS` |
| `CBT-02` | `6` | `51` | `15.00s` | `0.00s` | `1.20s` | `16.20s` | `17.10s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-03` | `6` | `37` | `10.88s` | `1.80s` | `1.00s` | `13.68s` | `14.70s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-04` | `6` | `12` | `3.53s` | `7.20s` | `0.40s` | `11.13s` | `11.60s` | `PASS` |
| `CBT-05` | `7` | `48` | `14.12s` | `0.00s` | `1.40s` | `15.52s` | `17.00s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-06` | `5` | `12` | `3.53s` | `5.80s` | `0.40s` | `9.73s` | `10.20s` | `PASS` |
| `CBT-07` | `7` | `58` | `17.06s` | `0.00s` | `1.40s` | `18.46s` | `19.60s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-08` | `6` | `21` | `6.18s` | `5.40s` | `0.60s` | `12.18s` | `12.70s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-09` | `9` | `47` | `13.82s` | `1.80s` | `1.60s` | `17.22s` | `19.10s` | `PASS` |
| `CBT-10` | `8` | `48` | `14.12s` | `1.80s` | `1.40s` | `17.32s` | `18.80s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-11` | `5` | `19` | `5.59s` | `3.60s` | `0.60s` | `9.79s` | `10.50s` | `PASS` |
| `CBT-12` | `6` | `41` | `12.06s` | `1.80s` | `1.00s` | `14.86s` | `15.70s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-13` | `8` | `57` | `16.76s` | `0.00s` | `1.60s` | `18.36s` | `19.90s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-14` | `8` | `34` | `10.00s` | `5.40s` | `1.00s` | `16.40s` | `17.40s` | `NEEDS_VOICE_VERIFICATION` |

---

## 3. Chi tiết từng lượt thoại — 14 đoạn (P4.4)

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `CBT-01` | `1` | Bố Lé | Gắp cho con miếng ngon nhất. (`6`) | liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-01` | `2` | Cu Lươn | — | — | không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé | `0.00s` | `2.2–4.0s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-01` | `3` | Mẹ Lé | — | — | không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé | `0.00s` | `4.0–5.8s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-01` | `4` | Bố Lé | Ơ, thế miếng này của ai? (`6`) | nhìn miếng nạc quay đúng một vòng về bát mình | — | `0.20s` | `5.8–8.0s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-01` | `5` | Cu Lươn | Của bố ạ. Miếng ngon nhất mà. (`7`) | đã kịp nhai gọn miếng ba chỉ, gật đầu lễ phép | — | `0.20s` | `8.0–10.5s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-01` | `6` | Mẹ Lé | Ăn nhanh kẻo nguội, con nó nhường đấy. (`8`) | đẩy nhẹ bát canh sang phía Bố Lé, mặt tỉnh bơ | — | `0.20s` | `10.5–13.3s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-02` | `1` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | `0.20s` | `0.0–2.9s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-02` | `2` | Bố Lé | Sao bác biết hôm qua nó mạnh? (`7`) | khựng tay, ngó sang | — | `0.20s` | `2.9–5.4s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-02` | `3` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất kê sát mép tường | — | `0.20s` | `5.4–8.6s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-02` | `4` | Bố Lé | Nước nhà em yếu thật, thôi em nghỉ! (`8`) | vặn khóa vòi nước cái rụp | — | `0.20s` | `8.6–11.4s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-02` | `5` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé | — | `0.20s` | `11.4–13.9s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-02` | `6` | Bố Lé | Bác tính cả giờ bật điều hòa nhà em à?! (`10`) | nhìn ống điều hòa nhỏ tong tỏng xuống đúng gốc quất | — | `0.20s` | `13.9–17.1s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-03` | `1` | Bố Lé | Ai để dép lệch thì tự cầm chổi quét sân! (`10`) | chỉ thẳng hàng dép | — | `0.20s` | `0.0–3.2s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-03` | `2` | Cu Lươn | Kể cả người đặt luật chứ ạ? (`7`) | nhìn hàng dép, gật đầu lễ phép | — | `0.20s` | `3.2–5.7s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-03` | `3` | Bố Lé | Đương nhiên! Bố làm gương trước! (`6`) | vỗ ngực | — | `0.20s` | `5.7–7.9s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-03` | `4` | Mẹ Lé | Anh ơi, ship gọi ngoài cổng kìa! (`7`) | gọi vọng từ trong nhà | — | `0.20s` | `7.9–10.4s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-03` | `5` | Bố Lé | — | — | cuống cuồng xỏ vội dép chạy lao ra, đá văng chiếc còn lại quay ngang giữa sân | `0.00s` | `10.4–12.2s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-03` | `6` | Cu Lươn | Con lấy sẵn cho bố rồi ạ. (`7`) | khi Bố Lé quay vào, đứng sẵn cạnh chiếc dép nằm ngang, hai tay dâng thẳng cây chổi | — | `0.20s` | `12.2–14.7s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-04` | `1` | Cu Lươn | Quỹ lớp tháng này ạ. (`5`) | đứng khoanh tay nghiêm chỉnh | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `CBT-04` | `2` | Mẹ Lé | — | — | liếc tờ giấy, lặng lẽ mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình lên với ngón tay lơ lửng trên nút gọi | `0.00s` | `1.9–3.7s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-04` | `3` | Cu Lươn | — | — | nhìn ngón tay hai giây, lẳng lặng cầm bút gạch số cũ rồi sửa thành 35 | `0.00s` | `3.7–5.5s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-04` | `4` | Mẹ Lé | — | — | vẫn giữ nguyên ngón tay trên nút gọi, nhướn mày một cái | `0.00s` | `5.5–7.3s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-04` | `5` | Cu Lươn | Thật đấy, không bớt được nữa đâu! (`7`) | thở dài, viết thêm chữ đủ bên cạnh rồi đẩy tờ giấy lại | — | `0.20s` | `7.3–9.8s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-04` | `6` | Mẹ Lé | — | — | không nói lời nào, tắt màn hình, đếm đúng ba mươi lăm nghìn đặt lên tờ giấy rồi úp điện thoại ngay bên cạnh; Cu Lươn vơ tiền gật đầu cực nhanh rồi lùi thẳng về phòng | `0.00s` | `9.8–11.6s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-05` | `1` | Bố Lé | Ối bố, con định thay gọng! (`6`) | hốt hoảng | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-05` | `2` | Ông Nội | Thay gì? Quấn thế này chắc gấp đôi. (`8`) | miết chặt băng dính, không ngẩng lên | — | `0.20s` | `2.2–5.0s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-05` | `3` | Bố Lé | Đen xì thế ai nhìn được! (`6`) | nhăn mặt | — | `0.20s` | `5.0–7.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-05` | `4` | Ông Nội | Nhìn đường chứ nhìn mặt mày đâu. (`7`) | đặt kính lên mũi con | — | `0.20s` | `7.2–9.7s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-05` | `5` | Bác Tám | Chà, kính kiểu mới à chú? (`6`) | bước qua cửa, khựng lại | — | `0.20s` | `9.7–11.9s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-05` | `6` | Bố Lé | Vâng, gọng phối màu bác ạ. (`6`) | chỉnh gọng, ưỡn ngực | — | `0.20s` | `11.9–14.1s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-05` | `7` | Ông Nội | Còn nửa cuộn, chú gãy sang tôi phối cho. (`9`) | giơ cuộn băng dính đen lên | — | `0.20s` | `14.1–17.0s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-06` | `1` | Bố Lé | Gắp cho con miếng ngon nhất. (`6`) | liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-06` | `2` | Cu Lươn | — | — | không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé | `0.00s` | `2.2–4.0s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-06` | `3` | Mẹ Lé | — | — | không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé | `0.00s` | `4.0–5.8s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-06` | `4` | Bố Lé | Ơ, thế miếng này của ai? (`6`) | nhìn miếng nạc quay đúng một vòng về bát mình | — | `0.20s` | `5.8–8.0s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-06` | `5` | Cu Lươn | — | — | vừa nhai gọn miếng ba chỉ, gật đầu lễ phép chỉ thẳng vào bát Bố Lé rồi đẩy đĩa nước mắm sang cho bố; Mẹ Lé bình thản và cơm không ngẩng lên | `0.00s` | `8.0–10.2s` | `2.20s` | `0.00s` | `PASS` |
| `CBT-07` | `1` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | `0.20s` | `0.0–2.9s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-07` | `2` | Bố Lé | Sao bác biết hôm qua nó mạnh? (`7`) | khựng tay, ngó sang | — | `0.20s` | `2.9–5.4s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-07` | `3` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất kê sát mép tường | — | `0.20s` | `5.4–8.6s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-07` | `4` | Bố Lé | Nước nhà em yếu thật, thôi em nghỉ! (`8`) | vặn khóa vòi nước cái rụp | — | `0.20s` | `8.6–11.4s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-07` | `5` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé | — | `0.20s` | `11.4–13.9s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-07` | `6` | Bố Lé | Bác tính cả giờ bật điều hòa nhà em à?! (`10`) | nhìn ống điều hòa nhỏ tong tỏng xuống đúng gốc quất | — | `0.20s` | `13.9–17.1s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-07` | `7` | Bác Tám | Tám giờ bật, nhỏ đều đến sáng. (`7`) | nhìn đồng hồ, tỉnh bơ | — | `0.20s` | `17.1–19.6s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-08` | `1` | Cu Lươn | Quỹ lớp tháng này ạ. (`5`) | đứng khoanh tay nghiêm chỉnh | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `CBT-08` | `2` | Mẹ Lé | — | — | liếc tờ giấy, lặng lẽ mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình lên với ngón tay lơ lửng trên nút gọi | `0.00s` | `1.9–3.7s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-08` | `3` | Cu Lươn | — | — | nhìn ngón tay hai giây, lẳng lặng cầm bút gạch số cũ rồi sửa thành 35 | `0.00s` | `3.7–5.5s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-08` | `4` | Mẹ Lé | — | — | vẫn giữ nguyên ngón tay trên nút gọi, nhướn mày một cái | `0.00s` | `5.5–7.3s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-08` | `5` | Cu Lươn | Thật đấy, không bớt được nữa đâu! (`7`) | thở dài, viết thêm chữ đủ bên cạnh rồi đẩy tờ giấy lại | — | `0.20s` | `7.3–9.8s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-08` | `6` | Mẹ Lé | Ừ, lần sau khai luôn đỡ tốn pin mẹ. (`9`) | tắt màn hình, rút ba mươi lăm nghìn đưa con | — | `0.20s` | `9.8–12.7s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-09` | `1` | Bác Tám | Cần ngon đấy! Chú mua bao nhiêu? (`7`) | vuốt thân cần, mắt sáng | — | `0.20s` | `0.0–2.5s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-09` | `2` | Bố Lé | Thanh lý, trăm nghìn thôi bác. (`6`) | liếc Mẹ Lé, hạ giọng | — | `0.20s` | `2.5–4.7s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-09` | `3` | Bác Tám | Trăm rưỡi. Nhượng lại bác đi! (`6`) | đặt tiền lên bàn, tỉnh bơ | — | `0.20s` | `4.7–6.9s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-09` | `4` | Mẹ Lé | Bán luôn bác! Lãi hẳn năm chục! (`7`) | sáng mắt bước tới | — | `0.20s` | `6.9–9.4s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-09` | `5` | Bố Lé | Khoan! Không bán được! (`4`) | giật cần ôm chặt vào ngực | — | `0.20s` | `9.4–11.0s` | `1.60s` | `1.18s` | `PASS` |
| `CBT-09` | `6` | Bác Tám | Thôi trăm bảy cho tròn. (`5`) | đặt thêm tờ hai chục chồng lên | — | `0.20s` | `11.0–12.9s` | `1.90s` | `1.47s` | `PASS` |
| `CBT-09` | `7` | Mẹ Lé | Đưa cần đây anh! (`4`) | chìa tay định cầm tiền | — | `0.20s` | `12.9–14.5s` | `1.60s` | `1.18s` | `PASS` |
| `CBT-09` | `8` | Bố Lé | Cần kỷ niệm, trả triệu cũng không bán! (`8`) | ôm cần lùi sát tường | — | `0.20s` | `14.5–17.3s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-09` | `9` | Mẹ Lé | — | — | dừng tay, từ từ quay sang nhìn Bố Lé chằm chằm | `0.00s` | `17.3–19.1s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-10` | `1` | Bố Lé | Ối bố, con định thay gọng! (`6`) | hốt hoảng | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-10` | `2` | Ông Nội | Thay gì? Quấn thế này chắc gấp đôi. (`8`) | miết chặt băng dính, không ngẩng lên | — | `0.20s` | `2.2–5.0s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-10` | `3` | Bố Lé | Đen xì thế ai nhìn được! (`6`) | nhăn mặt | — | `0.20s` | `5.0–7.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-10` | `4` | Ông Nội | Nhìn đường chứ nhìn mặt mày đâu. (`7`) | đặt kính lên mũi con | — | `0.20s` | `7.2–9.7s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-10` | `5` | Bác Tám | Chà, kính kiểu mới à chú? (`6`) | bước qua cửa, khựng lại | — | `0.20s` | `9.7–11.9s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-10` | `6` | Bố Lé | Vâng, gọng phối màu bác ạ. (`6`) | chỉnh gọng, ưỡn ngực | — | `0.20s` | `11.9–14.1s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-10` | `7` | Ông Nội | Còn nửa cuộn, chú gãy sang tôi phối cho. (`9`) | giơ cuộn băng dính đen lên | — | `0.20s` | `14.1–17.0s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-10` | `8` | Bố Lé | — | — | đứng cứng đơ, từ từ tháo kính giấu ra sau lưng; Bác Tám quay vội mặt đi nín cười còn Ông Nội thản nhiên cất cuộn băng dính vào túi áo | `0.00s` | `17.0–18.8s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-11` | `1` | Bố Lé | Gắp cho con miếng ngon nhất. (`6`) | liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-11` | `2` | Cu Lươn | — | — | không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé | `0.00s` | `2.2–4.0s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-11` | `3` | Mẹ Lé | — | — | không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé | `0.00s` | `4.0–5.8s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-11` | `4` | Bố Lé | Ơ, thế miếng này của ai? (`6`) | nhìn miếng nạc quay đúng một vòng về bát mình | — | `0.20s` | `5.8–8.0s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-11` | `5` | Cu Lươn | Của bố ạ. Miếng ngon nhất mà. (`7`) | đã kịp nhai gọn miếng ba chỉ, gật đầu lễ phép | — | `0.20s` | `8.0–10.5s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-12` | `1` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | `0.20s` | `0.0–2.9s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-12` | `2` | Bố Lé | Sao bác biết hôm qua nó mạnh? (`7`) | khựng tay, ngó sang | — | `0.20s` | `2.9–5.4s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-12` | `3` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất kê sát mép tường | — | `0.20s` | `5.4–8.6s` | `3.20s` | `2.94s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-12` | `4` | Bố Lé | Nước nhà em yếu thật, thôi em nghỉ! (`8`) | vặn khóa vòi nước cái rụp | — | `0.20s` | `8.6–11.4s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-12` | `5` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé | — | `0.20s` | `11.4–13.9s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-12` | `6` | Bố Lé | — | — | đứng hình nhìn giọt nước ống điều hòa rơi đúng gốc quất, liếc Bác Tám đang gật gù rồi lẳng lặng vặn lại vòi nước tưới tiếp | `0.00s` | `13.9–15.7s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-13` | `1` | Bố Lé | Ối bố, con định thay gọng! (`6`) | hốt hoảng | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-13` | `2` | Ông Nội | Thay gì? Quấn thế này chắc gấp đôi. (`8`) | miết chặt băng dính, không ngẩng lên | — | `0.20s` | `2.2–5.0s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-13` | `3` | Bố Lé | Đen xì thế ai nhìn được! (`6`) | nhăn mặt | — | `0.20s` | `5.0–7.2s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-13` | `4` | Ông Nội | Nhìn đường chứ nhìn mặt mày đâu. (`7`) | đặt kính lên mũi con | — | `0.20s` | `7.2–9.7s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-13` | `5` | Bác Tám | Chà, kính kiểu mới à chú? (`6`) | bước qua cửa, khựng lại | — | `0.20s` | `9.7–11.9s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-13` | `6` | Bố Lé | Vâng, gọng phối màu bác ạ. (`6`) | chỉnh gọng, ưỡn ngực | — | `0.20s` | `11.9–14.1s` | `2.20s` | `1.76s` | `PASS` |
| `CBT-13` | `7` | Ông Nội | Còn nửa cuộn, chú gãy sang tôi phối cho. (`9`) | giơ cuộn băng dính đen lên | — | `0.20s` | `14.1–17.0s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-13` | `8` | Bác Tám | Thôi, hàng độc để chú dùng riêng cho sang. (`9`) | gật gù nhìn Bố Lé nghiêm túc | — | `0.20s` | `17.0–19.9s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-14` | `1` | Cu Lươn | Quỹ lớp tháng này ạ. (`5`) | đứng khoanh tay nghiêm chỉnh | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `CBT-14` | `2` | Mẹ Lé | — | — | liếc tờ giấy, lặng lẽ mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình lên với ngón tay lơ lửng trên nút gọi | `0.00s` | `1.9–3.7s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-14` | `3` | Cu Lươn | — | — | nhìn ngón tay hai giây, lẳng lặng cầm bút gạch số cũ rồi sửa thành 35 | `0.00s` | `3.7–5.5s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-14` | `4` | Mẹ Lé | — | — | vẫn giữ nguyên ngón tay trên nút gọi, nhướn mày một cái | `0.00s` | `5.5–7.3s` | `1.80s` | `0.00s` | `PASS` |
| `CBT-14` | `5` | Cu Lươn | Thật đấy, không bớt được nữa đâu! (`7`) | thở dài, viết thêm chữ đủ bên cạnh rồi đẩy tờ giấy lại | — | `0.20s` | `7.3–9.8s` | `2.50s` | `2.06s` | `PASS` |
| `CBT-14` | `6` | Mẹ Lé | Ừ, lần sau khai luôn đỡ tốn pin mẹ. (`9`) | tắt màn hình, rút ba mươi lăm nghìn đưa con | — | `0.20s` | `9.8–12.7s` | `2.90s` | `2.65s` | `NEEDS_VOICE_VERIFICATION` |
| `CBT-14` | `7` | Cu Lươn | Thế công con tự sửa thì sao ạ? (`8`) | cầm tiền xong rón rén hỏi | — | `0.20s` | `12.7–15.5s` | `2.80s` | `2.35s` | `PASS` |
| `CBT-14` | `8` | Mẹ Lé | Để mẹ gọi cô hỏi. (`5`) | chạm nhẹ bật sáng màn hình điện thoại | — | `0.20s` | `15.5–17.4s` | `1.90s` | `1.47s` | `PASS` |
