# SHORTS HOOK ENGINE — HỆ THỐNG MỞ ĐẦU 0–3 GIÂY (P4.2)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`) | **Series:** *Xóm Ai Cũng Khôn*
- **Phạm vi:** Chỉ tập trung phần kịch bản mở đầu `0–3s` (tối đa nhịp nối `3–5s`) cho YouTube Shorts; không triển khai animation, voice, music, SFX hay render.
- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(chưa duyệt P4.2, chưa chuyển P4.3)*.

---

## 1. Calibration từ 6 mẫu tham chiếu P4.1/P4.1.1 & Kiểm trùng Comedy Mechanism

### 1.1. 6 mẫu tham chiếu văn phong (giữ nguyên bản gốc P4.1 và P4.1.1)
- `DBT-12` (`9.2`), `DBT-11` (`9.0`), `DBT-02` (`8.7`), `DB2-01` (`8.7`), `DBT-07` (`8.6`), `DB2-05` (`8.1`).
- **Điểm chung dùng làm tham chiếu (không sao chép máy móc câu thoại/tình huống):** vào thẳng giữa hành động; thái độ tỉnh bơ pha nhịp gắt gọn; hành động kể thay cho thuyết minh; cắt dứt khoát ngay khi miếng hài rơi; không chơi chữ gượng.

### 1.2. Kiểm trùng & Ánh xạ 5 cơ chế vào hệ thống `CM-01`–`CM-12` (`01-creative-dna/COMEDY_DNA.md`)
*(Không sửa trực tiếp file `COMEDY_DNA.md` đang `APPROVED`; đề xuất bổ sung giữ trạng thái `PROPOSED` chờ Producer duyệt).*

| Cơ chế yêu cầu | Kết quả kiểm trùng với `CM-01`–`CM-12` | Ánh xạ / Đề xuất |
| :--- | :--- | :--- |
| **Gậy ông đập lưng ông** | **Trùng trực tiếp** `CM-02` (*Gậy ông đập lưng ông*) | Ánh xạ thẳng vào `CM-02`, không tạo mã mới. |
| **Càng chống chế càng lộ** | **Gần trùng** `CM-05` (*Càng giải thích càng toang*) | Ánh xạ vào `CM-05` (mở rộng thêm sắc thái chống chế sĩ diện ngắn gọn). |
| **Cao thủ gặp cao thủ** | **Mở rộng từ** `CM-01` (*Khôn lỏi gặp cao thủ*) | Đề xuất **`CM-13` (`PROPOSED`)**: hai bên ngang cơ lọc lõi đấu trí (ví dụ Bác Tám vs Ông Nội, Mẹ Lé vs Nhân Viên). |
| **Được đằng chân lân đằng đầu** | **Chưa có mã riêng** | Đề xuất **`CM-14` (`PROPOSED`)**: tận dụng chút lợi ban đầu để lấn tới thêm yêu cầu (tham chiếu `DB2-01`, `DB2-05`). |
| **Đồng phạm bất ngờ** | **Chưa có mã riêng** | Đề xuất **`CM-15` (`PROPOSED`)**: nhân vật tưởng ở phe chặn lại bất ngờ tiếp tay ngầm (tham chiếu `DBT-11`, `0033`). |

---

## 2. Dữ liệu tham chiếu lịch sử (Quan sát trung thực)

- **Bựa Bank:** `Stayed to watch: 75.2%` | `Average percentage viewed: 101%`.
- **Húp mắm tôm:** `Stayed to watch: 45.5%` | `Average view duration: 40s` | `Video duration: khoảng 34s`.
- **Giới hạn diễn giải bắt buộc:** Đây là dữ liệu quan sát từ hai video ở các thời điểm và quy mô mẫu khác nhau. Không kết luận nguyên nhân tuyệt đối, không coi `75.2%` là ngưỡng thuật toán YouTube, và không tự dự đoán tỷ lệ viral hay retention cho các hook mới.

---

## 3. 6 nhóm Hook (`H01`–`H06`)

