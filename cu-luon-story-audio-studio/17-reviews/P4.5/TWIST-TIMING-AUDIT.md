# TWIST TIMING AUDIT — KIỂM ĐỊNH ĐỘ NHẠY 3 TỐC ĐỘ CHO 12 ĐOẠN (P4.5)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode twist` (không chấm độ hài, không giả định tốc độ voice chính thức).
- **Giả định dự toán (`ESTIMATED` — `NEEDS_VOICE_VERIFICATION`):** Kiểm tra đồng thời ở 3 tốc độ `3.2` / `3.4` / `3.6 tiếng/giây`, `pause = 0.20s` cho mỗi lượt có thoại, khung mục tiêu `12.0–25.0s`.
- **Đối chiếu đồng bộ:** 100% tên nhân vật và lời thoại trong nguồn timestamp đã được đối chiếu khớp tuyệt đối với [TWIST-BLIND-TEST.md](TWIST-BLIND-TEST.md).

## 1. Tóm tắt độ nhạy timing 3 tốc độ
- **Tổng số đoạn kiểm định:** **`12`** (`TWT-01`..`TWT-12`), phạm vi thời lượng `13.0s` – `24.6s`.
- **Tỷ lệ overflow theo tốc độ:** `3.2 tiếng/s`: **`5/12`** | `3.4 tiếng/s`: **`0/12`** | `3.6 tiếng/s`: **`0/12`**.
- **Phân loại độ nhạy:** **`7/12` `ROBUST`** | **`5/12` `VOICE_SENSITIVE`** | **`0/12` `TIMING_REWORK`**.

---

## 2. Bảng độ nhạy 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/s`) — 12 đoạn P4.5

| Mã Blind | Số lượt | Tiếng thoại | `speech@3.2` | `speech@3.4` | `speech@3.6` | `silent` | `pause` | Khai báo | Trạng thái `3.2` | Trạng thái `3.4` | Trạng thái `3.6` | Phân loại |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `TWT-01` | `6` | `43` | `13.44s` | `12.65s` | `11.94s` | `0.00s` | `1.20s` | `15.30s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `TWT-02` | `7` | `49` | `15.31s` | `14.41s` | `13.61s` | `3.20s` | `1.00s` | `19.60s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`VOICE_SENSITIVE`** |
| `TWT-03` | `7` | `50` | `15.62s` | `14.71s` | `13.89s` | `0.00s` | `1.40s` | `17.70s` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`ROBUST`** |
| `TWT-04` | `9` | `55` | `17.19s` | `16.18s` | `15.28s` | `0.00s` | `1.80s` | `20.00s` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`ROBUST`** |
| `TWT-05` | `6` | `41` | `12.81s` | `12.06s` | `11.39s` | `1.60s` | `1.00s` | `15.90s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `TWT-06` | `7` | `69` | `21.56s` | `20.29s` | `19.17s` | `1.60s` | `1.20s` | `24.60s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `PASS` | **`VOICE_SENSITIVE`** |
| `TWT-07` | `6` | `28` | `8.75s` | `8.24s` | `7.78s` | `3.20s` | `0.80s` | `13.00s` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`ROBUST`** |
| `TWT-08` | `6` | `61` | `19.06s` | `17.94s` | `16.94s` | `0.00s` | `1.20s` | `20.30s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `PASS` | **`VOICE_SENSITIVE`** |
| `TWT-09` | `10` | `66` | `20.62s` | `19.41s` | `18.33s` | `0.00s` | `2.00s` | `23.70s` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`ROBUST`** |
| `TWT-10` | `7` | `58` | `18.12s` | `17.06s` | `16.11s` | `0.00s` | `1.40s` | `19.90s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`VOICE_SENSITIVE`** |
| `TWT-11` | `6` | `64` | `20.00s` | `18.82s` | `17.78s` | `0.00s` | `1.20s` | `21.80s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `TWT-12` | `7` | `58` | `18.12s` | `17.06s` | `16.11s` | `1.60s` | `1.20s` | `21.20s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `PASS` | **`VOICE_SENSITIVE`** |

