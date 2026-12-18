# FULL SCRIPT TIMING AUDIT — KIỂM ĐỊNH ĐỘ NHẠY 3 TỐC ĐỘ CHO 5 KỊCH BẢN (P4.6)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode fullscript` (đọc trực tiếp nguồn sự thật duy nhất từ [FULL-SCRIPT-BLIND-TEST.md](FULL-SCRIPT-BLIND-TEST.md), không chấm độ hài).
- **3 tốc độ dự toán (`ESTIMATED` — chưa phải voice thật, chưa sinh audio):** `3.2 tiếng/giây`, `3.4 tiếng/giây`, `3.6 tiếng/giây`; `pause = 0.20s`/lượt thoại; khung linh hoạt `10.0–35.0s`.
- **Nguyên tắc tách lớp:** Tách riêng `spoken_text`, `acting_direction` (song song — không tính trùng thời lượng), `silent_action`, `pause`, `reaction_beat`, và `total_estimated_duration`.

## 1. Tóm tắt độ nhạy timing tổng thể
- **Tổng số kịch bản kiểm định:** **`5`** (`FSB-01`..`FSB-05`).
- **Phân loại 3 tốc độ:** **`3/5`** `ROBUST` | **`2/5`** `VOICE_SENSITIVE` | **`0/5`** `TIMING_REWORK`.
- **Phạm vi thời lượng thực tế (`ESTIMATED`):** `10.8s` – `24.4s`.

---

## 2. Ma trận độ nhạy 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/s`) — 5 kịch bản

| Mã | Phân khúc thời lượng | Lượt | Tiếng | `speech (3.4)` | `silent_act` | `reaction_beat` | `pause` | `total_est` | `3.2/s` | `3.4/s` | `3.6/s` | Phân loại |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `FSB-01` | Standard Short (16–25s) | `9` | `58` | `17.06s` | `3.40s` | `0.00s` | `1.40s` | `23.6s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `FSB-02` | Standard Short (16–25s) | `7` | `56` | `16.47s` | `0.00s` | `1.60s` | `1.20s` | `20.7s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `PASS` | **`VOICE_SENSITIVE`** |
| `FSB-03` | Micro Short (10–15s) | `5` | `19` | `5.59s` | `3.60s` | `0.00s` | `0.60s` | `10.8s` | `PASS` | `PASS` | `PASS` | **`ROBUST`** |
| `FSB-04` | Standard Short (16–25s) | `10` | `47` | `13.82s` | `0.00s` | `1.60s` | `1.80s` | `20.6s` | `PASS` | `PASS` | `PASS` | **`ROBUST`** |
| `FSB-05` | Standard Short (16–25s) | `10` | `61` | `17.94s` | `1.20s` | `1.20s` | `1.60s` | `24.4s` | `TIMING_OVERFLOW` | `NEEDS_VOICE_VERIFICATION` | `NEEDS_VOICE_VERIFICATION` | **`VOICE_SENSITIVE`** |

---

