# CREATIVE FINAL EVALUATION — ĐÁNH GIÁ 3 KỊCH BẢN P4-FINAL (SAU CORRECTION)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** Producer đã đọc xong [CREATIVE-FINAL-BLIND-TEST.md](CREATIVE-FINAL-BLIND-TEST.md).
- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(không tự chấm điểm sáng tạo thay Producer, không dùng Python chấm độ hài, không tự phê duyệt P4)*.
- **Cơ sở hiệu chỉnh:** Phản hồi độc lập vòng trước (`CF-01: 7.6`, `CF-02: 7.2`, `CF-03: 8.6` trên baseline `c6369bc`). Chỉnh trực tiếp tại `17-reviews/P4-FINAL/`, giữ nguyên 60 Idea Cards và 4 ứng viên production.

---

## 1. Tóm tắt hiệu chỉnh & Khác biệt so với Idea Card gốc

| Mã Blind | Truy vết Idea gốc | Twist cũ đã bỏ | Hiệu chỉnh đã thực hiện ở vòng Correction |
| :-: | :--- | :--- | :--- |
| `CF-01` | `CL-IDEA-0004` (*Ổ Cắm Hai Lỗ*) | Bỏ cổng USB sau TV. | • Tăng lực hook `0–3.5s`: vào thẳng xung đột vật lý Bố Lé gạt tay Cu Lươn khỏi ổ cắm (*"Bỏ tay ra! Rút là mất hợp đồng đấy!"*).<br>• Giữ cơ chế *"đánh cờ với đối tác"*; rút gọn tổng thoại từ `71` xuống `49` tiếng (`21.7s`).<br>• Bỏ câu chơi chữ *"hợp đồng nóng, khỏi cần quạt"*, thay bằng nhịp ping-pong ngắn: Bố Lé *"Ơ... quạt của anh?!"* — Mẹ Lé *"Nhờ đối tác quạt cho."* |
| `CF-02` | `CL-IDEA-0060` (*Nhường Đường Đầu Ngõ*) | Bỏ payoff Cu Lươn lách qua giữa. | • **Sửa triệt để lỗi logic di chuyển:** Bố Lé + Cu Lươn đi **trong ngõ ra đầu ngõ (`A → B`)**, Bác Tám đi **ngoài đường vào trong ngõ (`B → A`)**. Khi Bố Lé bước xuống vũng nước bên trái, Bác Tám đi tiếp trên gạch khô vào ngõ (`B → A`) còn Cu Lươn bước tiếp trên gạch khô ra đầu ngõ (`A → B`, đúng hướng ban đầu).<br>• Bỏ cụm sách vở *"kính lão đắc thọ"*, đổi thành *"Bác lớn tuổi, cứ đi trước!"*.<br>• Đổi cú kết đời thường bất ngờ: Bố Lé đi **giày trắng** tự bước xuống vũng nước vì sĩ diện, còn Bác Tám vốn đi **dép nhựa tổ ong** chẳng sợ ướt; Cu Lươn đi ngang khen thật thà *"Bác đi dép nhựa mà bố cũng nhường, bố tốt thật đấy!"*. |
| `CF-03` | `CL-IDEA-0022` (*Chiến Thuật Ăn Buffet*) | Bỏ cú chốt bố tự uống nước. | • Giữ cơ chế bố bóc tôm – con ăn thịt.<br>• Rút gọn phần giải thích *"ăn tôm có lời"* từ 3 lượt (`10.3s`) xuống 1 lượt mở (`0–4.3s`).<br>• Thêm **jump cut** hợp lý ở `6.4–8.2s` khi Cu Lươn đặt phịch 3 đĩa tôm nguyên vỏ.<br>• Tăng ping-pong kết: Bố Lé *"Ơ, thế thịt bò của bố?!"* — Cu Lươn *"Thì bố cứ kiếm lãi đi ạ!"* (`19.4s`). |

---

## 2. Kiểm tra thủ công Setup / Payoff & Logic hành động di chuyển

- **`CF-01` (`0004`):**
  - *Setup:* `0.0s` (ổ cắm đúng 2 lỗ đang cắm quạt cây + dây sạc Bố Lé để ngửa trên bàn; tay Cu Lươn vừa chạm vào ổ bị gạt ra); `0.0–8.6s` (Bố Lé khẳng định *"mất hợp đồng"*, *"sắp sập"*).
  - *Payoff:* `8.6–15.4s` (Cu Lươn chạm sáng màn hình lộ pin `98%` + bàn cờ tướng -> Bố Lé chữa *"đánh cờ với đối tác"*); `15.4–21.7s` (Mẹ Lé rút sạc lẫn quạt -> chốt *"Nhờ đối tác quạt cho"*).
