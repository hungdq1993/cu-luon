# CHARACTER DIALOGUE & PING PONG ENGINE (P4.3)

- **Dự án:** CU LUON — STORY & AUDIO STUDIO (`CLSA`) | **Series:** *Xóm Ai Cũng Khôn*
- **Phạm vi:** Hệ thống viết hội thoại đối đáp tự nhiên, ngắn, gắt, đúng cá tính từng nhân vật trong khung `10–18s`. Chưa triển khai P4.4, voice, music, SFX hay animation.
- **Tài liệu đối chiếu:** [Character Overview](../../02-universe/characters/CHARACTER_OVERVIEW.md), [Comedy Writing DNA](../P4.1/COMEDY-WRITING-DNA.md), [Character Dialogue DNA](../P4.1/CHARACTER-DIALOGUE-DNA.md), [Comedy DNA Changelog](../P4.1.1/COMEDY-DNA-CHANGELOG.md), [Hook Engine P4.2](../P4.2/HOOK-ENGINE.md), [Hook Blind Test V2](../P4.2.1/HOOK-BLIND-TEST-V2.md).

---

## 1. Dialogue DNA & Hiệu chỉnh từ các mẫu Producer ưu tiên

### 1.1. Mẫu tham chiếu ưu tiên
- **Thoại P4.1 / P4.1.1:** `DBT-12` (`9.2`), `DBT-11` (`9.0`), `DBT-02` (`8.7`), `DB2-01` (`8.7`), `DBT-07` (`8.6`), `DB2-05` (`8.1`).
- **Hook P4.2.1:** `H2-06` (`9.2`), `H2-04` (`8.8`), `H2-02` (`8.7`), `H2-05` (`8.6`), `H2-07` (`8.5`).

### 1.2. Nguyên tắc nén thoại bảo toàn chi tiết gây cười
- Khi rút gọn lời thoại để đạt nhịp Shorts, **tuyệt đối không cắt mất từ/cụm từ mang hàm ý gây cười**.
- **Ví dụ hiệu chỉnh thực tế (`HK-04`):** Cụm ***"hơn hôm qua"*** trong câu *"Vòi nhà chú nay yếu hơn hôm qua đấy!"* ngầm tố cáo Bác Tám đã hứng ké từ nhiều ngày trước. Khi nén thành *"Vòi nay yếu thế chú?"*, câu ngắn đi nhưng mất lớp hài ngầm. Nguyên tắc P4.3: **giữ chi tiết đinh, chỉ cắt từ nối và phần giải thích thừa**.

---

## 2. 8 Kỹ thuật đối đáp Ping Pong (`PP01`–`PP08`) & Kiểm trùng với `CM`

### 2.1. Phân biệt `PP` (Kỹ thuật hội thoại) và `CM` (Cơ chế hài Story Engine)
`PP01`–`PP08` là **kỹ thuật xử lý lượt thoại ở cấp độ câu – nhịp phản hồi**, không nhân bản hay thay thế hệ thống `CM-01`–`CM-12` (`APPROVED`) và `CM-13`–`CM-15` (`PROPOSED` tại P4.2). Một tình huống dùng 1 `CM` chủ đạo có thể kết hợp 2–3 kỹ thuật `PP` khác nhau qua từng nhịp đối đáp.

