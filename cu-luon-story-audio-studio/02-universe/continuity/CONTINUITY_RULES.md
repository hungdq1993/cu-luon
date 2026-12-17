# CONTINUITY RULES — QUY TẮC LIÊN TỤC VŨ TRỤ & BACKLOG (P2)

- **Phiên bản:** `v1.0` (`PROPOSED` / `WAITING_APPROVAL`)
- **Mục đích:** Bảo vệ tính nhất quán của 7 nhân vật lõi qua hàng trăm tập mà vẫn giữ độ linh hoạt sáng tạo của sitcom hài Việt Nam; đồng thời ngăn AI tự suy diễn chi tiết của một tập lẻ thành sự thật vĩnh viễn.

---

## 1. Hệ thống 6 nhãn Continuity bắt buộc

Mọi thông tin về nhân vật, nghề nghiệp, học lực, tài chính hay tình huống đều phải được phân loại vào đúng 1 trong 6 nhãn sau:

| Nhãn | Định nghĩa | Quyền sửa đổi | Ví dụ áp dụng |
| :--- | :--- | :--- | :--- |
| **`CHARACTER CANON`** | Thông tin chính thức đã được Executive Producer phê duyệt và giữ ổn định xuyên suốt vũ trụ. | Chỉ đổi qua Change Request (`CHANGE_POLICY.md`) + phê duyệt EP. | `CL-CHR-001` là Cu Lươn (`cu_luon`, nhân vật trẻ em); `CL-CHR-002` là Bố Lé (`bo_lun`). |
| **`PROPOSED`** | Thông tin đang đề xuất trong Character Bible v1.0, chờ Executive Producer phê duyệt chính thức. | Cập nhật trong vòng review P2 trước khi phê duyệt. | Đề xuất Mô hình B cho `CL-CHR-007`; bảng xưng hô hai chiều của 21 cặp. |
| **`UNKNOWN`** | Dữ liệu chưa được xác định chính thức; **cấm AI tự bịa** và ghi như sự thật canon. | Chỉ đổi khi có quyết định tường minh của EP. | Tuổi chính xác của 7 nhân vật; nghề nghiệp chính thức của Bố Lé, Mẹ Lé, Bác Tám, Bà Hàng Xóm. |
| **`EPISODE-ONLY`** | Chi tiết chỉ tồn tại để phục vụ tình huống của đúng một tập; **không mặc định kéo sang tập sau**. | Tự do thiết lập theo kịch bản từng tập nếu không trái `CHARACTER CANON`. | Bố Lé quên mang đủ tiền trả cà phê; Cu Lươn giả vờ không biết phép cộng; thiệp mời bị nhét nhầm khe cổng. |
| **`RECURRING GAG`** | Miếng hài, thói quen hoặc đạo cụ được phép lặp lại có kiểm soát ở nhiều tập để tăng độ nhận diện (nhưng không ép lặp mọi tập). | Cần theo dõi tần suất qua Series Variety (`P3`–`P5`). | Ông Nội nhắm mắt "nghe" TV; tủ đồ tiết kiệm của Ông Nội; hộp bánh quy sắt đựng kim chỉ; cuốn sổ ghi tiền mừng của Bố Lé. |
| **`TEMPORARY ROLE`** | Vai trò nghề nghiệp hoặc nhiệm vụ tạm thời một nhân vật đảm nhiệm trong 1 tập cụ thể, không khóa thành nghề trọn đời. | Tự do dùng theo tập nếu hợp tính cách, phải gắn nhãn `TEMPORARY ROLE` trong hồ sơ tập. | Bác Tám làm thầy lang trong tập lịch sử; `CL-CHR-007` đứng quầy ngân hàng, quán phở, quán cà phê hay tiệm cắt tóc. |

---

## 2. Ba ví dụ bắt buộc về quy tắc KHÔNG SUY DIỄN QUÁ MỨC

1. **Bác Tám từng làm thầy lang trong một tập lịch sử:**
   - Phân loại: `TEMPORARY ROLE` / `EPISODE-ONLY`.
   - **Quy tắc:** **KHÔNG** tự động kết luận nghề chính thức của Bác Tám là thầy lang. Trong các tập khác, Bác Tám vẫn là người hàng xóm lọc lõi, từng trải, có thể xuất hiện ở đầu ngõ, quán nước hoặc nhận một `TEMPORARY ROLE` khác khi cần.
2. **Cu Lươn từng hỏi *"ba cộng bảy bằng mấy ạ?"* (hoặc giả vờ không biết làm toán):**
   - Phân loại: `EPISODE-ONLY`.
   - **Quy tắc:** **KHÔNG** tự động kết luận Cu Lươn học kém/học dốt cố định. Cu Lươn có thể giả vờ không biết phép cộng để phối hợp với Bố Lé đuổi khéo Bà Hàng Xóm, nhưng ở tập khác vẫn tính nhẩm tiền công rất nhanh.
3. **Bố Lé từng mở ví chỉ còn hai tờ 5 nghìn và thiếu số dư trả cà phê (`CAL-MS-10`):**
   - Phân loại: `EPISODE-ONLY`.
   - **Quy tắc:** **KHÔNG** tự động kết luận cả gia đình Bố Lé nghèo khổ hay túng quẫn. Chi tiết đó chỉ phục vụ tình huống "sĩ diện mời trước khi kiểm tra ví/tài khoản bị vợ quản lý".

