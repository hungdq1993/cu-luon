# HOOK TIMING AUDIT — ĐỐI CHIẾU 18 HOOK CŨ (P4.2) VÀ 7 HOOK MỚI (P4.2.1)

- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py` (không chấm độ hài).
- **Giả định dự toán:** `speech_rate = 3.4 tiếng/giây`, `pause = 0.20s` cho mỗi lượt có thoại, **chưa phải voice thật**.
- **Quy tắc đếm:** Không đếm tên nhân vật và `acting_direction`; hành động song song với thoại không cộng trùng thời lượng; hành động câm độc lập giữ nguyên quỹ thời gian `silent_action`.

## 1. Tóm tắt đối chiếu tổng thể
- **18 hook cũ (`HK-01`..`HK-18`):** **`12/18`** hook có tổng `speech_duration > declared_end`; **`17/18`** hook bị `TIMING_OVERFLOW` khi tính chi tiết từng lượt.
- **7 hook mới (`H2-01`..`H2-07`):** **`0/7`** `TIMING_OVERFLOW` (`6/7` `PASS`, `1/7` `NEEDS_VOICE_VERIFICATION`), toàn bộ đạt khung `0–5.0s` ở đúng `3.4 tiếng/giây` (không tăng tốc độ đọc).

---

## 2. Bảng tổng hợp 18 Hook cũ (`17-reviews/P4.2/HOOK-BLIND-TEST.md`)

| Mã cũ | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `HK-01` | `3` | `19` | `5.59s` | `1.40s` | `0.40s` | `7.39s` | `4.30s` | `TIMING_OVERFLOW` |
| `HK-02` | `3` | `7` | `2.06s` | `3.00s` | `0.20s` | `5.26s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-03` | `3` | `19` | `5.59s` | `1.60s` | `0.40s` | `7.59s` | `4.40s` | `TIMING_OVERFLOW` |
| `HK-04` | `3` | `24` | `7.06s` | `0.00s` | `0.60s` | `7.66s` | `4.60s` | `TIMING_OVERFLOW` |
| `HK-05` | `3` | `6` | `1.76s` | `3.20s` | `0.20s` | `5.16s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-06` | `3` | `26` | `7.65s` | `0.00s` | `0.60s` | `8.25s` | `4.60s` | `TIMING_OVERFLOW` |
| `HK-07` | `3` | `14` | `4.12s` | `1.30s` | `0.40s` | `5.82s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-08` | `4` | `8` | `2.35s` | `1.40s` | `0.60s` | `4.35s` | `4.80s` | `TIMING_OVERFLOW` |
| `HK-09` | `3` | `3` | `0.88s` | `3.20s` | `0.20s` | `4.28s` | `4.50s` | `PASS` |
| `HK-10` | `3` | `20` | `5.88s` | `1.50s` | `0.40s` | `7.78s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-11` | `3` | `29` | `8.53s` | `0.00s` | `0.60s` | `9.13s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-12` | `3` | `19` | `5.59s` | `0.00s` | `0.60s` | `6.19s` | `4.60s` | `TIMING_OVERFLOW` |
| `HK-13` | `3` | `22` | `6.47s` | `0.00s` | `0.60s` | `7.07s` | `4.20s` | `TIMING_OVERFLOW` |
| `HK-14` | `3` | `30` | `8.82s` | `0.00s` | `0.60s` | `9.42s` | `4.40s` | `TIMING_OVERFLOW` |
| `HK-15` | `3` | `27` | `7.94s` | `0.00s` | `0.60s` | `8.54s` | `4.50s` | `TIMING_OVERFLOW` |
| `HK-16` | `3` | `10` | `2.94s` | `1.50s` | `0.40s` | `4.84s` | `4.30s` | `TIMING_OVERFLOW` |
| `HK-17` | `3` | `27` | `7.94s` | `0.00s` | `0.60s` | `8.54s` | `4.30s` | `TIMING_OVERFLOW` |
| `HK-18` | `3` | `16` | `4.71s` | `1.60s` | `0.40s` | `6.71s` | `4.50s` | `TIMING_OVERFLOW` |

---

## 3. Bảng tổng hợp 7 Hook mới (`17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md`)

| Mã mới | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `H2-01` | `3` | `12` | `3.53s` | `0.00s` | `0.60s` | `4.13s` | `5.00s` | `PASS` |
| `H2-02` | `4` | `7` | `2.06s` | `1.50s` | `0.60s` | `4.16s` | `5.00s` | `PASS` |
| `H2-03` | `3` | `10` | `2.94s` | `1.00s` | `0.40s` | `4.34s` | `5.00s` | `PASS` |
| `H2-04` | `3` | `3` | `0.88s` | `3.20s` | `0.20s` | `4.28s` | `4.50s` | `PASS` |
| `H2-05` | `3` | `9` | `2.65s` | `1.00s` | `0.40s` | `4.05s` | `5.00s` | `PASS` |
| `H2-06` | `3` | `10` | `2.94s` | `1.20s` | `0.40s` | `4.54s` | `5.00s` | `NEEDS_VOICE_VERIFICATION` |
| `H2-07` | `3` | `8` | `2.35s` | `1.80s` | `0.40s` | `4.55s` | `5.00s` | `PASS` |

---

## 4. Chi tiết từng lượt — 7 Hook mới (`H2-01`..`H2-07`)

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `H2-01` | `1` | Bác Tám | Vòi nay yếu thế chú? (`5`) | gọi qua tường lúc Bố Lé đang tưới lan | — | `0.20s` | `0.0–2.0s` | `2.00s` | `1.47s` | `PASS` |
| `H2-01` | `2` | Bố Lé | Hỏi làm gì? (`3`) | khựng tay, ngó sang | — | `0.20s` | `2.0–3.3s` | `1.30s` | `0.88s` | `PASS` |
| `H2-01` | `3` | Bác Tám | Mới ướt nửa chậu. (`4`) | chỉ chậu quất kê sát mép tường | — | `0.20s` | `3.3–5.0s` | `1.70s` | `1.18s` | `PASS` |
| `H2-02` | `1` | Bố Lé | — | — | vừa thả phong bì trắng trơn lọt khe hòm cưới, bàn tay chợt đông cứng | `0.00s` | `0.0–1.5s` | `1.50s` | `0.00s` | `PASS` |
| `H2-02` | `2` | Bố Lé | Thôi xong. (`2`) | nói khẽ với Mẹ Lé | — | `0.20s` | `1.5–2.6s` | `1.10s` | `0.59s` | `PASS` |
| `H2-02` | `3` | Mẹ Lé | Gì? (`1`) | — | — | `0.20s` | `2.6–3.4s` | `0.80s` | `0.29s` | `PASS` |
| `H2-02` | `4` | Bố Lé | Quên ghi tên rồi! (`4`) | ghé sát mắt nhìn khe hòm | — | `0.20s` | `3.4–5.0s` | `1.60s` | `1.18s` | `PASS` |
| `H2-03` | `1` | Nhân Viên | Hai cân tròn chị ơi! (`5`) | đặt túi cam lên cân đồng hồ, ngón tay tì nhẹ mép đĩa | — | `0.20s` | `0.0–2.0s` | `2.00s` | `1.47s` | `PASS` |
| `H2-03` | `2` | Mẹ Lé | — | — | đứng im, không chạm túi cam, nhìn thẳng ngón tay trên mép đĩa | `0.00s` | `2.0–3.0s` | `1.00s` | `0.00s` | `PASS` |
| `H2-03` | `3` | Mẹ Lé | Bỏ tay ra xem nào. (`5`) | — | — | `0.20s` | `3.0–5.0s` | `2.00s` | `1.47s` | `PASS` |
| `H2-04` | `1` | Bác Tám | — | — | nước tưới lan rỏ qua tường; Bác Tám lặng lẽ kê chậu quất hứng đúng dòng nước | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `H2-04` | `2` | Bố Lé | — | — | lia vòi sang trái — Bác Tám lập tức nhích chậu quất theo đúng dòng rơi | `0.00s` | `1.8–3.2s` | `1.40s` | `0.00s` | `PASS` |
| `H2-04` | `3` | Bố Lé | Ơ bác Tám? (`3`) | ngó qua tường | — | `0.20s` | `3.2–4.5s` | `1.30s` | `0.88s` | `PASS` |
| `H2-05` | `1` | Cu Lươn | Miếng này của con! (`4`) | giữ đũa chặn ngay trên miếng ba chỉ cuối | — | `0.20s` | `0.0–1.9s` | `1.90s` | `1.18s` | `PASS` |
| `H2-05` | `2` | Bố Lé | Ăn nạc cho chắc người. (`5`) | gạt nhẹ đũa con, gắp miếng nạc khô sang bát con | — | `0.20s` | `1.9–4.0s` | `2.10s` | `1.47s` | `PASS` |
| `H2-05` | `3` | Cu Lươn | — | — | nhìn miếng thịt khô rồi liếc sang Mẹ Lé đang ngừng nhai | `0.00s` | `4.0–5.0s` | `1.00s` | `0.00s` | `PASS` |
| `H2-06` | `1` | Bố Lé | — | — | ghé sát mắt soi vào khe hòm tiền mừng cưới, tay thò nhẹ gần khe | `0.00s` | `0.0–1.2s` | `1.20s` | `0.00s` | `PASS` |
| `H2-06` | `2` | Bác Tám | Định rút lại à? (`4`) | đứng sau lưng, vỗ vai | — | `0.20s` | `1.2–2.9s` | `1.70s` | `1.18s` | `PASS` |
| `H2-06` | `3` | Bố Lé | Đâu, em xem nó rơi chưa! (`6`) | giật mình, rụt tay | — | `0.20s` | `2.9–5.0s` | `2.10s` | `1.76s` | `NEEDS_VOICE_VERIFICATION` |
| `H2-07` | `1` | Bác Tám | — | — | nước lan nhà Bố Lé rỏ qua tường; Bác Tám lẳng lặng nhích chậu quất theo đúng nhịp vòi | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `H2-07` | `2` | Bác Tám | Chú vặn mạnh tí! (`4`) | gọi vọng sang | — | `0.20s` | `1.8–3.4s` | `1.60s` | `1.18s` | `PASS` |
| `H2-07` | `3` | Bố Lé | Cây nhà bác mà? (`4`) | ngó qua tường, khựng tay | — | `0.20s` | `3.4–5.0s` | `1.60s` | `1.18s` | `PASS` |

---

## 5. Chi tiết từng lượt — 18 Hook cũ (`HK-01`..`HK-18`)

| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |
| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `HK-01` | `1` | Nhân Viên | Cam này ngọt lắm chị ơi, đúng hai cân tròn! (`10`) | đặt nhanh túi cam lên cân đồng hồ, tay đặt nhẹ lên mép đĩa cân | — | `0.20s` | `0.0–1.6s` | `1.60s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-01` | `2` | Mẹ Lé | — | — | đứng im, không chạm vào túi cam, chỉ nhìn thẳng ngón tay Nhân Viên trên mép đĩa | `0.00s` | `1.6–3.0s` | `1.40s` | `0.00s` | `PASS` |
| `HK-01` | `3` | Mẹ Lé | Em bỏ tay ra xem nó còn tròn không. (`9`) | — | — | `0.20s` | `3.0–4.3s` | `1.30s` | `2.65s` | `TIMING_OVERFLOW` |
| `HK-02` | `1` | Bố Lé | — | — | dùng đũa lật qua lật lại ba miếng thịt rang trên đĩa, chọn đúng miếng nhỏ khô nhất thả vào bát Cu Lươn | `0.00s` | `0.0–1.5s` | `1.50s` | `0.00s` | `PASS` |
| `HK-02` | `2` | Bố Lé | Ăn miếng nạc đi, cho chắc người. (`7`) | — | — | `0.20s` | `1.5–3.0s` | `1.50s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-02` | `3` | Cu Lươn | — | — | nhìn miếng thịt khô, rồi liếc sang miếng ba chỉ to nhất trước mặt bố | `0.00s` | `3.0–4.5s` | `1.50s` | `0.00s` | `PASS` |
| `HK-03` | `1` | Bố Lé | — | — | ghé sát mắt soi vào khe hòm tiền mừng cưới, hai ngón tay thò nhẹ gần khe | `0.00s` | `0.0–1.6s` | `1.60s` | `0.00s` | `PASS` |
| `HK-03` | `2` | Bác Tám | Này, chú định rút lại hay bỏ thêm đấy? (`9`) | đứng ngay sau lưng, vỗ vai | — | `0.20s` | `1.6–3.0s` | `1.40s` | `2.65s` | `TIMING_OVERFLOW` |
| `HK-03` | `3` | Bố Lé | Đâu! Em kiểm tra xem nó rơi xuống đáy chưa! (`10`) | giật nảy người, rụt tay | — | `0.20s` | `3.0–4.4s` | `1.40s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-04` | `1` | Bác Tám | Này, vòi nước nhà chú nay yếu hơn hôm qua đấy! (`11`) | gọi vọng qua tường rào lúc Bố Lé đang cầm vòi tưới lan | — | `0.20s` | `0.0–1.8s` | `1.80s` | `3.24s` | `TIMING_OVERFLOW` |
| `HK-04` | `2` | Bố Lé | Liên quan gì đến bác? (`5`) | khựng tay, ngó sang | — | `0.20s` | `1.8–3.3s` | `1.50s` | `1.47s` | `TIMING_OVERFLOW` |
| `HK-04` | `3` | Bác Tám | Tưới từ nãy mới ướt được nửa chậu. (`8`) | chỉ chậu quất kê dưới mép tường | — | `0.20s` | `3.3–4.6s` | `1.30s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-05` | `1` | Cu Lươn | — | — | nghe tiếng xe ngoài cổng, phóng vội từ ghế sofa sang bàn học, mở toang quyển sách đọc rõ to — quyển sách đang úp ngược | `0.00s` | `0.0–1.6s` | `1.60s` | `0.00s` | `PASS` |
| `HK-05` | `2` | Bố Lé | — | — | bước vào cửa, đứng ngay sau lưng con, nhìn chằm chằm quyển sách | `0.00s` | `1.6–3.2s` | `1.60s` | `0.00s` | `PASS` |
| `HK-05` | `3` | Bố Lé | Đang học bài gì chăm thế? (`6`) | giọng bình thản | — | `0.20s` | `3.2–4.5s` | `1.30s` | `1.76s` | `TIMING_OVERFLOW` |
| `HK-06` | `1` | Bố Lé | Áo này chất được đấy, đúng gu anh! (`8`) | liếc thẻ giá áo khoác ghi 2.500.000đ, đặt áo xuống móc cực nhẹ | — | `0.20s` | `0.0–1.5s` | `1.50s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-06` | `2` | Nhân Viên | Dạ em lấy cỡ vừa cho anh nhé? (`8`) | mừng rỡ | — | `0.20s` | `1.5–3.2s` | `1.70s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-06` | `3` | Bố Lé | Để anh đi xem thêm một vòng rồi quay lại! (`10`) | lùi một bước | — | `0.20s` | `3.2–4.6s` | `1.40s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-07` | `1` | Cu Lươn | Miếng này con nhìn trước rồi mà! (`7`) | giữ đũa chặn ngay trên miếng ba chỉ cuối cùng | — | `0.20s` | `0.0–1.5s` | `1.50s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-07` | `2` | Bố Lé | Trẻ con ăn mỡ nặng bụng lắm. (`7`) | gạt nhẹ đũa con, kẹp miếng nạc khô sang bát con | — | `0.20s` | `1.5–3.2s` | `1.70s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-07` | `3` | Mẹ Lé | — | — | ngừng nhai, nhìn hai bố con | `0.00s` | `3.2–4.5s` | `1.30s` | `0.00s` | `PASS` |
| `HK-08` | `1` | Bố Lé | — | — | vừa nhét phong bì trắng vào khe hòm tiền mừng cưới, tay đột nhiên đông cứng | `0.00s` | `0.0–1.4s` | `1.40s` | `0.00s` | `PASS` |
| `HK-08` | `2` | Bố Lé | Thôi xong. (`2`) | nói khẽ với Mẹ Lé | — | `0.20s` | `1.4–2.6s` | `1.20s` | `0.59s` | `PASS` |
| `HK-08` | `3` | Mẹ Lé | Gì đấy? (`2`) | — | — | `0.20s` | `2.6–3.6s` | `1.00s` | `0.59s` | `PASS` |
| `HK-08` | `4` | Bố Lé | Quên ghi tên rồi! (`4`) | ghé sát mắt nhìn vào khe hòm | — | `0.20s` | `3.6–4.8s` | `1.20s` | `1.18s` | `TIMING_OVERFLOW` |
| `HK-09` | `1` | Bố Lé | — | — | tưới lan làm nước chảy tong tỏng qua tường rào; bên kia, Bác Tám lặng lẽ bê chậu quất kê đúng chỗ nước rơi | `0.00s` | `0.0–1.8s` | `1.80s` | `0.00s` | `PASS` |
| `HK-09` | `2` | Bố Lé | — | — | dịch vòi sang trái — Bác Tám lập tức nhích chậu quất theo đúng dòng nước | `0.00s` | `1.8–3.2s` | `1.40s` | `0.00s` | `PASS` |
| `HK-09` | `3` | Bố Lé | Ơ bác Tám? (`3`) | ngó đầu qua tường | — | `0.20s` | `3.2–4.5s` | `1.30s` | `0.88s` | `PASS` |
| `HK-10` | `1` | Bố Lé | — | — | nhìn thẻ giá áo khoác 2,5 triệu rồi rón rén kéo tay Cu Lươn đi nhanh ra cửa shop | `0.00s` | `0.0–1.5s` | `1.50s` | `0.00s` | `PASS` |
| `HK-10` | `2` | Nhân Viên | Anh ơi, áo đấy bên em còn đúng một chiếc thôi ạ! (`12`) | chạy theo tươi cười | — | `0.20s` | `1.5–2.9s` | `1.40s` | `3.53s` | `TIMING_OVERFLOW` |
| `HK-10` | `3` | Bố Lé | Ờ... anh ra xe lấy thêm tiền mặt! (`8`) | đứng khựng | — | `0.20s` | `2.9–4.5s` | `1.60s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-11` | `1` | Bố Lé | Con đọc lại câu vừa nãy bố nghe xem nào. (`10`) | đứng sau lưng Cu Lươn đang chăm chú cầm bút đọc trên trang sách mở ngược | — | `0.20s` | `0.0–1.6s` | `1.60s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-11` | `2` | Cu Lươn | "Quê hương là chùm khế ngọt, cho con trèo hái mỗi ngày..." (`12`) | không ngoái lại, bịa trôi chảy | — | `0.20s` | `1.6–3.2s` | `1.60s` | `3.53s` | `TIMING_OVERFLOW` |
| `HK-11` | `3` | Bố Lé | Sách Toán giờ có cả thơ à? (`7`) | nhìn bìa sách Toán | — | `0.20s` | `3.2–4.5s` | `1.30s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-12` | `1` | Nhân Viên | Cháu nhà chị năm nay lên lớp mấy rồi ạ? (`10`) | đặt túi cam lên cân đồng hồ, tay khẽ chạm mép đĩa cân | — | `0.20s` | `0.0–1.5s` | `1.50s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-12` | `2` | Mẹ Lé | Lớp năm rồi em. (`4`) | miệng cười tươi nhưng nghiêng hẳn cổ xuống sát mặt cân | — | `0.20s` | `1.5–3.2s` | `1.70s` | `1.18s` | `PASS` |
| `HK-12` | `3` | Nhân Viên | Chị... tìm gì thế ạ? (`5`) | hơi khựng, nhìn tư thế nghiêng đầu của Mẹ Lé | — | `0.20s` | `3.2–4.6s` | `1.40s` | `1.47s` | `TIMING_OVERFLOW` |
| `HK-13` | `1` | Bố Lé | Bác Tám, bác kê chậu cây sát tường nhà em làm gì đấy? (`13`) | thò đầu qua tường rào | — | `0.20s` | `0.0–1.5s` | `1.50s` | `3.82s` | `TIMING_OVERFLOW` |
| `HK-13` | `2` | Bác Tám | Tưới cây. (`2`) | xoa lá quất, mặt lạnh | — | `0.20s` | `1.5–2.8s` | `1.30s` | `0.59s` | `PASS` |
| `HK-13` | `3` | Bố Lé | Cây nhà bác, nước nhà em mà! (`7`) | — | — | `0.20s` | `2.8–4.2s` | `1.40s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-14` | `1` | Bố Lé | Đưa anh tờ giấy để anh chú thích vào thùng! (`10`) | rút bút định viết tên lên tờ giấy ăn nhét vào hòm tiền mừng cưới | — | `0.20s` | `0.0–1.5s` | `1.50s` | `2.94s` | `TIMING_OVERFLOW` |
| `HK-14` | `2` | Mẹ Lé | Anh điên à, người ta tưởng anh nhét rác vào hòm cưới! (`12`) | giữ chặt tay chồng | — | `0.20s` | `1.5–3.0s` | `1.50s` | `3.53s` | `TIMING_OVERFLOW` |
| `HK-14` | `3` | Bố Lé | Không ghi thì ai biết tiền nhà mình! (`8`) | — | — | `0.20s` | `3.0–4.4s` | `1.40s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-15` | `1` | Bố Lé | Để anh xem thêm mấy hàng nữa rồi quay lại lấy nhé. (`12`) | vuốt cổ áo khoác trên giá có thẻ 2,5 triệu, gật gù | — | `0.20s` | `0.0–1.6s` | `1.60s` | `3.53s` | `TIMING_OVERFLOW` |
| `HK-15` | `2` | Cu Lươn | Bố ơi, cái này gọi là đi một vòng đúng không bố? (`12`) | kéo áo bố, hỏi to giữa cửa hàng | — | `0.20s` | `1.6–3.1s` | `1.50s` | `3.53s` | `TIMING_OVERFLOW` |
| `HK-15` | `3` | Bố Lé | Suỵt, đi nhanh! (`3`) | tái mặt, kéo vội tay con | — | `0.20s` | `3.1–4.5s` | `1.40s` | `0.88s` | `PASS` |
| `HK-16` | `1` | Bố Lé | — | — | gắp luôn miếng thịt ngon nhất đưa sát miệng, chợt thấy ánh mắt Cu Lươn | `0.00s` | `0.0–1.5s` | `1.50s` | `0.00s` | `PASS` |
| `HK-16` | `2` | Bố Lé | Bố nhường con phần bổ nhất đấy! (`7`) | đặt vội miếng ngon sang góc đĩa mình, gắp miếng nạc khô đưa con | — | `0.20s` | `1.5–3.0s` | `1.50s` | `2.06s` | `TIMING_OVERFLOW` |
| `HK-16` | `3` | Cu Lươn | Thật không bố? (`3`) | đặt bát xuống bàn | — | `0.20s` | `3.0–4.3s` | `1.30s` | `0.88s` | `PASS` |
| `HK-17` | `1` | Bố Lé | Nãy giờ con học được mấy trang rồi? (`8`) | đứng trước bàn học, đặt tay lên quyển sách đang mở ngược của Cu Lươn | — | `0.20s` | `0.0–1.6s` | `1.60s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-17` | `2` | Cu Lươn | Ba trang rồi ạ, con đọc kỹ lắm! (`8`) | ngẩng lên lễ phép | — | `0.20s` | `1.6–3.0s` | `1.40s` | `2.35s` | `TIMING_OVERFLOW` |
| `HK-17` | `3` | Bố Lé | Kỹ thế sao chữ nó đang đứng ngược đầu thế này? (`11`) | nhíu mày | — | `0.20s` | `3.0–4.3s` | `1.30s` | `3.24s` | `TIMING_OVERFLOW` |
| `HK-18` | `1` | Mẹ Lé | — | — | nhìn kim cân đồng hồ rung bần bật chưa kịp đứng yên thì Nhân Viên đã nhấc túi cam lên | `0.00s` | `0.0–1.6s` | `1.60s` | `0.00s` | `PASS` |
| `HK-18` | `2` | Mẹ Lé | Khoan đã em. (`3`) | — | — | `0.20s` | `1.6–2.8s` | `1.20s` | `0.88s` | `NEEDS_VOICE_VERIFICATION` |
| `HK-18` | `3` | Nhân Viên | Dạ, hai cân rưỡi em tính tròn trăm nghìn cho chị đấy ạ! (`13`) | cầm túi cam trên tay | — | `0.20s` | `2.8–4.5s` | `1.70s` | `3.82s` | `TIMING_OVERFLOW` |