| Mã `PP` | Tên kỹ thuật hội thoại | Liên hệ với `CM` hiện có | Điểm khác biệt ở cấp độ đối thoại |
| :-: | :--- | :--- | :--- |
| `PP01` | Hỏi xoáy, đáp tỉnh bơ | Hỗ trợ `CM-09` (Hài tỉnh bơ), `CM-13` (`PROPOSED`) | Cặp 2 lượt: câu hỏi dồn góc gặp câu đáp lạnh tanh, không thanh minh. |
| `PP02` | Càng chống chế càng lộ | Hỗ trợ `CM-05` (Càng giải thích càng toang), `CM-04` (Sĩ diện) | Mỗi câu chữa cháy ngắn lại tự để hở thêm một chi tiết mới. |
| `PP03` | Dùng chính lời đối phương phản đòn | Hỗ trợ `CM-02` (Gậy ông đập lưng ông) | Tái sử dụng nguyên văn hoặc cụm từ khóa đối phương vừa nói ở lượt liền trước. |
| `PP04` | Giả ngây thơ để chiếm lợi | Hỗ trợ `CM-06` (Trẻ con bóc phốt), `CM-01` (Khôn lỏi gặp cao thủ) | Cách diễn thái độ lễ phép, ngây ngô trong khi tay đã lấy xong phần lợi. |
| `PP05` | Được đằng chân lân đằng đầu | Hỗ trợ `CM-14` (`PROPOSED`) | Nhịp lấn tới ngay lượt kế tiếp sau khi đối phương vừa nhượng bộ một bước nhỏ. |
| `PP06` | Người thứ ba bất ngờ tiếp tay | Hỗ trợ `CM-15` (`PROPOSED`) | Cú xen ngang đúng nhịp của vai thứ ba làm đổi phe từ 1-chọi-1 thành 2-chọi-1. |
| `PP07` | Đảo ngược vị thế người hỏi và người đáp | Hỗ trợ `CM-07` (Đảo ngược quyền lực) | Người bị chất vấn hỏi ngược hoặc im lặng ép người hỏi phải giải trình lại. |
| `PP08` | Callback, câu cuối gọi lại câu đầu | Kỹ thuật cấu trúc thoại riêng *(không trùng mã `CM`)* | Nhắc lại một chữ hoặc chi tiết nhỏ đã gieo ở 2 lượt đầu để khóa cảnh gọn. |

### 2.2. Định nghĩa & Ví dụ cho từng kỹ thuật `PP01`–`PP08`

#### `PP01` — Hỏi xoáy, đáp tỉnh bơ
- **Nguyên lý:** Đối phương hỏi móc hoặc chất vấn trực diện, nhân vật đáp thẳng sự thật bằng giọng bình thản như chuyện hiển nhiên.
- **Khi dùng:** Cảnh Bác Tám, Ông Nội hoặc Mẹ Lé đối đầu với sự nóng nảy, sĩ diện của Bố Lé.
- **Khi tránh:** Cả hai nhân vật cùng đang cuống hoặc cần cao trào cãi nhanh.
- **Ví dụ tự nhiên:** Bố Lé: *"Bác tính cả giờ bật điều hòa nhà em à?"* — Bác Tám: *"Tám giờ tối bật, nhỏ đều lắm."*
- **Ví dụ gượng ép:** Bố Lé: *"Sao bác lại kê chậu ở đây?"* — Bác Tám: *"Vì bác có thái độ tỉnh bơ nên bác thấy nước chảy là bác hứng thôi."*

#### `PP02` — Càng chống chế càng lộ
- **Nguyên lý:** Nhân vật bị bắt quả tang cố chữa cháy nhưng mỗi câu chống chế lại vô tình xác nhận lỗi nặng hơn.
- **Khi dùng:** Bố Lé sĩ diện bị bắt thóp, Cu Lươn khai vống tiền quỹ lớp.
- **Khi tránh:** Nhân vật thuộc nhóm điềm tĩnh, ít giải thích (Mẹ Lé, Ông Nội).
- **Ví dụ tự nhiên:** Bác Tám: *"Định rút lại à?"* — Bố Lé: *"Đâu, em xem nó rơi chưa!"* — Bác Tám: *"Trắng tinh, không chữ."*
- **Ví dụ gượng ép:** Bố Lé: *"Tôi không rút tiền, tôi chỉ nhìn vào khe vì tôi quên ghi tên trên phong bì cưới mất rồi!"*

#### `PP03` — Dùng chính lời đối phương phản đòn
- **Nguyên lý:** Giữ nguyên lý lẽ hoặc cụm từ người kia vừa nói để quay ngược lợi thế về phía mình.
- **Khi dùng:** Tranh luận trong gia đình, mặc cả hoặc khi một vai vừa nói câu sĩ diện quá đà.
- **Khi tránh:** Khi câu trước quá dài khiến việc lặp lại trở nên lê thê.
- **Ví dụ tự nhiên:** Bố Lé: *"Trẻ con ăn nạc mới lớn nhanh."* — Cu Lươn: *"Thế bố thấp là tại hồi bé hay ăn mỡ à?"*
- **Ví dụ gượng ép:** Cu Lươn: *"Bố vừa bảo trẻ con ăn nạc lớn nhanh, vậy theo logic của bố thì bố bị thấp là do ăn mỡ đúng không ạ?"*

