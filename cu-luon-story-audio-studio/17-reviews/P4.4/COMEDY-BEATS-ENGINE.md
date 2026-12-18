# COMEDY BEATS & COMIC TIMING ENGINE (P4.4)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`) | **Series:** *Xóm Ai Cũng Khôn*
- **Phạm vi:** Kỹ thuật xử lý miếng hài, tiết chế lời thoại, điểm cắt kết cảnh và nhịp nghỉ dự toán (`ESTIMATED`) ở cấp độ kịch bản. Chưa triển khai P4.5, voice, audio hay animation.
- **Tài liệu đối chiếu:** [Character Overview](../../02-universe/characters/CHARACTER_OVERVIEW.md) *(giữ nguyên đã duyệt)*, [Dialogue Engine P4.3](../P4.3/DIALOGUE-ENGINE.md), [Ping Pong Blind Test P4.3](../P4.3/PING-PONG-BLIND-TEST.md) *(giữ nguyên bản gốc)*, [Dialogue Internal Evaluation P4.3](../P4.3/DIALOGUE-INTERNAL-EVALUATION.md).

---

## 1. Creative Calibration từ P4.3 & Character Voice Patch

### 1.1. Kết quả chấm độc lập P4.3 (Giữ nguyên toàn bộ bản gốc)
- **Điểm số Reviewer:** `PPB-09 (9.4)` | `PPB-07 (9.1)` | `PPB-06 (8.8)` | `PPB-01 (8.6)` | `PPB-08 (8.4)` | `PPB-02 (7.7)` | `PPB-05 (7.6)` | `PPB-03 (7.0)` | `PPB-04 (6.0)` | `PPB-10 (5.4)`.
- **4 mẫu tham chiếu ưu tiên:**
  1. `PPB-09` — Hành động chuyền miếng thịt im lặng qua ba bát.
  2. `PPB-07` — Phương án dự phòng ống nước điều hòa của Bác Tám.
  3. `PPB-06` — Mặc cả quỹ lớp bằng ngón tay lơ lửng trên nút gọi.
  4. `PPB-08` — Ông Nội bóc mẽ câu chống chế *"gọng phối màu"* của con trai.
- **Bài học tiêu cực bắt buộc từ `PPB-10` (`5.4/10`):** Hành vi Mẹ Lé chuẩn bị sẵn phong bì rỗng ruột giấy ghi tên Bố Lé **thiếu logic đời thường** (đi ăn cưới không ai mang sẵn phong bì rỗng) và **lệch cá tính Mẹ Lé** (thực tế, sòng phẳng). `PPB-10` bị loại khỏi nhóm mẫu tích cực; nhận xét đánh giá nội bộ P4.3 đã được sửa tương ứng.

### 1.2. Character Voice Patch (Khắc phục nhầm lẫn 6/8 ở P4.3)
Reviewer nhận đúng `6/8` giọng nhân vật ở P4.3; hai điểm nhầm là `CVB-02` (Ông Nội bị nhận thành Bố Lé) và `CVB-06` (Bố Lé bị nhận thành Cu Lươn). Quy tắc tách biệt giọng nói ở cấp độ thoại *(không sửa Character Bible đã duyệt)*:

| Nhân vật | Trọng tâm giọng văn cần nhấn | Dấu hiệu phân biệt khi bỏ tên | Ranh giới tránh nhầm |
| :--- | :--- | :--- | :--- |
| **Cu Lươn** | Lễ phép quá mức, giả ngoan, lách lời người lớn | Kính ngữ ngọt (*"Dạ vâng... ạ"*), bám sát đúng chữ người khác vừa đặt luật để lật ngược | Không để Bố Lé nói kiểu quá ngoan ngoãn mất nét sĩ diện như ở `CVB-06`. |
| **Bố Lé** | Sĩ diện, chữa cháy, sợ mất mặt | Phản ứng phòng thủ nhanh, hay viện lý do lớn lao (*"tính cả rồi"*, *"chuyện vặt"*), hay lo hàng xóm nhìn thấy | Không để Ông Nội nói vội vàng, phản biện dồn dập kiểu chữa cháy như Bố Lé. |
| **Ông Nội** | Từng trải, thực dụng, tỉnh bơ, biết thừa nhưng đôi khi giả vờ không biết | Nhịp chậm, câu buông nhẹ, hay giả vờ nghe không rõ khi có lợi, chốt bằng kinh nghiệm thực dụng không thanh minh | Không để Ông Nội lên giọng tranh cãi tay đôi; luôn giữ độ bình thản của người đi trước. |

---

