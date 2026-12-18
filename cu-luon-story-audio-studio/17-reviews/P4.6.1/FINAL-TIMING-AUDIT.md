# FULL SCRIPT TIMING AUDIT — KIỂM ĐỊNH ĐỘ NHẠY 3 TỐC ĐỘ CHO 5 KỊCH BẢN (P4.6.1)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode fullscript` (đọc trực tiếp nguồn sự thật duy nhất từ [FINAL-SCRIPT-BLIND-TEST.md](FINAL-SCRIPT-BLIND-TEST.md), không chấm độ hài).
- **3 tốc độ dự toán (`ESTIMATED` — chưa phải voice thật, chưa sinh audio):** `3.2 tiếng/giây`, `3.4 tiếng/giây`, `3.6 tiếng/giây`; `pause = 0.20s`/lượt thoại; khung linh hoạt `10.0–35.0s`.
- **Nguyên tắc tách lớp:** Tách riêng `spoken_text`, `acting_direction` (song song — không tính trùng thời lượng), `silent_action`, `pause`, `reaction_beat`, và `total_estimated_duration`.

## 1. Tóm tắt độ nhạy timing tổng thể
- **Tổng số kịch bản kiểm định:** **`5`** (`F2B-01`..`F2B-05`).
- **Phân loại 3 tốc độ:** **`5/5`** `ROBUST` | **`0/5`** `VOICE_SENSITIVE` | **`0/5`** `TIMING_REWORK`.
- **Phạm vi thời lượng thực tế (`ESTIMATED`):** `16.1s` – `20.4s`.

---

## 2. Ma trận độ nhạy 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/s`) — 5 kịch bản

| Mã | Phân khúc thời lượng | Lượt | Tiếng | `speech (3.4)` | `silent_act` | `reaction_beat` | `pause` | `total_est` | `3.2/s` | `3.4/s` | `3.6/s` | Phân loại |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `F2B-01` | Standard Short (16–25s) | `7` | `47` | `13.82s` | `3.60s` | `0.00s` | `1.00s` | `20.4s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `F2B-02` | Standard Short (16–25s) | `7` | `46` | `13.53s` | `1.80s` | `0.00s` | `1.20s` | `19.0s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `F2B-03` | Standard Short (16–25s) | `7` | `39` | `11.47s` | `2.00s` | `1.80s` | `1.00s` | `18.3s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `F2B-04` | Standard Short (16–25s) | `8` | `44` | `12.94s` | `1.20s` | `1.20s` | `1.20s` | `19.0s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |
| `F2B-05` | Standard Short (16–25s) | `7` | `29` | `8.53s` | `3.60s` | `1.80s` | `0.80s` | `16.1s` | `NEEDS_VOICE_VERIFICATION` | `PASS` | `PASS` | **`ROBUST`** |

---