#### `PP04` — Giả ngây thơ để chiếm lợi
- **Nguyên lý:** Giữ giọng lễ phép, mặt ngơ ngác hỏi hoặc đồng ý ngoan ngoãn nhưng hành động lại chốt phần ngon nhất.
- **Khi dùng:** Cu Lươn xử lý người lớn; Ông Nội giả vờ nghe không rõ để kéo thời gian.
- **Khi tránh:** Dùng liên tục làm nhân vật thành hỗn láo hoặc ác ý.
- **Ví dụ tự nhiên:** Cu Lươn *(đã nhai gọn miếng ba chỉ, gật đầu lễ phép)*: *"Của bố ạ. Miếng ngon nhất mà."*
- **Ví dụ gượng ép:** Cu Lươn: *"Con giả vờ ngây thơ thế này để bố không nỡ mắng con khi con ăn miếng thịt này đấy ạ!"*

#### `PP05` — Được đằng chân lân đằng đầu
- **Nguyên lý:** Vừa được nhường hoặc hưởng lợi nhỏ ở lượt trước, lượt sau lập tức đòi thêm phần lớn hơn với giọng tự nhiên.
- **Khi dùng:** Hàng xóm nhờ vả, mặc cả, tận dụng nước/đồ dùng chung.
- **Khi tránh:** Khi bước đòi thêm thiếu cơ sở thực tế nên tạo cảm giác vô lý.
- **Ví dụ tự nhiên:** Bác Tám: *"Hôm qua năm phút đầy gốc. Nay mới ướt mặt."* — *(Bố Lé khóa vòi; Bác Tám bê chậu sang ống điều hòa)*: *"Không sao, bên này vẫn nhỏ đều."*
- **Ví dụ gượng ép:** Bác Tám: *"Tưới xong chậu này chú sang sơn lại luôn cổng nhà bác cho tiện nhé."*

#### `PP06` — Người thứ ba bất ngờ tiếp tay
- **Nguyên lý:** Hai người đang giằng co thì người thứ ba tưởng đứng ngoài bất ngờ thả một câu hoặc hành động làm đổi hẳn thế trận.
- **Khi dùng:** Cảnh 3 người trở lên (mâm cơm, phòng khách, rạp cưới, đầu ngõ).
- **Khi tránh:** Người thứ ba chỉ xuất hiện để bình luận lại chuyện khán giả đã thấy.
- **Ví dụ tự nhiên:** Cu Lươn *(gắp miếng ba chỉ sang bát Mẹ Lé)*: *"Thế con nhường mẹ, mẹ hay kêu phí nhất nhà."* — Mẹ Lé *(cắn gọn)*: *"Ừ, ngon thật."*
- **Ví dụ gượng ép:** Mẹ Lé: *"Hai bố con nhà này lúc nào cũng tranh nhau miếng thịt, buồn cười thật đấy."*

#### `PP07` — Đảo ngược vị thế người hỏi và người đáp
- **Nguyên lý:** Người tưởng đang ở cửa dưới im lặng, dùng hành động hoặc hỏi ngược một câu ngắn khiến người đang nắm thế chủ động bị bối rối.
- **Khi dùng:** Mẹ Lé bắt bài Cu Lươn bằng màn hình điện thoại; Bố Lé hỏi vặn Bác Tám.
- **Khi tránh:** Đảo vị thế quá nhiều lần trong 10 giây làm khán giả rối ai đang thắng.
- **Ví dụ tự nhiên:** Cu Lươn: *"Mẹ ơi, mai lớp con đóng quỹ năm chục."* — Mẹ Lé *(mở app ngân hàng)*: *"Đọc số tài khoản cô giáo đây."*
- **Ví dụ gượng ép:** Mẹ Lé: *"Mẹ hỏi ngược lại con là con có dám đưa số tài khoản cô giáo để mẹ kiểm chứng không?"*

#### `PP08` — Callback, câu cuối gọi lại câu đầu
- **Nguyên lý:** Gieo một chi tiết hoặc từ khóa ngắn ở lượt 1–2 rồi dùng lại ở câu chốt để tạo cảm giác khép vòng tròn.
- **Khi dùng:** Mọi tình huống có lý lẽ mở đầu rõ (*"gọng phối màu"*, *"miếng ngon nhất"*, *"bền hơn mới"*).
- **Khi tránh:** Cố ép callback thành câu chơi chữ gượng gạo kiểu caption mạng.
- **Ví dụ tự nhiên:** Bố Lé *(chống chế kính dán băng dính đen)*: *"Gọng... phối màu bác ạ."* — Ông Nội *(giơ cuộn băng dính)*: *"Còn nửa cuộn, chú gãy thì sang đây tôi phối cho."*
- **Ví dụ gượng ép:** Ông Nội: *"Đúng là phối màu băng dính đen, phối luôn cả tình hàng xóm!"*