- **`CF-02` (`0060`) — Kiểm tra thủ công vị trí, hướng di chuyển & động cơ:**
  - *Trước xung đột (`0.0s`):* Vũng nước bên trái, dải gạch khô bên phải. Bố Lé (giày trắng, hướng `A → B`) đứng trước Cu Lươn (hướng `A → B`), đối mặt Bác Tám (dép nhựa tổ ong, hướng `B → A`).
  - *Lúc né đường (`15.0–16.8s`):* Bố Lé vì sĩ diện sau câu hỏi của con buộc phải bước sang trái xuống vũng nước -> dải gạch khô bên phải trống hoàn toàn.
  - *Sau khi nhường (`16.8–23.8s`):* Bác Tám đi thẳng hướng `B → A` vào trong ngõ trên gạch khô (lộ rõ dép nhựa); ngay khi Bác Tám qua khỏi vị trí Bố Lé, Cu Lươn đi thẳng hướng `A → B` ra đầu ngõ trên chính dải gạch khô đó (đúng hướng ban đầu của hai bố con, không đổi chiều vô lý!).
  - *Setup giày vs dép:* Giày trắng của Bố Lé và dép nhựa tổ ong của Bác Tám đều xuất hiện từ khung hình `0.0s` (không thêm đạo cụ ở cuối).
- **`CF-03` (`0022`):**
  - *Setup:* `0.0s` (đĩa thịt bò chín thơm đặt sẵn trước mặt Bố Lé; Cu Lươn cầm đĩa trống); `0.0–4.3s` (Bố Lé chốt quy tắc *"lấy mỗi tôm thôi, thế mới lời"*).
  - *Payoff:* `6.4–8.2s` (jump cut đặt 3 đĩa tôm nguyên vỏ); `10.5–19.4s` (đổi đĩa thịt bò + ping-pong *"thịt bò của bố?!"* — *"Thì bố cứ kiếm lãi đi ạ!"*).

---

## 3. Rà soát lại `FS01`–`FS18` & Các điểm yếu còn tồn đọng

| Mã | Mục `FS01`–`FS18` đạt `PASS` | Các mục `WARN` & Vấn đề còn tồn đọng cần lưu ý |
| :-: | :--- | :--- |
| `CF-01` | `FS01–FS15`, `FS17–FS18` | `FS16 (WARN)`: Lượt 4 (`8.6–13.0s`) cần cận cảnh màn hình điện thoại thấy rõ số `98%` và bàn cờ tướng để khán giả bắt kịp ngay trong lần xem đầu; lượt 6 (`15.4–17.4s`, `2.0s`) gộp 2 thao tác rút/cắm phích cần diễn hoạt dứt khoát kẻo hơi gấp. |
| `CF-02` | `FS01–FS12`, `FS14–FS18` | `FS13 (WARN)` / `FS16 (WARN)`: Vẫn dùng cặp Bố Lé – Bác Tám ngoài ngõ gần bối cảnh `0037`/`0039` (cần xếp lịch cách nhau); cần khung hình góc thấp từ `0.0s` cho thấy tự nhiên cả giày trắng Bố Lé lẫn dép nhựa Bác Tám mà không phóng cận quá lộ trước giây `16.8s`. |
| `CF-03` | `FS01–FS15`, `FS17–FS18` | `FS16 (WARN)`: Cú jump cut `6.4–8.2s` cần hiệu ứng âm thanh đặt đĩa phịch xuống bàn + chuyển cảnh nhanh dứt khoát ở P8/animation để khán giả hiểu ngay thời gian trôi mà không cần chuyển cảnh dài. |

---

## 4. Kết quả kiểm định Timing 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/giây`)

- **Command thực thi:** `python3 cu-luon-story-audio-studio/16-tools/hook_timing_calculator.py --mode fullscript --source cu-luon-story-audio-studio/17-reviews/P4-FINAL/CREATIVE-FINAL-BLIND-TEST.md --prefix CF --phase-label P4-FINAL --expected-count 3`
- **Tổng hợp:** **`3/3 ROBUST`** | **`0/3 VOICE_SENSITIVE`** | **`0/3 TIMING_REWORK`** (`EXIT 0`, cả 3 kịch bản đều `PASS` ở tất cả 3 tốc độ).

| Mã | Phân khúc | Lượt | Tiếng | `silent_act` | `reaction_beat` | Khai báo | `3.2/s` | `3.4/s` | `3.6/s` | Phân loại |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `CF-01` | Standard Short (`16–25s`) | `8` | `49` | `2.0s` | `0.0s` | `21.7s` | `PASS` | `PASS` | `PASS` | **`ROBUST`** |
| `CF-02` | Extended Short (`26–35s`) | `10` | `50` | `3.6s` | `1.6s` | `25.4s` | `PASS` | `PASS` | `PASS` | **`ROBUST`** |
| `CF-03` | Standard Short (`16–25s`) | `7` | `45` | `1.8s` | `0.0s` | `19.4s` | `PASS` | `PASS` | `PASS` | **`ROBUST`** |