## 2. 10 Kỹ thuật Comedy Beats (`CB01`–`CB10`) & Đối chiếu `CM` / `PP`

`CB01`–`CB10` mô tả **cấu trúc nhịp rơi miếng hài và điểm cắt cảnh** — tái sử dụng định nghĩa khi trùng với `CM-01`–`CM-15` (cấp độ ý tưởng) và `PP01`–`PP08` (cấp độ đối đáp), không tạo hệ thống phân loại dư thừa.

| Mã `CB` | Tên kỹ thuật | Tái sử dụng / Liên hệ `CM` & `PP` | Vai trò riêng ở cấp độ Comedy Beat |
| :-: | :--- | :--- | :--- |
| `CB01` | Setup and payoff | Nền chung của mọi `CM` | Cân tỷ lệ giữa phần đặt tiền đề (gọn) và cú trả miếng (đúng chỗ). |
| `CB02` | Misdirection | Liên hệ `CM-03` (Hiểu nhầm) | Dẫn khán giả tin một hướng hợp lý rồi bẻ ngoặt sang thực tế bất ngờ. |
| `CB03` | Escalation | Tái sử dụng `CM-10`, `CM-14`, `PP05` | Đẩy mức độ căng hoặc mức đòi hỏi tăng thêm từng nấc rõ rệt. |
| `CB04` | Rule of three | Nhịp cấu trúc riêng *(chưa có mã `CM`/`PP`)* | Hai nhịp đầu lập quy luật quen thuộc, nhịp thứ ba phá quy luật. |
| `CB05` | Deadpan delivery | Tái sử dụng `CM-09`, `PP01` | Diễn điều vô lý bằng giọng phẳng, mặt lạnh, không tự cười hay nhấn lố. |
| `CB06` | Silent reaction | Mở rộng nhịp câm của `PP` | Dùng khoảng lặng và phản ứng mặt/tay thay thế toàn bộ câu thoại. |
| `CB07` | Callback | Tái sử dụng `PP08` | Gọi lại đúng từ/đạo cụ đầu cảnh để khóa vòng hài trước khi cắt. |
| `CB08` | Status reversal | Tái sử dụng `CM-07`, `PP07` | Điểm gãy khiến người cầm trịch tụt xuống thế bị động chỉ trong 1 nhịp. |
| `CB09` | Visual punchline | Nhịp hình ảnh riêng *(không trùng `CM`/`PP`)* | Hình ảnh/đạo cụ tự hoàn thành cú chốt mà không cần thoại giải thích. |
| `CB10` | Tag joke | Nhịp hậu kết riêng *(không trùng `CM`/`PP`)* | Một cú bồi cực ngắn ngay sau miếng hài chính (chỉ giữ nếu thực sự mạnh hơn). |

### Chi tiết từng kỹ thuật `CB01`–`CB10`

- **`CB01` — Setup and payoff:**
  - *Mục đích:* Gieo thông tin vừa đủ để cú trả miếng rơi trúng và ai cũng hiểu ngay.
  - *Nên dùng / Tránh:* Dùng ở mọi kịch bản; tránh setup dài quá nửa video hoặc gieo chi tiết thừa không dùng tới.
  - *Ví dụ đời thường VN:* Đặt luật để dép thẳng hàng ai lệch phải quét sân -> chính người đặt luật đá văng dép khi chạy nghe điện thoại.
  - *Tốt:* Bố Lé đặt luật dép thẳng -> chạy ra cổng đá văng dép -> Cu Lươn dâng sẵn cây chổi. | *Gượng ép:* Bố Lé kể 10 giây về kỷ luật quân đội rồi mới nhắc chuyện đôi dép.
- **`CB02` — Misdirection:**
  - *Mục đích:* Tạo cú lật bất ngờ bằng cách đánh lạc hướng phán đoán ban đầu của khán giả.
  - *Nên dùng / Tránh:* Dùng khi nhân vật đang giấu giá thật hoặc giả vờ nhượng bộ; tránh đánh lạc hướng bằng thông tin vô lý.
  - *Ví dụ đời thường VN:* Nói dối vợ cần câu 1 triệu là hàng thanh lý 100 nghìn -> hàng xóm trả 150 nghìn mua lại ngay lập tức.
  - *Tốt:* Bác Tám đặt 150 nghìn lên bàn hỏi mua lại, Mẹ Lé mừng rỡ bán ngay. | *Gượng ép:* Bác Tám tự nhiên nói *"Tôi biết chú nói dối giá 1 triệu nên tôi trêu đấy!"*.
