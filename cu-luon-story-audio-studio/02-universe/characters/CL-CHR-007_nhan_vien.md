# HỒ SƠ NHÂN VẬT: `CL-CHR-007` — NHÂN VIÊN

- **Trạng thái hồ sơ:** `PROPOSED` / `WAITING_APPROVAL` *(Chưa khóa Character Bible; chưa có Voice ID hay cấu hình ElevenLabs — thuộc P6)*

---

## PHÂN TÍCH MÔ HÌNH NHÂN VẬT `CL-CHR-007` (MÔ HÌNH A vs MÔ HÌNH B)

| Tiêu chí đánh giá | Mô hình A: Một nhân vật xuyên suốt có nghề nghiệp cố định *(ví dụ: chỉ làm giao dịch viên ngân hàng)* | Mô hình B: Vai diễn chức năng dùng trong nhiều dịch vụ *(ngân hàng, quán phở, cà phê, tiệm cắt tóc, tạp hóa...)* |
| :--- | :--- | :--- |
| **Continuity (Tính liên tục)** | Rất chặt về lý lịch cá nhân, nhưng **tự bó hẹp** không gian xuất hiện: mỗi khi cần cảnh quán phở, quán cà phê, tiệm cắt tóc hay tạp hóa đều không có nhân vật đứng quầy nếu không tạo thêm nhân vật mới. | Linh hoạt ở mọi bối cảnh dịch vụ bằng nhãn `TEMPORARY ROLE` (từng quầy dịch vụ cụ thể không khóa thành nghề trọn đời). Nguy cơ duy nhất là khán giả thắc mắc sao cùng một gương mặt làm nhiều nơi — giải quyết bằng **running gag ngầm kiểu sitcom** ("làm thêm trăm nghề") hoặc coi là archetype dịch vụ chung. |
| **Chi phí Animation downstream** | Nếu muốn có cảnh quán phở, cà phê, cắt tóc mà giữ Mô hình A, Animation Studio buộc phải vẽ và rig thêm nhiều nhân vật phụ mới -> **tăng mạnh chi phí và thời gian sản xuất**. | Tái sử dụng **100% 1 rig duy nhất `teller` trong `cast.js`** (chỉ đổi đạo cụ hoặc màu áo/tạp dề nhẹ khi cần) -> **chi phí animation bằng 0 cho nhân vật mới**. |
| **Khả năng mở rộng (hàng trăm tập)** | Thấp — tuyến *Dịch vụ đời thường* và *Mua bán* sẽ bị lặp bối cảnh ngân hàng mãi. | Cao — phục vụ trọn vẹn các trụ cột *Mua bán*, *Dịch vụ đời thường*, *Chợ búa*, *Quán nước*, *Công nghệ trong đời sống* cho hàng trăm tập mà không cần phình danh sách `Character ID`. |

### Đề xuất chính thức (`PROPOSED` — Chờ Executive Producer phê duyệt)
- **Chọn Mô hình B có neo bản sắc tính cách (Hybrid Functional Archetype):**
  1. Giữ **1 Permanent ID duy nhất `CL-CHR-007`** và **1 `animation_role: teller`**, hoạt động như vai diễn chức năng đứng quầy trong nhiều dịch vụ đời thường (quán phở, quán cà phê, ngân hàng, tiệm cắt tóc, cửa hàng tiện lợi...).
  2. Gắn nhãn **`TEMPORARY ROLE`** cho từng nơi làm việc cụ thể của mỗi tập (không khóa cố định là nhân viên ngân hàng hay phục vụ phở).
  3. **Neo bản sắc tính cách nhất quán:** Dù đứng ở quầy nào, `CL-CHR-007` luôn giữ chung một cốt lõi — **lịch sự, chuyên nghiệp, bám quy định, phản đòn tỉnh bơ bằng đúng bảng giá/luật quán, và có giới hạn kiên nhẫn rõ ràng**. Nhờ vậy xóa tên nhân vật vẫn nhận ra ngay giọng điệu `CL-CHR-007`.

---

## PHẦN A — HỒ SƠ NHÂN VẬT (25 MỤC)

