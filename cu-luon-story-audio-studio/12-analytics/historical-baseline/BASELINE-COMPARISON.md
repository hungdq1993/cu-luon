# BASELINE COMPARISON — ĐỐI CHIẾU DỮ LIỆU LỊCH SỬ TIỀN-CLSA

- **Ngày ghi nhận:** `2026-12-17`
- **Nguồn:** Snapshot YouTube Studio do Executive Producer cung cấp
- **Tài liệu nguồn chi tiết:** [BUA-BANK-50K.md](BUA-BANK-50K.md) | [THAY-LANG-BAC-TAM.md](THAY-LANG-BAC-TAM.md)
- **Tích hợp vòng phản hồi:** [../../00-governance/CREATIVE_FEEDBACK_LOOP.md](../../00-governance/CREATIVE_FEEDBACK_LOOP.md)

---

## 1. Bảng đối chiếu trực tiếp (Phân tách 5 nhãn nhận thức)

| Chỉ số | Bựa Bank (`BUA-BANK-50K`) | Thầy Lang Bác Tám (`THAY-LANG-BAC-TAM`) | Nhãn dữ liệu |
| :--- | :---: | :---: | :---: |
| **Duration** | `32.23s` | `33.57s` | `OBSERVED DATA` |
| **Snapshot age** | `~69 hours` | `~19.5 hours` | `OBSERVED DATA` |
| **Views** | `~11,400` | `UNKNOWN` | `OBSERVED DATA` / `UNKNOWN` |
| **Engaged views** | `~4,500` | `517` | `OBSERVED DATA` |
| **Stayed to watch** | `75.2%` | `45.5%` | `OBSERVED DATA` |
| **Swiped away** | `24.8%` | `54.5%` | `OBSERVED DATA` |
| **Average view duration (AVD)** | `33s` | `40s` | `OBSERVED DATA` |
| **Average percentage viewed** | `101%` | `UNKNOWN` | `OBSERVED DATA` / `UNKNOWN` |
| **Likes** | `6` | `6` | `OBSERVED DATA` |
| **Shares** | `0` | `0` | `OBSERVED DATA` |
| **Subscribers gained** | `0` | `UNKNOWN` | `OBSERVED DATA` / `UNKNOWN` |
| **Retention graph** | `AVAILABLE_IN_SCREENSHOT` | `NOT AVAILABLE` | `OBSERVED DATA` / `UNKNOWN` |
| **Exact per-second retention data** | `UNKNOWN` | `UNKNOWN` | `UNKNOWN` |
| **Likes / Engaged views** | `~0.13%` (`6 / ~4,500`) | `~1.16%` (`6 / 517`) | `CALCULATED METRIC` |
| **Chênh lệch Stayed to watch** | `+29.7 điểm %` cao hơn | Tham chiếu thấp hơn | `CALCULATED METRIC` |

---

## 2. Phân loại nhận định chuẩn

### VERIFIED FINDING (Đã xác thực trực tiếp từ dữ liệu)
1. Cả hai tập lịch sử đều có thời lượng quanh `32–34s` và đều đạt `AVD >= Duration` (`33s / 32.23s` và `40s / 33.57s`) trên nhóm người xem ở lại.
2. Tại hai thời điểm chụp snapshot khác nhau (`~69h` vs `~19.5h`), *Bựa Bank* có tỷ lệ `Stayed to watch` cao hơn (`75.2%` so với `45.5%`), nhưng cả hai tập đều ghi nhận `Shares = 0` và `Likes = 6`.
3. Do thiếu `Views`, `Average percentage viewed`, `Retention graph` ở *Thầy Lang Bác Tám* và khác biệt lớn về tuổi snapshot (`69h` vs `19.5h`), **không thể so sánh ngang bằng toàn diện** mọi chỉ số giữa hai tập.

### HYPOTHESIS (Giả thuyết phục vụ thiết kế thử nghiệm P1, P3, P4, P5, P12)
1. **Giả thuyết Hook mở đầu:** Khoảng cách lớn nhất quan sát được nằm ở tỷ lệ `Stayed to watch` (`75.2%` vs `45.5%`), gợi ý rằng tốc độ vào mâu thuẫn ở 1–3 giây đầu là biến số ưu tiên kiểm chứng ở P4/P5.
2. **Giả thuyết Sức hút phần giữa/cuối:** Việc *Thầy Lang Bác Tám* vẫn đạt `AVD 40s` dù `Stayed to watch` chỉ `45.5%` gợi ý rằng nhóm khán giả vượt qua mở đầu vẫn có xu hướng xem trọn và xem lại.
3. **Giả thuyết Tương tác chủ động:** Mức `Likes = 6`, `Shares = 0`, `Subscribers = 0` (ở *Bựa Bank*) cho thấy xem hết/xem lại chưa tự động chuyển hóa thành like/share/subscribe; cần theo dõi riêng ở P12.

### UNKNOWN (Chưa có dữ liệu)
- `Exact per-second retention data` của cả hai tập *(ảnh YouTube Studio của Bựa Bank đã có `Retention graph: AVAILABLE_IN_SCREENSHOT` nhưng không tự suy diễn/tạo số liệu từng giây; Thầy Lang Bác Tám `Retention graph: NOT AVAILABLE`)*.
- Độ tuổi/nhân khẩu học khán giả thực tế (`18–34` vẫn là giả thuyết chưa kiểm chứng).
- Tác động của thời điểm đăng, chủ đề, thumbnail/khung hình mở đầu và hệ thống phân phối của YouTube.

---

## 3. Quy tắc chống lạm dụng dữ liệu (Hard Guardrails)

1. **Không suy diễn nguyên nhân thuật toán phân phối** của YouTube từ hai snapshot này.
2. **Không biến `75.2%` thành tiêu chuẩn bắt buộc** hay KPI khóa cứng cho các tập CLSA.
3. **Không biến *Bựa Bank* thành công thức cố định** (phải tuân thủ 3 lớp Originality & Series Variety trong [../../00-governance/ARCHITECTURE.md](../../00-governance/ARCHITECTURE.md)).
4. **Không gán hai tập lịch sử này thành Pilot CLSA:** Pilot chính thức (`CL-EP-0001`) được sản xuất mới theo đầy đủ quy trình CLSA tại Phase P10.
5. **Phạm vi tham khảo được phép:** `P1` (Creative DNA), `P3` (Story Engine), `P4` (Script Engine) và `P5` (Script QA) được phép tham khảo bộ baseline này như một đầu vào quan sát thực tế, luôn giữ nguyên nhãn phân loại (`OBSERVED DATA` / `HYPOTHESIS` / `UNKNOWN`).