### `H01` — Bắt quả tang
- **Nguyên lý:** Mở đúng khoảnh khắc nhân vật bị phát hiện đang làm chuyện mờ ám, giấu giếm hoặc ăn gian.
- **Khi nên dùng:** Nhân vật đang lén lút (dúi tiền, soi khe hòm cưới, kê chậu hứng ké, rón rén chuồn khỏi shop).
- **Khi không nên dùng:** Tình huống chưa có hành vi sai/ngại rõ ràng trên khung hình.
- **Ví dụ tốt:** *(Bố Lé ghé sát mắt soi khe hòm tiền mừng)* Bác Tám vỗ vai: *"Này, chú định rút lại hay bỏ thêm đấy?"*
- **Ví dụ dở:** Bố Lé đứng trước rạp cưới kể: *"Hôm nay tôi đi ăn cưới mà quên ghi tên phong bì..."*
- **Rủi ro lộ twist:** Nếu người bắt quả tang nói toẹt cả nguyên nhân lẫn kết quả thì mất phần sau.
- **Cách viết lại:** Để người bắt quả tang chỉ hỏi/nhắc trúng hành động đang thấy, giữ kín cách xử lý ở đoạn sau.

### `H02` — Mâu thuẫn trực tiếp
- **Nguyên lý:** Hai nhân vật lộ ngay lợi ích đối lập ở câu đầu tiên.
- **Khi nên dùng:** Tranh miếng ăn, tranh chỗ, cản nhau làm chuyện dở hơi.
- **Khi không nên dùng:** Khi câu chuyện cần sự êm ả bất ngờ hoặc phối hợp ngầm.
- **Ví dụ tốt:** Cu Lươn chặn đũa trên miếng ba chỉ: *"Miếng này con nhìn trước rồi mà!"* — Bố Lé gạt đũa: *"Trẻ con ăn mỡ nặng bụng lắm."*
- **Ví dụ dở:** Hai bố con ngồi ăn bình thường 4 giây rồi mới bàn chuyện thịt nạc thịt mỡ.
- **Rủi ro lộ twist:** Quá tập trung cãi qua cãi lại làm người xem tưởng chỉ là cãi vã thường, không chờ cú lật.
- **Cách viết lại:** Cài thêm 1 chi tiết lệch pha (ánh mắt Mẹ Lé, lý lẽ hơi quá đà của Bố Lé) để báo hiệu sắp có phản đòn.

### `H03` — Câu nói vô lý có chủ đích
- **Nguyên lý:** Nhân vật buông một câu nghe sai sai hoặc lệch hẳn bối cảnh khiến khán giả phải hỏi *"sao lại nói thế?"*.
- **Khi nên dùng:** Có đạo cụ hoặc tình huống cụ thể giải thích ngược ngay sau đó (thẻ giá 2,5 triệu, vòi nước, sách ngược).
- **Khi không nên dùng:** Câu vô lý không gắn với logic thật của nhân vật, dễ bị cảm giác nhảm.
- **Ví dụ tốt:** Bác Tám gọi qua tường lúc Bố Lé đang tưới lan: *"Này, vòi nước nhà chú nay yếu hơn hôm qua đấy!"*
- **Ví dụ dở:** *"Hôm nay trời xanh quá chú nhỉ, tưới cây có vui không?"*
- **Rủi ro lộ twist:** Nói quá lộ vế sau khiến câu hỏi bị trả lời ngay tại giây thứ 2.
- **Cách viết lại:** Chỉ thả vế đòi hỏi/nhận xét vô lý, để 1–2 giây sau mới hé dần nguyên nhân.

### `H04` — Hành động bất thường
- **Nguyên lý:** Một hành động đời thường nhưng bị làm sai cách hoặc lặp kỳ quặc (nghiêng cổ sát mặt cân, lật từng miếng thịt, nhích chậu cây theo vòi nước).
- **Khi nên dùng:** Ý tưởng giàu hình thể, người xem mới tắt tiếng vẫn thấy điều bất thường trong 1 giây.
- **Khi không nên dùng:** Tình huống thuần thoại không có hành động vật lý rõ.
- **Ví dụ tốt:** *(Nhân Viên đặt cam lên cân đồng hồ hỏi chuyện con cái; Mẹ Lé vẫn cười tươi nhưng nghiêng hẳn cổ xuống sát mặt cân)*.
- **Ví dụ dở:** Mẹ Lé đứng thẳng nói: *"Em ơi cân cam cho chị cẩn thận kẻo thiếu nhé."*
- **Rủi ro lộ twist:** Nếu hành động đã tự giải quyết luôn xung đột thì phần giữa bị hụt.
- **Cách viết lại:** Dừng hành động ngay trước khi nhân vật bóc mẽ, để đối phương kịp hỏi hoặc phản ứng.