1. **Permanent ID:** `CL-CHR-007` (`CHARACTER CANON`)
2. **Display name:** `Nhân Viên` (`CHARACTER CANON`)
3. **Animation role:** `teller` (`CHARACTER CANON`, khớp `cast.js`)
4. **Legacy aliases:** Không có (`[]`).
5. **Narrative role:** Cánh cổng kết nối gia đình Cu Lươn với xã hội dịch vụ/mua bán bên ngoài; là "bức tường thực tế có quy định" thử thách các pha mặc cả, khôn vặt hoặc sĩ diện của Bố Lé và hàng xóm. **Không mặc định gian lận hay khinh khách**.
6. **Tính cách cốt lõi (`PROPOSED` dựa trên baseline):**
   - Lịch sự, đúng chuẩn dịch vụ (`"Dạ..."`, `"...ạ"`), nhưng cực kỳ tỉnh táo trước mọi chiêu lách bảng giá (`CAL-MS-07`: khách đòi nhiều thịt ít bánh -> báo thẳng giá 45k, gợi ý ngược *"nhiều bánh không thịt hai chục thôi"*).
   - Bám quy định và biết tính toán lợi ích chung của quán (`CAL-MS-07`: hạ giọng tặng đĩa hành để chặn hiệu ứng dây chuyền sang các bàn khách khác).
   - Có giới hạn kiên nhẫn tự nhiên khi gặp khách dây dưa quá đà.
7. **Điều nhân vật muốn:**
   - Làm tròn ca làm việc, thu đúng tiền, tránh rắc rối với chủ quán và giữ yên ổn cho các khách hàng khác.
8. **Điều nhân vật sợ:**
   - Bị hụt két/thu thiếu tiền phải tự bỏ tiền túi bù; hoặc khách làm ầm ĩ khiến cả quán bị ảnh hưởng.
9. **Điểm yếu:**
   - Bị ràng buộc bởi thái độ lịch sự *"khách hàng là thượng đế"* nên không thể cãi tay đôi thoải mái như người trong ngõ; dễ phải nhượng bộ nhỏ để giữ trật tự quán (`CAL-MS-07`).
   - Khi mệt cuối ca dễ lỡ miệng nói câu thật thà quá mức (như *"thế em cắt phần tóc hay cấy thêm phần trán ạ?"*, `CAL-PP-09`).
10. **Năng lực thật:**
    - Thuộc lòng bảng giá, điều kiện khuyến mãi chữ nhỏ (`CAL-HK-10`) và xử lý tình huống bán hàng cực nhanh.
    - Biết chặn màn chữa cháy của khách bằng thông tin thực tế hoàn toàn lịch sự (`CAL-MS-10`: *"Dạ Wi-Fi quán em mở sẵn, không có mật khẩu ạ."*).
11. **Thói quen đời thường:**
    - Ghi sổ order không cần ngẩng lên (`CAL-MS-07`), tay cầm hóa đơn hoặc chỉ thẳng vào bảng giá/biển khuyến mãi.
    - Nở nụ cười công nghiệp rất đều ngay cả khi vừa nói một câu khiến khách đứng hình.
12. **Điều khiến nhân vật mất bình tĩnh:**
    - Khách mặc cả vô lý kéo dài giờ cao điểm, đứng chắn quầy, hoặc định lôi kéo các bàn khác cùng đòi giảm giá.
13. **Điều khiến nhân vật xấu hổ:**
    - Tính nhầm tiền thối hoặc đọc nhầm hóa đơn khiến khách bắt lỗi ngược lại.
14. **Mâu thuẫn nội tại:**
    - Bên trong rất muốn nói thẳng cho khách hết bày trò, nhưng bên ngoài vẫn phải giữ đúng chữ *"Dạ... ạ"* và quy chuẩn dịch vụ.
15. **Cách che giấu khuyết điểm:**
    - Nếu lỡ sơ suất nhỏ, xử lý chuyên nghiệp ngay: xin lỗi gọn, sửa lại lập tức và bám đúng quy trình.
16. **Cách ứng xử khi thắng:**
    - Giữ mặt tỉnh bơ, cười nhẹ đúng chuẩn dịch vụ, không hả hê (*"Dạ em cảm ơn anh ạ"*).
17. **Cách ứng xử khi thua / phải nhượng bộ:**
    - Nhượng bộ có tính toán để khóa thiệt hại ở mức thấp nhất (`CAL-MS-07`: hạ giọng tặng đĩa hành 5k thay vì giảm 10k, kèm câu nhắc khéo *"Anh ngồi xuống đi kẻo khách khác nghe thấy"*).
18. **Cách ứng xử khi bị phát hiện nói dối:**
    - Không chủ động gian lận hay nói dối khách; nếu bị hiểu nhầm do điều kiện khuyến mãi thì chỉ thẳng vào dòng chữ nhỏ trên biển quy định.
19. **Cách ứng xử khi gặp chuyện bất ngờ:**
    - Khựng tay ghi chép một nhịp, liếc nhanh xung quanh đánh giá tình hình rồi đưa phương án xử lý gọn nhất (`CAL-MS-07`, lượt 8).