---

## 3. Quy tắc viết thoại thực chiến (Linh hoạt, không đóng khung cứng)

### Ưu tiên
- **`2–8 tiếng`** cho lượt thoại thông thường; cho phép câu dài hơn khi tự nhiên và đúng hơi nói ngoài đời.
- Cho phép lượt chỉ **`1–2 tiếng`** (*"Gì?"*, *"Thật không?"*, *"Kính đấy."*) hoặc **lượt câm bằng hành động** thay lời.
- Câu sau phải **ăn trực tiếp vào câu trước** (phản ứng, né tránh, bẻ ý hoặc chống chế).
- Mỗi nhân vật có **mục đích riêng**; được phép nói dối, lảng tránh, giả vờ không hiểu hoặc chống chế.
- Chỉ dùng từ trending khi thực sự khớp bối cảnh và độ tuổi nhân vật.

### Cấm tuyệt đối
1. Chửi tục, chửi thề (kể cả viết tắt hoặc che tiếng).
2. Nhân vật tự giải thích trò đùa hoặc thuyết minh lại hành động khán giả đã thấy.
3. Hai người thay nhau đọc thông tin cho khán giả nghe (exposition ping-pong).
4. Câu thoại nghe như caption Facebook hoặc văn viết báo chí.
5. Cố nhồi từ trending vào miệng nhân vật trung niên/người già.
6. Cố chơi chữ liên tục ở mọi lượt.
7. Ép câu nào cũng phải gây cười (câu thường được phép rất bình thường để làm nền cho câu đắt).
8. Lời thoại quá thông minh hoặc sách vở so với nhân vật.
9. Nhân vật tự nhiên ngu đi vô lý để phục vụ cú lật.
10. Kết thúc bằng bài học đạo lý sáo rỗng.

---

## 4. Character Consistency — Phản ứng khác nhau trên cùng một tình huống

Giữ nguyên 7 nhân vật lõi theo [Character Overview](../../02-universe/characters/CHARACTER_OVERVIEW.md). *Bà Hàng Xóm* (`CL-CHR-006`) và *Nhân Viên* (`CL-CHR-007`, Mô hình B) giữ đúng chuẩn Character Bible.

**Tình huống đối chiếu chung:** *Phát hiện hộp bánh quy trên bàn bị ai đó ăn sạch chỉ còn lại vỏ không.*

| Nhân vật | Trọng tâm tính cách | Phản ứng điển hình (đúng giọng) | Kiểu câu phải tránh |
| :--- | :--- | :--- | :--- |
| **Cu Lươn** | Lanh lợi, giả ngoan, mượn lời người lớn | *(Cầm vỏ hộp lắc nhẹ)* *"Chắc chuột nó ăn đấy bố ạ, hôm qua bố bảo nhà mình nhiều chuột."* | *"Con không ăn đâu nhé, đừng vu oan cho con!"* |
| **Bố Lé** | Sĩ diện, khôn lỏi, chống chế nhanh | *(Chùi vụn bánh trên mép)* *"Bánh để lâu nó ỉu, bố ăn dọn hộp cho gọn thôi!"* | *"Thôi bố nhận lỗi, bố tham ăn hết của con."* |
| **Mẹ Lé** | Nhìn thấu, ít lời, nói đúng lúc | *(Nhìn vụn bánh trên áo Bố Lé)* *"Chuột nhà này mặc áo xanh à?"* | *"Tôi biết ngay mà, ông lúc nào cũng ăn vụng rồi đổ cho con!"* |
| **Ông Nội** | Chậm, tiết kiệm, giả ngây ngô mà sắc | *(Đậy nắp hộp lại, cất vào tủ)* *"Còn cái hộp sắt. Đựng kim chỉ tốt."* | *"Haha ông thấy vụ này căng đét luôn đấy!"* |
| **Bác Tám** | Tỉnh bơ, bắt bài hàng xóm, vẫn có tình người | *(Nhìn hộp rỗng, cười khẩy)* *"Nhà chú tiếp khách gọn gàng nhỉ. Thôi sang bác làm chén trà."* | *"Nhà chú keo kiệt thế, không còn cái bánh nào à?"* |