- **`CB03` — Escalation:**
  - *Mục đích:* Tăng áp lực qua từng nấc nhỏ để đẩy nhân vật vào thế bí.
  - *Nên dùng / Tránh:* Dùng trong mặc cả, chống chế, trả giá; tránh leo thang quá 3 nấc trong Shorts làm loãng điểm kết.
  - *Ví dụ đời thường VN:* Trả giá mua lại cần câu: 100k khai gian -> 150k hỏi mua -> 170k chốt nóng.
  - *Tốt:* Bác Tám đặt thêm hai chục lên bàn: *"Thôi trăm bảy cho tròn."* | *Gượng ép:* Bác Tám nhảy vọt lên trả 5 triệu không có lý do.
- **`CB04` — Rule of three:**
  - *Mục đích:* Dùng hai nhịp đầu tạo kỳ vọng, nhịp ba bẻ gãy để bật cười.
  - *Nên dùng / Tránh:* Dùng với chuỗi hành động lặp (chuyền đồ, hạ giá, thử dép); tránh kéo thành 4–5 nhịp gây mệt.
  - *Ví dụ đời thường VN:* Miếng nạc đi từ bát bố -> bát con -> bát mẹ -> quay thẳng về bát bố.
  - *Tốt:* Chuyền đúng 1 vòng kín rồi dừng ngay ở câu hỏi ngơ ngác của Bố Lé. | *Gượng ép:* Chuyền qua chuyền lại 5 vòng tới khi hết giờ.
- **`CB05` — Deadpan delivery:**
  - *Mục đích:* Làm tăng độ tương phản giữa tình huống tréo ngoe và thái độ bình thản.
  - *Nên dùng / Tránh:* Hợp Bác Tám, Mẹ Lé, Ông Nội; tránh gán cho nhân vật đang cuống như Bố Lé lúc bị bắt quả tang.
  - *Ví dụ đời thường VN:* Hàng xóm bị khóa vòi nước liền bê chậu sang hứng nước thải điều hòa như chuyện hiển nhiên.
  - *Tốt:* Bác Tám: *"Không sao, bên này vẫn nhỏ đều."* | *Gượng ép:* Bác Tám cười ha hả chỉ tay trêu: *"Haha tôi cao tay hơn chú chưa!"*.
- **`CB06` — Silent reaction:**
  - *Mục đích:* Để ánh mắt, nhịp khựng hoặc thao tác tay kể cảm xúc mạnh hơn lời thoại.
  - *Nên dùng / Tránh:* Dùng ngay sau cú bóc mẽ hoặc khi nhân vật cạn lý lẽ; tránh để câm quá lâu không có hành động rõ.
  - *Ví dụ đời thường VN:* Mẹ Lé không cãi, chỉ giơ màn hình danh bạ "Cô chủ nhiệm" với ngón tay lơ lửng trên nút gọi.
  - *Tốt:* Mẹ Lé giữ ngón tay trên nút gọi, nhướn mày một cái. | *Gượng ép:* Hai nhân vật đứng nhìn nhau 3 giây không làm gì thêm.
- **`CB07` — Callback:**
  - *Mục đích:* Gọi lại chi tiết mở đầu ở cuối cảnh để tạo cảm giác khép gọn.
  - *Nên dùng / Tránh:* Dùng khi đầu cảnh có câu tuyên ngôn rõ (*"miếng ngon nhất"*, *"gọng phối màu"*); tránh ép chơi chữ gượng.
  - *Ví dụ đời thường VN:* Đầu bữa bảo *"gắp cho con miếng ngon nhất"* -> cuối bữa con nhường lại: *"Của bố ạ. Miếng ngon nhất mà."*
  - *Tốt:* Ông Nội giơ cuộn băng dính: *"Còn nửa cuộn, chú gãy sang tôi phối cho."* | *Gượng ép:* Ông Nội tổng kết: *"Thế mới gọi là phối màu tình cảm!"*.
- **`CB08` — Status reversal:**
  - *Mục đích:* Đảo ngược kẻ thắng – người thua trong một khoảnh khắc gọn.
  - *Nên dùng / Tránh:* Hợp các cặp đối đầu quyền lực (bố – con, vợ – chồng, hàng xóm); tránh đảo quá 2 lần trong 15 giây.
  - *Ví dụ đời thường VN:* Vừa vỗ ngực đặt luật quét sân -> 5 giây sau đứng đơ nhận cây chổi từ tay con.
  - *Tốt:* Cu Lươn hai tay dâng chổi: *"Con lấy sẵn cho bố rồi ạ."* | *Gượng ép:* Cu Lươn giảng giải: *"Bố thấy chưa, đặt luật xong tự vi phạm là phải chịu phạt!"*.