20. **Cơ chế gây cười phù hợp:**
    - Đấu khẩu hai người đều khôn (`CM-08`), hài tỉnh bơ bằng quy định (`CM-09`), đánh sập lý do chữa cháy bằng thông tin lịch sự (`CM-05`), lỡ miệng thật thà cuối ca (`CM-10`).
21. **Cơ chế gây cười không phù hợp:**
    - Chặt chém lừa đảo khách hàng, khinh thường khách nghèo, hoặc gào thét chửi khách.
22. **Giới hạn hành vi:**
    - Luôn giữ tối thiểu phép lịch sự giao tiếp dịch vụ; phản đòn bằng logic giá cả/quy định chứ không công kích cá nhân.
23. **Những điều nhân vật sẽ không làm:**
    - Không gian lận tiền thừa; không đuổi khách vô cớ; không bỏ qua quy định an toàn/vệ sinh cơ bản.
24. **Những ngoại lệ hợp lý:**
    - Khi hết giới hạn kiên nhẫn sau nhiều lần bị xin thêm vô lý (`CAL-PP-04`), có thể thả một câu châm biếm lịch sự rõ ý (*"Thêm luôn bó rau muống em tính tiền cả thể nhé anh?"*).
25. **Khả năng phát triển dài hạn:**
    - Với Mô hình B (`PROPOSED`), `CL-CHR-007` mở khóa toàn bộ trụ cột *Mua bán*, *Dịch vụ đời thường*, *Quán nước*, *Công nghệ thanh toán* mà không cần tạo thêm nhân vật phụ.

---

## PHẦN B — CHARACTER DIALOGUE DNA

- **Nhịp nói:** Đều, rõ ràng, gọn gàng, hơi nhanh kiểu người quen tiếp nhiều khách; hiếm khi mất nhịp.
- **Độ dài câu ưu tiên:** `4–14 tiếng`; hay kẹp thông tin con số hoặc điều kiện quy định rất rõ.
- **Cách mở lời:** Thường mở bằng *"Dạ..."* hoặc báo thẳng giá/tình trạng (*"Bốn lăm nghìn ạ."*, *"Dạ hai ly của anh hết sáu mươi nghìn ạ."*).
- **Cách kết thúc câu:** Gần như luôn có *"ạ"* ở cuối câu — đây là dấu hiệu nhận diện rõ nhất của `CL-CHR-007` so với 6 nhân vật còn lại (trừ Cu Lươn dùng *"ạ"* kiểu trẻ con với người lớn).
- **Cách ngắt lời:** Ít ngắt lời thô; thường đợi khách nói xong lý do rồi mới nhẹ nhàng đưa thông tin phản bác.
- **Cách nói kháy:** Nói kháy được bọc trong khuôn mẫu lịch sự dịch vụ (*"Thêm luôn bó rau muống em tính tiền cả thể nhé anh?"*, *"Hay anh lấy nhiều bánh không thịt, hai chục thôi."*).
- **Cách nói dối:** Không nói dối; chỉ áp dụng đúng câu chữ quy định (ví dụ điều kiện chữ nhỏ của biển khuyến mãi).
- **Cách chống chế:** Viện quy định của quán/cửa hàng (*"Dạ bên em quy định thế ạ"*).
- **Cách mặc cả:** Báo thẳng bảng giá cộng/trừ minh bạch; chỉ nhượng bộ tặng kèm nhỏ khi có lợi cho trật tự quán.
- **Cách phản ứng khi quê:** Giữ nụ cười công nghiệp, xin lỗi gọn và sửa ngay.
- **Cách phản ứng khi bị bắt bài:** Hạ giọng một tông, chuyển từ thế quy định sang thế thương lượng thực tế (`CAL-MS-07`).
- **Mức độ sử dụng tiếng lóng:** Rất thấp — ngôn ngữ giao tiếp phổ thông, gọn, chuẩn dịch vụ.
- **Mức độ sử dụng trending:** Không dùng (trừ khi trích tên món/gói dịch vụ).
- **Cách xưng hô theo từng quan hệ (`PROPOSED`):**
  - Với Cu Lươn: `anh/chị/cô – cháu/em` (tùy vai trò dịch vụ)
  - Với Bố Lé: `em – anh`
  - Với Mẹ Lé: `em – chị`
  - Với Bác Tám: `cháu/em – bác/chú`
  - Với Ông Nội: `cháu – ông`
  - Với Bà Hàng Xóm: `em/cháu – chị/cô`