## 3. Chi tiết tách lớp từng lượt thoại ở mức cơ sở `3.4 tiếng/giây` — 5 kịch bản

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `reaction_beat` | `pause` | `start–end` | `avail` | `est_3.4` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `FSB-01` | `1` | Bác Tám | — | — | lẳng lặng bê chậu quất kê sát mép tường hứng đúng dòng nước rỏ xuống | — | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `FSB-01` | `2` | Bố Lé | — | — | ngó thấy, lia nhẹ vòi sang trái — Bác Tám lập tức nhích chậu quất sang trái khớp từng phân | — | `0.00s` | `1.8–3.4s` | `1.60s` | `0.00s` | `PASS` |
| `FSB-01` | `3` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | — | `0.20s` | `3.4–6.5s` | `3.10s` | `2.65s` | `PASS` |
| `FSB-01` | `4` | Bố Lé | Sao bác biết hôm qua nó mạnh? (`7`) | khựng tay, ngó sang | — | — | `0.20s` | `6.5–9.0s` | `2.50s` | `2.06s` | `PASS` |
| `FSB-01` | `5` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất sát mép tường | — | — | `0.20s` | `9.0–12.4s` | `3.40s` | `2.94s` | `PASS` |
| `FSB-01` | `6` | Bố Lé | Nước nhà em yếu thật, thôi em nghỉ! (`8`) | vặn khóa vòi nước cái rụp | — | — | `0.20s` | `12.4–15.2s` | `2.80s` | `2.35s` | `PASS` |
| `FSB-01` | `7` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất dịch sang sát ống thoát nước điều hòa nhà Bố Lé | — | — | `0.20s` | `15.2–17.7s` | `2.50s` | `2.06s` | `PASS` |
| `FSB-01` | `8` | Bố Lé | Bác tính cả giờ bật điều hòa nhà em à?! (`10`) | nhìn ống điều hòa đang nhỏ tong tỏng xuống đúng gốc quất | — | — | `0.20s` | `17.7–21.1s` | `3.40s` | `2.94s` | `PASS` |
| `FSB-01` | `9` | Bác Tám | Tám giờ bật, nhỏ đều đến sáng. (`7`) | nhìn đồng hồ, mặt tỉnh bơ | — | — | `0.20s` | `21.1–23.6s` | `2.50s` | `2.06s` | `PASS` |
| `FSB-02` | `1` | Nhân Viên | Áo này lên dáng chuẩn lắm anh ạ! (`8`) | cười tươi | — | — | `0.20s` | `0.0–2.8s` | `2.80s` | `2.35s` | `PASS` |
| `FSB-02` | `2` | Bố Lé | — | — | — | gật gù hài lòng rồi tiện tay lật thẻ giá ghi 2.500.000đ ở gấu áo, khựng mặt nửa giây | `0.00s` | `2.8–4.4s` | `1.60s` | `0.00s` | `PASS` |
| `FSB-02` | `3` | Bố Lé | Chất được đấy. Để anh đi một vòng rồi quay lại nhé. (`12`) | cởi vội áo trả lại cực bình tĩnh | — | — | `0.20s` | `4.4–8.2s` | `3.80s` | `3.53s` | `NEEDS_VOICE_VERIFICATION` |
| `FSB-02` | `4` | Nhân Viên | Dạ vâng, anh cứ xem thêm ạ. (`7`) | đón áo, giữ nụ cười lịch sự | — | — | `0.20s` | `8.2–10.7s` | `2.50s` | `2.06s` | `PASS` |
| `FSB-02` | `5` | Cu Lươn | Đi một vòng này có quay lại thật không, hay giống hôm xem giày ạ? (`15`) | níu áo bố, ngước lên hỏi rất thật thà trước mặt Nhân Viên | — | — | `0.20s` | `10.7–15.5s` | `4.80s` | `4.41s` | `NEEDS_VOICE_VERIFICATION` |
| `FSB-02` | `6` | Bố Lé | Đi ăn kem con! (`4`) | đứng hình, ho khẽ rồi kéo vội tay con bước thẳng ra cửa | — | — | `0.20s` | `15.5–17.3s` | `1.80s` | `1.18s` | `PASS` |
| `FSB-02` | `7` | Nhân Viên | Dạ hai bố con đi một vòng vui vẻ ạ! (`10`) | vẫy tay cực tươi tiễn ra cửa | — | — | `0.20s` | `17.3–20.7s` | `3.40s` | `2.94s` | `PASS` |
| `FSB-03` | `1` | Bố Lé | Gắp cho con miếng ngon nhất. (`6`) | liếc con rồi gắp miếng nạc khô đặt vào bát Cu Lươn | — | — | `0.20s` | `0.0–2.3s` | `2.30s` | `1.76s` | `PASS` |
| `FSB-03` | `2` | Cu Lươn | — | — | không nói lời nào, lẳng lặng gắp đúng miếng nạc đó bỏ sang bát Mẹ Lé | — | `0.00s` | `2.3–4.1s` | `1.80s` | `0.00s` | `PASS` |
| `FSB-03` | `3` | Mẹ Lé | — | — | không nói lời nào, lẳng lặng gắp tiếp miếng nạc đó đặt thẳng về bát Bố Lé | — | `0.00s` | `4.1–5.9s` | `1.80s` | `0.00s` | `PASS` |
| `FSB-03` | `4` | Bố Lé | Ơ, thế miếng này của ai? (`6`) | nhìn miếng nạc quay đúng một vòng về bát mình | — | — | `0.20s` | `5.9–8.2s` | `2.30s` | `1.76s` | `PASS` |
| `FSB-03` | `5` | Cu Lươn | Của bố ạ. Miếng ngon nhất mà. (`7`) | đã kịp nhai gọn miếng ba chỉ, gật đầu lễ phép | — | — | `0.20s` | `8.2–10.8s` | `2.60s` | `2.06s` | `PASS` |
| `FSB-04` | `1` | Bác Tám | Cần xịn thế! Bao nhiêu chú? (`6`) | mắt sáng, cười tủm | — | — | `0.20s` | `0.0–2.3s` | `2.30s` | `1.76s` | `PASS` |
| `FSB-04` | `2` | Bố Lé | Thanh lý, trăm nghìn thôi. (`5`) | liếc Mẹ Lé, hạ giọng | — | — | `0.20s` | `2.3–4.3s` | `2.00s` | `1.47s` | `PASS` |
| `FSB-04` | `3` | Bác Tám | Hai trăm, để bác nhé! (`5`) | rút ví đặt tiền lên bàn, tỉnh bơ | — | — | `0.20s` | `4.3–6.3s` | `2.00s` | `1.47s` | `PASS` |
| `FSB-04` | `4` | Mẹ Lé | Bán luôn! Lãi hẳn trăm! (`5`) | sáng mắt bước tới | — | — | `0.20s` | `6.3–8.3s` | `2.00s` | `1.47s` | `PASS` |
| `FSB-04` | `5` | Bố Lé | Không bán được! (`3`) | ôm chặt cần câu vào ngực | — | — | `0.20s` | `8.3–9.8s` | `1.50s` | `0.88s` | `PASS` |
| `FSB-04` | `6` | Bác Tám | Ba trăm. Chiều bác đi câu. (`6`) | đặt thêm tờ nữa chồng lên | — | — | `0.20s` | `9.8–12.1s` | `2.30s` | `1.76s` | `PASS` |
| `FSB-04` | `7` | Mẹ Lé | Mua trăm bán ba trăm, tiếc gì?! (`7`) | chìa tay định cầm tiền | — | — | `0.20s` | `12.1–14.7s` | `2.60s` | `2.06s` | `PASS` |
| `FSB-04` | `8` | Bố Lé | Bán ba trăm là lỗ bảy trăm đấy! (`8`) | toát mồ hôi lùi một bước, buột miệng | — | — | `0.20s` | `14.7–17.6s` | `2.90s` | `2.35s` | `PASS` |
| `FSB-04` | `9` | Mẹ Lé | Bảy trăm? (`2`) | dừng tay cầm tiền, từ từ quay sang nhìn Bố Lé | — | — | `0.20s` | `17.6–19.0s` | `1.40s` | `0.59s` | `PASS` |
| `FSB-04` | `10` | Bác Tám | — | — | — | lẳng lặng cất tiền vào túi, quay bước rút lui ra cửa | `0.00s` | `19.0–20.6s` | `1.60s` | `0.00s` | `PASS` |
| `FSB-05` | `1` | Cu Lươn | Mẹ ơi, đóng quỹ lớp năm chục. (`7`) | khoanh tay lễ phép | — | — | `0.20s` | `0.0–2.6s` | `2.60s` | `2.06s` | `PASS` |
| `FSB-05` | `2` | Mẹ Lé | Để mẹ gọi hỏi số tài khoản cô. (`8`) | mở danh bạ kéo tới mục Cô chủ nhiệm, giơ màn hình với ngón tay lơ lửng trên nút gọi | — | — | `0.20s` | `2.6–5.5s` | `2.90s` | `2.35s` | `PASS` |
| `FSB-05` | `3` | Cu Lươn | Ơ... cô thu tiền mặt ạ! (`6`) | chớp mắt khựng lại | — | — | `0.20s` | `5.5–7.5s` | `2.00s` | `1.76s` | `NEEDS_VOICE_VERIFICATION` |
| `FSB-05` | `4` | Mẹ Lé | — | — | — | giữ nguyên ngón tay trên nút gọi, nhướn mày một cái | `0.00s` | `7.5–8.7s` | `1.20s` | `0.00s` | `PASS` |
| `FSB-05` | `5` | Cu Lươn | Khoan! Hình như bốn chục thôi mẹ ạ. (`8`) | vội xua tay hạ giọng | — | — | `0.20s` | `8.7–11.6s` | `2.90s` | `2.35s` | `PASS` |
| `FSB-05` | `6` | Mẹ Lé | — | — | khẽ hạ ngón tay sát màn hình hơn một phân | — | `0.00s` | `11.6–12.8s` | `1.20s` | `0.00s` | `PASS` |
| `FSB-05` | `7` | Cu Lươn | Ba lăm ạ. Thật đấy, không bớt được nữa đâu! (`10`) | thở dài gãi tai | — | — | `0.20s` | `12.8–16.3s` | `3.50s` | `2.94s` | `PASS` |
| `FSB-05` | `8` | Mẹ Lé | Ừ, lần sau khai luôn đỡ tốn pin mẹ. (`9`) | tắt màn hình, rút ba mươi lăm nghìn đưa con | — | — | `0.20s` | `16.3–19.5s` | `3.20s` | `2.65s` | `PASS` |
| `FSB-05` | `9` | Cu Lươn | Thế công con khai thật thì sao ạ? (`8`) | cầm tiền xong rón rén hỏi thêm | — | — | `0.20s` | `19.5–22.4s` | `2.90s` | `2.35s` | `PASS` |
| `FSB-05` | `10` | Mẹ Lé | Để mẹ gọi cô hỏi. (`5`) | chạm nhẹ bật sáng màn hình điện thoại | — | — | `0.20s` | `22.4–24.4s` | `2.00s` | `1.47s` | `PASS` |
