# HOOK INTERNAL EVALUATION V2 — ĐÁNH GIÁ 7 HOOK RÚT GỌN THEO G1–G16 (P4.2.1)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** Producer đã đọc xong [HOOK-BLIND-TEST-V2.md](HOOK-BLIND-TEST-V2.md).
- **Nguồn timing khách quan:** [HOOK-TIMING-AUDIT.md](HOOK-TIMING-AUDIT.md) (`16-tools/hook_timing_calculator.py`, `speech_rate = 3.4 tiếng/giây`, giả định dự toán chưa phải voice thật).

---

## 1. Bảng ánh xạ `H2-01`..`H2-07` & So sánh nén thoại với bản P4.2

| Mã mới | Nguồn biên tập (P4.2) | Idea ID | Số tiếng cũ -> mới | Khai báo mới | Trạng thái timing (`G10`) | Phân loại `G14`/`G15` |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| `H2-01` | `HK-04` *(9.2)* rút gọn | `CL-IDEA-0037` | `24 -> 12` (`-50%`) | `5.0s` | `PASS` | `AUDIO_FIRST` |
| `H2-02` | `HK-08` *(8.8)* rút gọn | `CL-IDEA-0051` | `8 -> 7` (`-12.5%`) | `5.0s` | `PASS` | `VISUAL_FIRST` |
| `H2-03` | `HK-01` *(8.4)* rút gọn | `CL-IDEA-0046` | `19 -> 10` (`-47.4%`) | `5.0s` | `PASS` | `BALANCED` |
| `H2-04` | `HK-09` *(9.0)* rút gọn | `CL-IDEA-0037` | `3 -> 3` *(giữ tối giản)* | `4.5s` | `PASS` | `VISUAL_FIRST` |
| `H2-05` | `HK-07` *(8.7)* rút gọn | `CL-IDEA-0031` | `14 -> 9` (`-35.7%`) | `5.0s` | `PASS` | `BALANCED` |
| `H2-06` | `HK-03` *(8.5)* rút gọn | `CL-IDEA-0051` | `19 -> 10` (`-47.4%`) | `5.0s` | `NEEDS_VOICE_VERIFICATION` | `BALANCED` |
| `H2-07` | Kết hợp `HK-04 + HK-09` | `CL-IDEA-0037` | `24/3 -> 8` | `5.0s` | `PASS` | `VISUAL_FIRST` |

---

## 2. Đánh giá tổng hợp `G1`–`G9` (tham chiếu P4.2) & 7 cổng mới `G10`–`G16`

*(Ghi chú: `G1`–`G9` tham chiếu từ [../P4.2/HOOK-INTERNAL-EVALUATION.md](../P4.2/HOOK-INTERNAL-EVALUATION.md) — không lặp lại định nghĩa; `G14` Silent comprehension và `G15` Audio-only naturalness là **diagnostic gates**, không dùng để tự động loại hook hành động câm).*

| Mã | `G1–G9` (tóm tắt) | `G10` Timing | `G11` First frame | `G12` Curiosity | `G13` Payoff | `G14` Silent *(diag)* | `G15` Audio-only *(diag)* | `G16` Compression | Nhược điểm thật / Lưu ý diễn xuất |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| `H2-01` | Đạt 9/9 | `PASS` | `OK` | `OK` | `OK` | `WARN` *(cần thấy tường + vòi)* | `OK` (`AUDIO_FIRST`) | `OK` (`-50%`) | `G14`: Tắt tiếng 0–2s chỉ thấy người gọi qua tường, phải đợi giây 3.3 chỉ chậu quất mới rõ lý do; bù lại `AUDIO_FIRST` kéo cực tốt bằng giọng Bác Tám. |
| `H2-02` | Đạt 9/9 | `PASS` | `WARN` | `OK` | `OK` | `OK` (`VISUAL_FIRST`) | `WARN` | `OK` | `G11`/`G15`: Bắt buộc khung hình đầu thấy rõ mặt phong bì trắng trơn không chữ trước khi lọt khe; nếu chỉ nghe *"Thôi xong / Gì?"* ở 0–3.4s thì hơi chậm vào bối cảnh. |
| `H2-03` | `G1` `WARN` | `PASS` | `WARN` | `OK` | `OK` | `OK` | `OK` (`BALANCED`) | `OK` (`-47%`) | `G1`/`G11`: Khung đầu cần cận cảnh ngón tay Nhân Viên tì nhẹ lên mép đĩa cân để khán giả bắt đúng lỗi ngay 0–2s. |
| `H2-04` | `G2` `WARN` | `PASS` | `OK` | `OK` | `OK` | `OK` (`VISUAL_FIRST`) | `WARN` | `OK` | `G15`: 0–3.2s hoàn toàn câm nên yếu khi chỉ nghe audio; đây là lựa chọn `VISUAL_FIRST` có chủ đích, dựa vào nhịp lia vòi – nhích chậu đồng bộ. |
| `H2-05` | Đạt 9/9 | `PASS` | `OK` | `OK` | `OK` | `OK` | `OK` (`BALANCED`) | `OK` (`-36%`) | Nhịp câm cuối `4.0–5.0s` đòi hỏi biểu cảm ánh mắt Cu Lươn liếc Mẹ Lé đủ rõ để báo hiệu sắp có màn phản đòn. |
| `H2-06` | `G1` `WARN` | `NEEDS_VOICE_VERIFICATION` | `OK` | `OK` | `OK` | `OK` | `OK` (`BALANCED`) | `OK` (`-47%`) | `G10`: Lượt 3 (6 tiếng = `1.76s` + `0.20s` pause trong `2.10s`, biên `0.14s`) cần test voice thật ở P6; `G1`: cần giải thích quên ghi tên ngay giây 5–6 kẻo tưởng định trộm tiền. |
| `H2-07` | Đạt 9/9 | `PASS` | `OK` | `OK` | `OK` | `OK` (`VISUAL_FIRST`) | `OK` | `OK` | Khắc phục được đoạn câm quá dài của `H2-04` nhờ câu gọi *"Chú vặn mạnh tí!"* ngay giây `1.8s`; cần diễn rõ động tác nhích chậu trong 1.8 giây đầu. |