---

## 3. Quy định vòng đời nhân vật (Thêm, Sửa, Đổi tên, Ngừng sử dụng & Khôi phục)

1. **Nguyên tắc bất biến:** `Permanent ID` (`CL-CHR-001`..`CL-CHR-007`) không bao giờ bị tái sử dụng cho nhân vật khác và hoàn toàn độc lập với `display_name`.
2. **Thêm nhân vật mới (ngoài 7 nhân vật lõi):**
   - Bị cấm tự ý tạo tại P2.
   - Khi cần bổ sung ở phase sau: phải lập đề xuất rõ lý do cốt truyện (tại sao 7 nhân vật hiện tại không gánh được), cấp ID tuần tự tiếp theo (`CL-CHR-008`), kiểm tra khả năng dựng rig ở Animation Studio downstream và phải có phê duyệt của Executive Producer.
3. **Sửa tính cách / Đổi tên hiển thị (`display_name`):**
   - Nếu Character Bible đang `APPROVED` (chưa `LOCKED`): cập nhật phiên bản tài liệu + ghi `DECISION_LOG.md` sau khi EP đồng ý.
   - Nếu Character Bible đã `LOCKED`: bắt buộc lập Change Request theo [../../00-governance/CHANGE_POLICY.md](../../00-governance/CHANGE_POLICY.md), đánh giá ảnh hưởng tới các tập đang sản xuất, **không sửa ngược các tập đã hoàn thành**.
   - Đổi `display_name` thì đưa tên cũ vào mảng `aliases` trong `13-registry/characters.yaml`, giữ nguyên `id` và `animation_role`.
4. **Ngừng sử dụng (`retired: true`) và Khôi phục:**
   - Không xóa dòng nhân vật khỏi `13-registry/characters.yaml` để không làm gãy tham chiếu các tập cũ.
   - Đánh dấu `retired: true`, `status: "DEPRECATED"` hoặc `"ARCHIVED"`, ghi rõ ngày và lý do. Khi cần đưa trở lại, đặt lại `retired: false` sau khi được EP phê duyệt.

---

## 4. Ghi nhận Quyết định & Backlog từ Creative Director sau P1.2 (`CL-DEC-023`)

Các hạng mục dưới đây được ghi nhận chính thức cho các phase sau (**KHÔNG** mở lại P1 và **KHÔNG** sửa hàng loạt kịch bản P1):

- **4 Golden Samples ưu tiên tham chiếu chất giọng & nhịp hài:**
  1. `CAL-MS-08` (*Hộp Bánh Trên Bàn*) — **Ứng viên Pilot ưu tiên hiện tại** *(chưa phải quyết định sản xuất chính thức)*.
  2. `CAL-MS-06` (*Công Quét Sân*).
  3. `CAL-MS-04` (*Ai Cầm Chìa Khóa?*).
  4. `CAL-PP-08` (*Ông Nội xem tivi* — `GOLD-01`).
- **8 điểm backlog kỹ thuật & sáng tạo chuyển sang P3 / P4 / P10:**
  1. **MS09 (*Đôi Tất Thủng*):** Khi đưa vào dựng/tiền kỳ, cần làm rõ động tác tháo chiếc giày phải (hiện kịch bản mới tả tháo giày trái rồi xỏ dép bằng chân phải).
  2. **MS02 (*Hàng Xóm Giúp Nhau*):** Cần xác định rõ trong diễn xuất xem Cu Lươn đang cố tình giả vờ không biết phép cộng để phối hợp với Bố Lé hay thực sự lúng túng.
  3. **MS07 (*Bát Phở Đầu Ngõ*):** Còn quá nhiều phép tính cộng trừ giá tiền — cần nén bớt con số nếu phát triển thành kịch bản sản xuất.
  4. **MS11 (*Tấm Thiệp Trên Bàn*):** Chưa đủ mạnh để ưu tiên làm Pilot (chuyển ưu tiên hiện tại sang `CAL-MS-08`).
  5. **Ghi nhận version phương pháp Timing:** Phương pháp ước tính timing P1.2 (`0.4s × số lần chuyển người nói + 0.5s` và `2.0s × số hành động độc lập`) đã thay đổi so với ước tính thủ công P1.1 — mọi đối chiếu sau này phải ghi rõ version công thức.
  6. **Yêu cầu cho P4 Script Engine:** Bắt buộc bổ sung bước kiểm tra lượng thông tin thực sự xuất hiện trong **0–3 giây đầu** (không chỉ kiểm tra độ dài câu Hook).
  7. **Định hướng Twist:** Ưu tiên twist sinh ra từ **tính cách và hành động nhân vật** (như `CAL-MS-08`, `CAL-MS-04`) thay vì twist từ sự tình cờ bên ngoài.
  8. **Chống rập khuôn cấu trúc:** **Không mặc định mỗi kịch bản đều cần twist cuối** — cho phép kết bằng tình huống leo thang, hành động câm hoặc phản ứng tính cách gọn.