---

## 3. Chi tiết từng lượt thoại tại mức chuẩn `3.4 tiếng/s` — 12 đoạn P4.5

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái (`3.4`) |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `TWT-01` | `1` | Bà Hàng Xóm | Tám chục bán không cô? (`5`) | chỉ túi nho | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-01` | `2` | Nhân Viên | Dạ nho nhập đúng một trăm, em không bớt được ạ. (`11`) | cười tươi | — | `0.20s` | `1.9–5.6s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-01` | `3` | Bà Hàng Xóm | Đắt quá, tôi sang hàng bên kia. (`7`) | đặt túi nho xuống, quay lưng bước chậm ra cửa rồi ngoái lại | — | `0.20s` | `5.6–8.1s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-01` | `4` | Nhân Viên | Dạ bác đi thong thả ạ! (`6`) | cười vẫy tay cực lễ phép | — | `0.20s` | `8.1–10.3s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-01` | `5` | Bà Hàng Xóm | Hàng bên kia nghỉ. Gói tôi túi này. (`8`) | khựng lại ngay bậc cửa, ngó ra đường hai giây rồi lặng lẽ quay vào đặt tờ một trăm lên quầy | — | `0.20s` | `10.3–13.1s` | `2.80s` | `2.35s` | `PASS` |
| `TWT-01` | `6` | Nhân Viên | Dạ em gói sẵn rồi ạ. (`6`) | đã bỏ sẵn túi nho vào bịch từ nãy, đưa ra | — | `0.20s` | `13.1–15.3s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-02` | `1` | Bố Lé | Từ nay ai để dép lệch vạch này thì tự quét sân! (`12`) | chỉ vạch gạch hoa | — | `0.20s` | `0.0–4.0s` | `4.00s` | `3.53s` | `PASS` |
| `TWT-02` | `2` | Cu Lươn | Vâng, con nhớ rồi. (`4`) | đang ngồi buộc dây giày, gật đầu bình thường | — | `0.20s` | `4.0–5.5s` | `1.50s` | `1.18s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-02` | `3` | Mẹ Lé | Anh ơi, nồi canh sôi tràn bếp rồi kìa! (`9`) | gọi vọng từ trong bếp | — | `0.20s` | `5.5–8.6s` | `3.10s` | `2.65s` | `PASS` |
| `TWT-02` | `4` | Bố Lé | — | — | hốt hoảng đạp vội gót dép nhảy thẳng vào sàn nhà sạch, làm hai chiếc dép văng xiên xẹo ra ngoài vạch gạch | `0.00s` | `8.6–10.2s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-02` | `5` | Bố Lé | — | — | tắt bếp quay ra thấy dép lệch, lén dùng mũi chân gạt thẳng lại rồi ho khẽ quay vào phòng | `0.00s` | `10.2–11.8s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-02` | `6` | Mẹ Lé | Dép anh đá lệch từ nãy, còn vạch gạch đó em vừa lau xong. (`14`) | đứng ngay sau cửa chìa cây chổi ra | — | `0.20s` | `11.8–16.2s` | `4.40s` | `4.12s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-02` | `7` | Cu Lươn | Con không mách đâu, tại mẹ đứng ngay cửa bếp. (`10`) | ngồi trên ghế ngẩng lên rất ngoan | — | `0.20s` | `16.2–19.6s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-03` | `1` | Bố Lé | Xong chưa bố ơi? (`4`) | cười cứng hàm | — | `0.20s` | `0.0–1.5s` | `1.50s` | `1.18s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-03` | `2` | Ông Nội | Đứng yên! Đang đếm đến sáu rồi! (`7`) | nheo mắt nhìn màn hình cực nghiêm túc | — | `0.20s` | `1.5–4.0s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-03` | `3` | Mẹ Lé | Chụp ảnh mà hẹn giờ lâu thế ạ? (`8`) | giữ nguyên nụ cười | — | `0.20s` | `4.0–6.8s` | `2.80s` | `2.35s` | `PASS` |
| `TWT-03` | `4` | Ông Nội | Bảy... tám... chín... cười tươi lên! (`6`) | giữ chắc máy | — | `0.20s` | `6.8–9.0s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-03` | `5` | Cu Lươn | Ông ơi, ông bấm quay phim rồi! (`7`) | chạy lại ngó màn hình, khựng lại | — | `0.20s` | `9.0–11.5s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-03` | `6` | Bố Lé | Mỏi hết hàm, tưởng ông biết chụp... (`7`) | thở phào xoa má, lẩm bẩm | — | `0.20s` | `11.5–14.0s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-03` | `7` | Ông Nội | Đấy, câu nói xấu bố vừa vào hết tiếng rồi nhé. (`11`) | vẫn chưa bấm dừng, bình thản xoay màn hình lại | — | `0.20s` | `14.0–17.7s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-04` | `1` | Bác Tám | Cần xịn thế! Bao nhiêu chú? (`6`) | mắt sáng, cười tủm | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-04` | `2` | Bố Lé | Thanh lý, trăm nghìn thôi. (`5`) | liếc Mẹ Lé, hạ giọng | — | `0.20s` | `2.2–4.1s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-04` | `3` | Bác Tám | Hai trăm, để bác nhé! (`5`) | đặt tiền lên bàn, tỉnh bơ | — | `0.20s` | `4.1–6.0s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-04` | `4` | Mẹ Lé | Bán luôn! Lãi hẳn trăm! (`5`) | sáng mắt bước tới | — | `0.20s` | `6.0–7.9s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-04` | `5` | Bố Lé | Không bán được! (`3`) | ôm chặt cần vào ngực | — | `0.20s` | `7.9–9.1s` | `1.20s` | `0.88s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-04` | `6` | Bác Tám | Ba trăm. Chiều bác đi câu. (`6`) | đặt thêm tờ nữa chồng lên | — | `0.20s` | `9.1–11.3s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-04` | `7` | Mẹ Lé | Mua trăm bán ba trăm, tiếc gì?! (`7`) | chìa tay định cầm tiền | — | `0.20s` | `11.3–13.8s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-04` | `8` | Bố Lé | Bán ba trăm là lỗ bảy trăm đấy! (`8`) | toát mồ hôi lùi một bước, hạ giọng | — | `0.20s` | `13.8–16.6s` | `2.80s` | `2.35s` | `PASS` |
| `TWT-04` | `9` | Bác Tám | Thôi bác về, vợ chồng chú bàn lãi lỗ nhé. (`10`) | Mẹ Lé dừng tay quay sang nhìn Bố Lé; Bác Tám lẳng lặng cất tiền | — | `0.20s` | `16.6–20.0s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-05` | `1` | Bố Lé | Cu Lươn, tắt máy đi ngủ! Xem nhiều hỏng mắt! (`10`) | mắt vẫn dán màn hình, giọng nghiêm | — | `0.20s` | `0.0–3.4s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-05` | `2` | Cu Lươn | Con xem nốt hai phút ạ. (`6`) | ngồi nguyên chỗ | — | `0.20s` | `3.4–5.6s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-05` | `3` | Bố Lé | Một phút cũng không! Tí mẹ ra thu máy đừng kêu! (`11`) | không rời mắt khỏi màn hình | — | `0.20s` | `5.6–9.3s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-05` | `4` | Cu Lươn | — | — | nghe tiếng bước chân Mẹ Lé từ bếp đi ra, lập tức đặt gọn máy lên bàn mở vở ngồi thẳng lưng | `0.00s` | `9.3–10.9s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-05` | `5` | Mẹ Lé | Của anh hết hai phút rồi đấy. (`7`) | bước vào nhìn một giây rồi rút thẳng điện thoại trên tay Bố Lé | — | `0.20s` | `10.9–13.4s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-05` | `6` | Bố Lé | Ơ, anh đang xem thời sự mà! (`7`) | tay vẫn giơ không, mắt nhìn khoảng không | — | `0.20s` | `13.4–15.9s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-06` | `1` | Bà Hàng Xóm | Ôi khách sáo quá, nhà chị không ăn đồ ngọt đâu! (`11`) | xua tay | — | `0.20s` | `0.0–3.7s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-06` | `2` | Mẹ Lé | Ít đường lắm chị, ăn với trà hợp lắm. (`9`) | mỉm cười | — | `0.20s` | `3.7–6.8s` | `3.10s` | `2.65s` | `PASS` |
| `TWT-06` | `3` | Bà Hàng Xóm | Thôi chị ngại lắm... mà em mua hàng nào thế, hộp đẹp nhỉ? (`13`) | nhấc nhẹ túi bánh ước lượng | — | `0.20s` | `6.8–11.2s` | `4.40s` | `3.82s` | `PASS` |
| `TWT-06` | `4` | Mẹ Lé | Thế để em mang về ạ. (`6`) | vờ kéo nhẹ quai túi lại | — | `0.20s` | `11.2–13.4s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-06` | `5` | Bà Hàng Xóm | Thôi nhận cho em vui... mà hộp này đắt không? (`10`) | giữ chặt quai túi không buông | — | `0.20s` | `13.4–16.8s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-06` | `6` | Mẹ Lé | Không đắt đâu chị. Hộp này hôm qua chị biếu nhà em, chắc chị quên bóc tem tên dưới đáy. (`20`) | cười nhẹ | — | `0.20s` | `16.8–23.0s` | `6.20s` | `5.88s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-06` | `7` | Bà Hàng Xóm | — | — | lật đáy hộp bánh lên thấy mẩu tem tên mình, đứng hình | `0.00s` | `23.0–24.6s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-07` | `1` | Bố Lé | Từ nay ai để dép lệch vạch này thì tự quét sân! (`12`) | chỉ vạch gạch hoa | — | `0.20s` | `0.0–4.0s` | `4.00s` | `3.53s` | `PASS` |
| `TWT-07` | `2` | Cu Lươn | Vâng, con nhớ rồi. (`4`) | đang ngồi buộc dây giày, gật đầu bình thường | — | `0.20s` | `4.0–5.5s` | `1.50s` | `1.18s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-07` | `3` | Mẹ Lé | Anh ơi, nồi canh sôi tràn bếp rồi kìa! (`9`) | gọi vọng từ trong bếp | — | `0.20s` | `5.5–8.6s` | `3.10s` | `2.65s` | `PASS` |
| `TWT-07` | `4` | Bố Lé | — | — | hốt hoảng đạp vội gót dép nhảy thẳng vào sàn nhà sạch, làm hai chiếc dép văng xiên xẹo ra ngoài vạch gạch | `0.00s` | `8.6–10.2s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-07` | `5` | Cu Lươn | — | — | Bố Lé tắt bếp đi ra nhìn đôi dép nằm lệch; Cu Lươn đã dựng sẵn cây chổi ngay sát vạch gạch rồi lẳng lặng đi vào nhà không nói nửa lời | `0.00s` | `10.2–11.8s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-07` | `6` | Bố Lé | Ừ... thì quét. (`3`) | nhìn cây chổi, thở dài cầm lên | — | `0.20s` | `11.8–13.0s` | `1.20s` | `0.88s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-08` | `1` | Bà Hàng Xóm | Tám chục bán không cô? (`5`) | chỉ túi nho | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-08` | `2` | Nhân Viên | Dạ nho nhập đúng một trăm, em không bớt được ạ. (`11`) | cười tươi | — | `0.20s` | `1.9–5.6s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-08` | `3` | Bà Hàng Xóm | Đắt quá, tôi sang hàng bên kia. (`7`) | đặt túi nho xuống, quay lưng bước chậm ra cửa rồi ngoái lại | — | `0.20s` | `5.6–8.1s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-08` | `4` | Nhân Viên | Dạ bác đi thong thả ạ! (`6`) | cười vẫy tay cực lễ phép | — | `0.20s` | `8.1–10.3s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-08` | `5` | Bà Hàng Xóm | Bên kia bán tám chục thật. Cô bán tôi thêm túi tám chục nhé? (`14`) | đi ra ngoài lát sau quay lại, giơ túi nho y hệt | — | `0.20s` | `10.3–14.7s` | `4.40s` | `4.12s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-08` | `6` | Nhân Viên | Dạ hàng bên kia nhà em luôn ạ, mẹ em vừa nhắn bác quên trả tiền túi đấy. (`18`) | nhìn túi nho trên tay bà, cười lễ phép | — | `0.20s` | `14.7–20.3s` | `5.60s` | `5.29s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-09` | `1` | Bác Tám | Cần xịn thế! Bao nhiêu chú? (`6`) | mắt sáng, cười tủm | — | `0.20s` | `0.0–2.2s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-09` | `2` | Bố Lé | Thanh lý, trăm nghìn thôi. (`5`) | liếc Mẹ Lé, hạ giọng | — | `0.20s` | `2.2–4.1s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-09` | `3` | Bác Tám | Hai trăm, để bác nhé! (`5`) | đặt tiền lên bàn, tỉnh bơ | — | `0.20s` | `4.1–6.0s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-09` | `4` | Mẹ Lé | Bán luôn! Lãi hẳn trăm! (`5`) | sáng mắt bước tới | — | `0.20s` | `6.0–7.9s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-09` | `5` | Bố Lé | Không bán được! (`3`) | ôm chặt cần vào ngực | — | `0.20s` | `7.9–9.1s` | `1.20s` | `0.88s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-09` | `6` | Bác Tám | Ba trăm. Chiều bác đi câu. (`6`) | đặt thêm tờ nữa chồng lên | — | `0.20s` | `9.1–11.3s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-09` | `7` | Mẹ Lé | Mua trăm bán ba trăm, tiếc gì?! (`7`) | chìa tay định cầm tiền | — | `0.20s` | `11.3–13.8s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-09` | `8` | Bố Lé | Cần này em hứa tặng ông anh rồi! (`8`) | cắn răng giữ sĩ diện | — | `0.20s` | `13.8–16.6s` | `2.80s` | `2.35s` | `PASS` |
| `TWT-09` | `9` | Mẹ Lé | Thế gửi em tờ hóa đơn chín trăm chín này nhé. (`11`) | bình tĩnh nhấc hộp đựng cần lật mặt sau | — | `0.20s` | `16.6–20.3s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-09` | `10` | Bác Tám | Đấy, trả ba trăm cho đỡ ngại mà không chịu. (`10`) | bật cười đứng dậy | — | `0.20s` | `20.3–23.7s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-10` | `1` | Bố Lé | Xong chưa bố ơi? (`4`) | cười cứng hàm | — | `0.20s` | `0.0–1.5s` | `1.50s` | `1.18s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-10` | `2` | Ông Nội | Đứng yên! Đang đếm đến sáu rồi! (`7`) | nheo mắt nhìn màn hình cực nghiêm túc | — | `0.20s` | `1.5–4.0s` | `2.50s` | `2.06s` | `PASS` |
| `TWT-10` | `3` | Mẹ Lé | Chụp ảnh mà hẹn giờ lâu thế ạ? (`8`) | giữ nguyên nụ cười | — | `0.20s` | `4.0–6.8s` | `2.80s` | `2.35s` | `PASS` |
| `TWT-10` | `4` | Ông Nội | Bảy... tám... chín... cười tươi lên! (`6`) | giữ chắc máy | — | `0.20s` | `6.8–9.0s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-10` | `5` | Cu Lươn | Ông ơi, chấm đỏ là đang quay phim ạ. (`9`) | chạy lại ngó màn hình, khựng lại | — | `0.20s` | `9.0–12.1s` | `3.10s` | `2.65s` | `PASS` |
| `TWT-10` | `6` | Ông Nội | Ừ, biết rồi. Quay đỡ phải chụp lại, lát cắt ảnh đẹp thì lấy. (`14`) | gật gù bình thản | — | `0.20s` | `12.1–16.5s` | `4.40s` | `4.12s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-10` | `7` | Bố Lé | Thế sao bố bắt cả nhà đứng im mười giây?! (`10`) | xoa hai bên má | — | `0.20s` | `16.5–19.9s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-11` | `1` | Bà Hàng Xóm | Ôi khách sáo quá, nhà chị không ăn đồ ngọt đâu! (`11`) | xua tay | — | `0.20s` | `0.0–3.7s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-11` | `2` | Mẹ Lé | Ít đường lắm chị, ăn với trà hợp lắm. (`9`) | mỉm cười | — | `0.20s` | `3.7–6.8s` | `3.10s` | `2.65s` | `PASS` |
| `TWT-11` | `3` | Bà Hàng Xóm | Thôi chị ngại lắm... mà em mua hàng nào thế, hộp đẹp nhỉ? (`13`) | nhấc nhẹ túi bánh ước lượng | — | `0.20s` | `6.8–11.2s` | `4.40s` | `3.82s` | `PASS` |
| `TWT-11` | `4` | Mẹ Lé | Thế chị không ăn ngọt thì em mang về cho ông nội vậy. (`13`) | vờ kéo nhẹ quai túi lại | — | `0.20s` | `11.2–15.6s` | `4.40s` | `3.82s` | `PASS` |
| `TWT-11` | `5` | Bà Hàng Xóm | Ấy khoan! Em mất công sang rồi, chị nhận cho em vui! (`12`) | giữ chặt quai túi không buông | — | `0.20s` | `15.6–19.6s` | `4.00s` | `3.53s` | `PASS` |
| `TWT-11` | `6` | Mẹ Lé | Vâng, miễn chị vui là được. (`6`) | buông tay, cười tỉnh bơ | — | `0.20s` | `19.6–21.8s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-12` | `1` | Bố Lé | Cu Lươn, tắt máy đi ngủ! Xem nhiều hỏng mắt! (`10`) | mắt vẫn dán màn hình, giọng nghiêm | — | `0.20s` | `0.0–3.4s` | `3.40s` | `2.94s` | `PASS` |
| `TWT-12` | `2` | Cu Lươn | Con xem nốt hai phút ạ. (`6`) | ngồi nguyên chỗ | — | `0.20s` | `3.4–5.6s` | `2.20s` | `1.76s` | `PASS` |
| `TWT-12` | `3` | Bố Lé | Một phút cũng không! Tí mẹ ra thu máy đừng kêu! (`11`) | không rời mắt khỏi màn hình | — | `0.20s` | `5.6–9.3s` | `3.70s` | `3.24s` | `PASS` |
| `TWT-12` | `4` | Cu Lươn | — | — | nghe bước chân Mẹ Lé, cất máy mở vở cực nhanh; Mẹ Lé bước ra thu ngay điện thoại Bố Lé | `0.00s` | `9.3–10.9s` | `1.60s` | `0.00s` | `PASS` |
| `TWT-12` | `5` | Bố Lé | Nó vừa mới cất đấy! (`5`) | ấm ức chỉ sang con | — | `0.20s` | `10.9–12.8s` | `1.90s` | `1.47s` | `PASS` |
| `TWT-12` | `6` | Mẹ Lé | Nó xem bài giảng, còn anh đang chốt đơn cần câu lúc mười giờ đêm. (`15`) | liếc màn hình máy Bố Lé | — | `0.20s` | `12.8–17.5s` | `4.70s` | `4.41s` | `NEEDS_VOICE_VERIFICATION` |
| `TWT-12` | `7` | Cu Lươn | Nãy con gửi nhầm link bài cho mẹ hỏi hộ ạ. (`11`) | gật đầu lễ phép | — | `0.20s` | `17.5–21.2s` | `3.70s` | `3.24s` | `PASS` |