- **`CB09` — Visual punchline:**
  - *Mục đích:* Dùng hình ảnh chốt hạ miếng hài, giảm tải lời nói.
  - *Nên dùng / Tránh:* Dùng khi đạo cụ nói lên tất cả (cây chổi, ống điều hòa, chiếc kính băng dính); tránh khung hình quá nhỏ khó thấy chi tiết.
  - *Ví dụ đời thường VN:* Bố Lé lén tháo kính giấu sau lưng trong khi Ông Nội thản nhiên cất cuộn băng dính vào túi áo.
  - *Tốt:* Mẹ Lé dừng tay, từ từ quay sang nhìn Bố Lé chằm chằm ngay sau câu *"trả triệu cũng không bán"*. | *Gượng ép:* Mẹ Lé nói toẹt: *"À hóa ra anh mua một triệu chứ không phải một trăm nghìn!"*.
- **`CB10` — Tag joke:**
  - *Mục đích:* Bồi thêm một cú cười phụ ngay sau miếng hài chính nếu còn dư địa bất ngờ.
  - *Nên dùng / Tránh:* Chỉ dùng khi cú bồi nâng mức hài hoặc mở rộng tính cách nhân vật; **cắt bỏ ngay** nếu nó chỉ lặp lại hoặc giải thích miếng hài chính.
  - *Ví dụ đời thường VN:* Sau câu *"Bác tính cả giờ bật điều hòa nhà em à?!"*, Bác Tám nhìn đồng hồ: *"Tám giờ tối bật, nhỏ đều đến sáng."*
  - *Tốt:* Cú bồi ngắn, lạnh, đẩy độ lọc lõi lên thêm một nấc. | *Gượng ép:* Thêm câu *"Đúng là hàng xóm có tâm quá đi!"* làm tụt nhịp.

---

## 3. Humor Economy — 8 Nguyên tắc tiết chế hài

1. Không phải câu nào cũng cần gây cười; các câu dựng tình huống được phép rất bình thường.
2. Không giải thích sau khi miếng hài đã rơi.
3. Không bắt nhân vật tự nói ra điều khán giả đã nhìn thấy trên khung hình.
4. Cho phép hành động hoặc phản ứng im lặng hoàn thành câu chuyện.
5. Câu cuối chỉ được giữ nếu thực sự làm tăng tiếng cười, tăng bất ngờ hoặc tăng giá trị cảm xúc.
6. Không suy giảm trí thông minh của nhân vật chỉ để phục vụ cú lật.
7. Mọi hành động đều phải có động cơ đời thường hợp lý (bài học từ `PPB-10`).
8. Bảo toàn chi tiết đắt khi rút gọn thoại (ví dụ cụm *"hơn hôm qua"* trong `PPB-07`).

---

## 4. Comedic Timing — Bảng nhịp nghỉ dự toán (`ESTIMATED`)

*(Toàn bộ mốc thời gian dưới đây là **`ESTIMATED`** theo tốc độ đọc dự toán `3.4 tiếng/giây`, **không phải công thức cứng**, chưa có voice/audio và bắt buộc **`NEEDS_VOICE_VERIFICATION`** tại P6).*

| Nhịp nghỉ | Quỹ thời gian dự toán (`ESTIMATED`) | Chức năng kịch bản | Trạng thái xác minh |
| :--- | :-: | :--- | :-: |
| `Micro pause` | `0.2 – 0.4s` | Ngắt nhẹ trước từ chốt hoặc chữ *"ạ"* giả ngoan | `NEEDS_VOICE_VERIFICATION` |
| `Hesitation` | `0.4 – 0.8s` | Khoảng khựng khi nhân vật bị bắt thóp, đang nghĩ cớ chống chế | `NEEDS_VOICE_VERIFICATION` |
| `Reaction beat` | `0.6 – 1.2s` | Nhịp đơ mặt, liếc mắt, khựng đũa ngay sau cú phản đòn | `NEEDS_VOICE_VERIFICATION` |
| `Reveal beat` | `0.8 – 1.5s` | Thời gian để mắt khán giả bắt kịp đạo cụ/hành động vừa lộ | `NEEDS_VOICE_VERIFICATION` |
| `Silent beat` | `1.0 – 2.2s` | Hành động câm hoàn chỉnh thay thế lời thoại | `NEEDS_VOICE_VERIFICATION` |
| `Hard cut` | `0.2 – 0.5s` sau cú rơi | Cắt dứt khoát ngay đỉnh cười, không để đuôi loãng | `NEEDS_VOICE_VERIFICATION` |