- **Kiểu câu không phù hợp:** Xưng *"mày – tao"*, câu chuyện riêng tư gia đình, giọng cà khịa suồng sã như người trong ngõ.
- **Ghi chú câu cửa miệng & Voice:** Không lặp một câu cửa miệng cố định; **chưa chọn Voice ID hay cấu hình ElevenLabs** (thuộc P6).

---

## PHẦN C — 10 VÍ DỤ THOẠI ĐÚNG VAI & 5 VÍ DỤ THOẠI SAI VAI

### 10 Ví dụ thoại ĐÚNG VAI (`DV-01`..`DV-10`)
- **`DV-01`:** *(Bố Lé kêu mạng quán yếu không quét được QR)* *"Dạ Wi-Fi quán em mở sẵn, không có mật khẩu ạ."* — **Lý do:** Hoàn toàn lịch sự, đúng nhiệm vụ hỗ trợ khách nhưng vô tình bóc thẳng lời chữa cháy.
- **`DV-02`:** *(Bố Lé đòi nhiều thịt ít bánh giá thường)* *"Nhiều thịt thêm mười nghìn. Hay anh lấy nhiều bánh không thịt, hai chục thôi."* — **Lý do:** Phản đòn sắc bén bằng đúng cấu trúc bảng giá.
- **`DV-03`:** *(Sợ bàn khác nghe thấy logic trừ tiền của Bố Lé)* *"Thôi, em tặng anh đĩa hành. Anh ngồi xuống đi kẻo khách khác nghe thấy."* — **Lý do:** Nhượng bộ có tính toán để giữ trật tự quán.
- **`DV-04`:** *(Bố Lé mua thịt cứ xin thêm hành rồi thêm ớt)* *"Thêm luôn bó rau muống em tính tiền cả thể nhé anh?"* — **Lý do:** Châm biếm lịch sự khi chạm giới hạn kiên nhẫn.
- **`DV-05`:** *(Nhìn ảnh diễn viên rồi nhìn trán hói của khách)* *"Dạ... thế em cắt phần tóc hay cấy thêm phần trán ạ?"* — **Lý do:** Thật thà tỉnh bơ, vẫn giữ nguyên *"Dạ... ạ"*.
- **`DV-06`:** *(Giải thích biển cắt tóc miễn phí)* *"Dạ miễn phí cho khách đi cùng ông bà trên chín mươi tuổi ạ."* — **Lý do:** Bám đúng quy định chữ nhỏ với thái độ bình thản.
- **`DV-07`:** *(Báo giá nước)* *"Dạ hai ly của anh hết sáu mươi nghìn ạ."* — **Lý do:** Câu dịch vụ chuẩn mực, tự nhiên không cố hài.
- **`DV-08`:** *(Ghi sổ không ngẩng lên)* *"Bốn lăm nghìn ạ."* — **Lý do:** Gọn 4 tiếng, nhịp người quen làm dịch vụ.
- **`DV-09`:** *(Báo phụ phí)* *"Hành chần năm nghìn, nước béo năm nghìn. Tổng bốn lăm ạ."* — **Lý do:** Minh bạch, rõ ràng, không gian lận.
- **`DV-10`:** *(Khi khách đòi đổi hàng đã bóc tem)* *"Dạ hàng bóc tem bên em không nhận đổi, em chỉ hỗ trợ kiểm tra lại thôi ạ."* — **Lý do:** Lịch sự, bám quy định, không khinh khách.

### 5 Ví dụ thoại SAI VAI (`SV-01`..`SV-05`)
- **`SV-01`:** *"Không có tiền thì biến ra khỏi quán cho tôi bán hàng!"* — **Lý do sai:** Thô lỗ, khinh khách, phá vỡ bản chất lịch sự dịch vụ của `CL-CHR-007`.
- **`SV-02`:** *"Hôm nay tôi cố tình tính đắt lên gấp đôi cho chừa thói mặc cả nhé!"* — **Lý do sai:** Gian lận chặt chém, trái với giới hạn không gian lận.
- **`SV-03`:** *"Chú ơi, hàng xóm với nhau ai tính công, chú giúp em tí đi!"* — **Lý do sai:** Lệch sang giọng nhờ vả ngõ xóm của Bà Hàng Xóm.
- **`SV-04`:** *"Mày nhìn bảng giá đi rồi hẵng nói chuyện với tao!"* — **Lý do sai:** Sai hoàn toàn cách xưng hô dịch vụ.
- **`SV-05`:** *"Thôi em tặng anh cả bát phở miễn phí luôn, anh cứ ăn thoải mái đi ạ!"* — **Lý do sai:** Mất tính thực tế và trách nhiệm bảo vệ két/quy định của nhân viên.