### `H05` — Đảo vị thế
- **Nguyên lý:** Người tưởng ở cửa dưới (trẻ con, khách mua, người bị quát) lại đang cầm thóp hoặc làm chủ tình huống.
- **Khi nên dùng:** Cu Lươn bóc phốt bố ở cửa hàng, Mẹ Lé nhìn thẳng ngón tay Nhân Viên trên đĩa cân, Bố Lé đứng sau lưng con đang mở sách ngược.
- **Khi không nên dùng:** Khi cần giữ thế trên cơ của nhân vật chính tới tận cuối mới lật.
- **Ví dụ tốt:** *(Nhân Viên bảo cam đúng 2 cân tròn; Mẹ Lé đứng im nhìn thẳng ngón tay Nhân Viên trên mép cân)*: *"Em bỏ tay ra xem nó còn tròn không."*
- **Ví dụ dở:** Mẹ Lé cãi lớn tiếng: *"Em cân điêu nhé, chị thấy tay em chạm vào cân rồi!"*
- **Rủi ro lộ twist:** Lật vị thế quá sớm làm mất phần căng giữa chuyện.
- **Cách viết lại:** Để người cầm thóp chỉ tung 1 tín hiệu lạnh (ánh mắt, câu hỏi mồi) trước khi ra đòn thật ở cuối.

### `H06` — Thiệt hại trước mắt
- **Nguyên lý:** Tiền, đồ ăn, tài sản, sĩ diện hoặc quyền lợi đang có nguy cơ mất ngay trước mắt khán giả.
- **Khi nên dùng:** Quên ghi tên phong bì cưới vừa thả vào hòm, miếng thịt ngon sắp bị ăn mất, túi cam bị nhấc vội khỏi cân.
- **Khi không nên dùng:** Thiệt hại quá mơ hồ hoặc phải giải thích dài bằng con số phức tạp.
- **Ví dụ tốt:** *(Bố Lé vừa nhét phong bì trắng vào hòm cưới thì đông cứng tay)*: *"Thôi xong... Quên ghi tên rồi!"*
- **Ví dụ dở:** Bố Lé giải thích với Mẹ Lé rằng đi ăn cưới mất 500 nghìn mà không ghi tên thì lỗ.
- **Rủi ro lộ twist:** Chỉ dừng ở than vãn mất đồ mà không mở hướng xử lý trớ trêu tiếp theo.
- **Cách viết lại:** Khóa ngay nguy cơ thiệt hại trong 2–3 giây để khán giả tò mò xem nhân vật sẽ xoay xở kiểu gì.

---

## 4. Khung quy tắc Hook thử nghiệm (`0–3s`)

- **`0–1s`:** Có tín hiệu bất thường, hành động hoặc xung đột đủ rõ (người xem mới chưa biết nhân vật vẫn thấy ngay chuyện lạ).
- **`1–2s`:** Người xem bắt đầu hiểu điều đang xảy ra và ai đang muốn gì.
- **`2–3s`:** Xuất hiện lý do muốn xem tiếp (câu hỏi mở hoặc thế kẹt chờ giải quyết).
- *(Lưu ý: Đây là khung thử nghiệm sáng tạo, cho phép các nhịp chồng lên nhau, không áp dụng máy móc từng phần mười giây).*
- **Ưu tiên:** Câu đầu ngắn; vào giữa sự việc; xung đột cụ thể; khẩu ngữ Việt Nam; động cơ rõ; tự hiểu khi chưa biết series.
- **Tránh:** Chào hỏi xã giao không cần thiết; giới thiệu nhân vật; kể lể bối cảnh; hét vô nghĩa; hook giật gân lạc đề; tiết lộ toàn bộ câu chốt; chửi tục; cố nhét từ trending.