## 3. Chi tiết tách lớp từng lượt thoại ở mức cơ sở `3.4 tiếng/giây` — 5 kịch bản

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `reaction_beat` | `pause` | `start–end` | `avail` | `est_3.4` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `F2B-01` | `1` | Bố Lé | Đi buffet cấm uống nước! Uống no bụng là lỗ vốn! (`11`) | đẩy cốc trà đá ra xa | — | — | `0.20s` | `0.0–3.8s` | `3.80s` | `3.24s` | `PASS` |
| `F2B-01` | `2` | Cu Lươn | Dạ, con ăn mỗi thịt thôi ạ. (`7`) | gật đầu rất ngoan | — | — | `0.20s` | `3.8–6.4s` | `2.60s` | `2.06s` | `PASS` |
| `F2B-01` | `3` | Bố Lé | — | — | gắp miếng nướng chấm đẫm sốt nhai một cái liền nhăn mặt ho sặc vì mặn chát | — | `0.00s` | `6.4–8.2s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-01` | `4` | Bố Lé | — | — | vội vơ cốc trà đá tu một hơi cạn sạch | — | `0.00s` | `8.2–10.0s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-01` | `5` | Cu Lươn | Bố ơi, thế giờ lỗ bao nhiêu rồi ạ? (`9`) | chống cằm nhìn cốc nước rỗng | — | — | `0.20s` | `10.0–13.2s` | `3.20s` | `2.65s` | `PASS` |
| `F2B-01` | `6` | Bố Lé | Đấy là tráng miệng cho thông cổ để ăn tiếp! (`10`) | chùi mép, vờ bình tĩnh rót thêm cốc nữa | — | — | `0.20s` | `13.2–16.8s` | `3.60s` | `2.94s` | `PASS` |
| `F2B-01` | `7` | Cu Lươn | Dạ, thế con lót dạ cho đỡ sốc thịt ạ. (`10`) | kéo bát cơm chiên về phía mình | — | — | `0.20s` | `16.8–20.4s` | `3.60s` | `2.94s` | `PASS` |
| `F2B-02` | `1` | Bác Tám | — | — | lẳng lặng nhích chậu quất sát mép tường hứng đúng dòng nước lan rỏ xuống | — | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-02` | `2` | Bác Tám | Vòi nhà chú nay yếu hơn hôm qua đấy! (`9`) | gọi vọng qua tường | — | — | `0.20s` | `1.8–4.9s` | `3.10s` | `2.65s` | `PASS` |
| `F2B-02` | `3` | Bố Lé | Sao bác biết hôm qua mạnh? (`6`) | khựng tay, ngó sang | — | — | `0.20s` | `4.9–7.4s` | `2.50s` | `1.76s` | `PASS` |
| `F2B-02` | `4` | Bác Tám | Hôm qua năm phút đầy gốc. Nay mới ướt mặt. (`10`) | chỉ chậu quất sát tường | — | — | `0.20s` | `7.4–10.8s` | `3.40s` | `2.94s` | `PASS` |
| `F2B-02` | `5` | Bố Lé | Yếu thật, thôi em nghỉ! (`5`) | khóa vòi nước cái rụp | — | — | `0.20s` | `10.8–13.0s` | `2.20s` | `1.47s` | `PASS` |
| `F2B-02` | `6` | Bác Tám | Không sao, bên này vẫn nhỏ đều. (`7`) | bình thản bê chậu quất sang sát ống nước điều hòa đang nhỏ giọt | — | — | `0.20s` | `13.0–15.6s` | `2.60s` | `2.06s` | `PASS` |
| `F2B-02` | `7` | Bố Lé | Bác tính cả giờ nghỉ trưa nhà em à?! (`9`) | nhìn ống điều hòa đang nhỏ xuống gốc quất, đứng hình | — | — | `0.20s` | `15.6–19.0s` | `3.40s` | `2.65s` | `PASS` |
| `F2B-03` | `1` | Mẹ Lé | Anh rút sạc ra em đun nước tí. (`8`) | giơ phích ấm nước | — | — | `0.20s` | `0.0–2.8s` | `2.80s` | `2.35s` | `PASS` |
| `F2B-03` | `2` | Bố Lé | Máy anh sắp sập! Đợi mười phút! (`7`) | ôm máy không ngẩng lên | — | — | `0.20s` | `2.8–5.6s` | `2.80s` | `2.06s` | `PASS` |
| `F2B-03` | `3` | Cu Lươn | Để con cắm hộ mẹ ạ! (`6`) | bật dậy rút phắt sạc Bố Lé, cắm ngay phích ấm nước | — | — | `0.20s` | `5.6–8.0s` | `2.40s` | `1.76s` | `PASS` |
| `F2B-03` | `4` | Bố Lé | Ơ thằng này! Máy bố còn hai phần trăm! (`9`) | giật mình ngẩng lên | — | — | `0.20s` | `8.0–11.4s` | `3.40s` | `2.65s` | `PASS` |
| `F2B-03` | `5` | Mẹ Lé | Con ngoan, biết nghĩ cho mẹ hơn bố nó. (`9`) | xoa đầu con | — | — | `0.20s` | `11.4–14.5s` | `3.10s` | `2.65s` | `PASS` |
| `F2B-03` | `6` | Cu Lươn | — | — | cười hiền, vòng tay ra sau lưng TV cắm phập dây sạc máy mình vào cổng USB | — | `0.00s` | `14.5–16.5s` | `2.00s` | `0.00s` | `PASS` |
| `F2B-03` | `7` | Bố Lé | — | — | — | nhìn màn hình máy tính bảng Cu Lươn bật báo sạc, đứng hình tay cầm cục sạc | `0.00s` | `16.5–18.3s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-04` | `1` | Cu Lươn | Mẹ ơi, đóng quỹ lớp năm chục. (`7`) | khoanh tay lễ phép | — | — | `0.20s` | `0.0–2.6s` | `2.60s` | `2.06s` | `PASS` |
| `F2B-04` | `2` | Mẹ Lé | Để mẹ gọi hỏi số tài khoản cô. (`8`) | mở danh bạ "Cô chủ nhiệm", ngón tay lơ lửng nút gọi | — | — | `0.20s` | `2.6–5.5s` | `2.90s` | `2.35s` | `PASS` |
| `F2B-04` | `3` | Cu Lươn | Cô thu tiền mặt ạ! (`5`) | chớp mắt khựng lại | — | — | `0.20s` | `5.5–7.5s` | `2.00s` | `1.47s` | `PASS` |
| `F2B-04` | `4` | Mẹ Lé | — | — | — | giữ nguyên ngón tay trên nút gọi, nhướn mày | `0.00s` | `7.5–8.7s` | `1.20s` | `0.00s` | `PASS` |
| `F2B-04` | `5` | Cu Lươn | Khoan! Bốn chục thôi mẹ ạ. (`6`) | vội xua tay | — | — | `0.20s` | `8.7–11.3s` | `2.60s` | `1.76s` | `PASS` |
| `F2B-04` | `6` | Mẹ Lé | — | — | khẽ hạ ngón tay sát màn hình hơn một phân | — | `0.00s` | `11.3–12.5s` | `1.20s` | `0.00s` | `PASS` |
| `F2B-04` | `7` | Cu Lươn | Ba lăm ạ! Thật đấy, không bớt nữa đâu! (`9`) | thở dài gãi tai | — | — | `0.20s` | `12.5–15.7s` | `3.20s` | `2.65s` | `PASS` |
| `F2B-04` | `8` | Mẹ Lé | Ừ, lần sau khai luôn đỡ tốn pin mẹ. (`9`) | tắt màn hình, rút ba mươi lăm nghìn đưa con | — | — | `0.20s` | `15.7–19.0s` | `3.30s` | `2.65s` | `PASS` |
| `F2B-05` | `1` | Bố Lé | — | — | — | né sang trái nhường đường — Bác Tám bước đúng sang cùng phía, hai người khựng lại đối mặt | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-05` | `2` | Bố Lé | Ấy, bác đi bên này đi! (`6`) | cười gượng | — | — | `0.20s` | `1.8–4.0s` | `2.20s` | `1.76s` | `PASS` |
| `F2B-05` | `3` | Bác Tám | — | — | bước sang phải — Bố Lé cũng bước sang phải y hệt, cả hai lại chặn đầu nhau | — | `0.00s` | `4.0–5.8s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-05` | `4` | Bác Tám | Chú đánh võng trêu bác đấy à? (`7`) | nheo mắt | — | — | `0.20s` | `5.8–8.3s` | `2.50s` | `2.06s` | `PASS` |
| `F2B-05` | `5` | Bố Lé | Đâu, bác cứ né trùng! (`5`) | nhích trái rồi phải, Bác Tám vẫn khớp từng nhịp như soi gương | — | — | `0.20s` | `8.3–10.5s` | `2.20s` | `1.47s` | `PASS` |
| `F2B-05` | `6` | Cu Lươn | — | — | không nói lời nào, lặng lẽ nghiêng vai lách gọn qua khe giữa hai người rồi đi thẳng | — | `0.00s` | `10.5–12.3s` | `1.80s` | `0.00s` | `PASS` |
| `F2B-05` | `7` | Bác Tám | Đấy, chú đứng im như cột điện đi để bác qua! (`11`) | nhìn theo Cu Lươn rồi chỉ Bố Lé | — | — | `0.20s` | `12.3–16.1s` | `3.80s` | `3.24s` | `PASS` |
