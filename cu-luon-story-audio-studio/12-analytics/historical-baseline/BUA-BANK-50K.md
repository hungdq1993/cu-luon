# HISTORICAL BASELINE — BỰA BANK (50K)

- **Nguồn dữ liệu:** YouTube Studio snapshot do Executive Producer cung cấp ngày `2026-12-17`
- **Phân loại tài sản:** Dữ liệu lịch sử tiền-CLSA *(KHÔNG phải Pilot CLSA; Pilot `CL-EP-0001` thuộc Phase P10)*
- **Phạm vi sử dụng:** Được phép dùng làm nguồn tham khảo có kiểm soát cho `P1`, `P3`, `P4`, `P5` (xem [BASELINE-COMPARISON.md](BASELINE-COMPARISON.md))

---

## 1. OBSERVED DATA (Dữ liệu quan sát trực tiếp từ YouTube Studio)

| Chỉ số | Giá trị quan sát | Phân loại |
| :--- | :--- | :---: |
| **Duration** | `32.23s` | `OBSERVED DATA` |
| **Views** | `approximately 11,400` | `OBSERVED DATA` |
| **Engaged views** | `approximately 4,500` | `OBSERVED DATA` |
| **Stayed to watch** | `75.2%` | `OBSERVED DATA` |
| **Swiped away** | `24.8%` | `OBSERVED DATA` |
| **Average view duration (AVD)** | `33s` | `OBSERVED DATA` |
| **Average percentage viewed** | `101%` | `OBSERVED DATA` |
| **Likes** | `6` | `OBSERVED DATA` |
| **Shares** | `0` | `OBSERVED DATA` |
| **Subscribers gained** | `0` | `OBSERVED DATA` |
| **Retention graph** | `AVAILABLE_IN_SCREENSHOT` | `OBSERVED DATA` |
| **Exact per-second retention data** | `UNKNOWN` | `UNKNOWN` |
| **Snapshot age** | `approximately 69 hours` | `OBSERVED DATA` |

---

## 2. CALCULATED METRIC (Chỉ số tính toán thuần số học từ dữ liệu quan sát)

| Chỉ số phái sinh | Công thức / Giá trị ước tính | Phân loại | Lưu ý |
| :--- | :--- | :---: | :--- |
| **Engaged Views / Views** | `~4,500 / ~11,400 ≈ 39.5%` | `CALCULATED METRIC` | Tính từ hai số xấp xỉ (`approximately`) nên chỉ mang tính ước lượng. |
| **Likes / Engaged Views** | `6 / ~4,500 ≈ 0.13%` | `CALCULATED METRIC` | Tỷ lệ tương tác nhấn thích trên lượt xem có tương tác. |
| **AVD / Duration (tỷ lệ thô)** | `33s / 32.23s ≈ 102.4%` | `CALCULATED METRIC` | Khớp hướng với số làm tròn `101%` do YouTube Studio báo cáo. |

---

## 3. VERIFIED FINDING (Kết luận xác thực trực tiếp từ snapshot)

- `[VERIFIED FINDING]` Tại mốc `~69 giờ` sau đăng, phần lớn người xem không lướt qua ngay (`75.2%` Stayed to watch so với `24.8%` Swiped away) và thời lượng xem trung bình đạt `33s` (`101%` trên thời lượng `32.23s`).
- `[VERIFIED FINDING]` Dù đạt `~4,500` engaged views và `101%` thời lượng xem trung bình, các hành động tương tác chủ động vẫn ở mức rất thấp trong snapshot này (`6` Likes, `0` Shares, `0` Subscribers gained).

---

## 4. HYPOTHESIS (Giả thuyết chờ kiểm chứng — KHÔNG phải kết luận nhân quả)

- `[HYPOTHESIS]` Nhịp mở đầu vào thẳng mâu thuẫn có thể tương quan với tỷ lệ `Stayed to watch` cao trong tập này, cần kiểm chứng qua nhiều tập thử nghiệm ở P10–P12 thay vì mặc định làm công thức cố định.
- `[HYPOTHESIS]` Khoảng cách giữa độ giữ chân (`101%`) và hành động tương tác (`6` likes, `0` shares, `0` subs) gợi mở nhu cầu thử nghiệm các điểm chạm tạo thảo luận/comment bait tự nhiên ở các Phase sau mà không phá nhịp hài.

---

## 5. UNKNOWN (Dữ liệu chưa có — KHÔNG tự suy diễn)

- `[UNKNOWN]` `Exact per-second retention data`: ảnh YouTube Studio đã có biểu đồ retention (`Retention graph: AVAILABLE_IN_SCREENSHOT`), nhưng chưa trích xuất dữ liệu số chính xác theo từng giây *(không tự tạo số liệu từng giây)*.
- `[UNKNOWN]` Nguồn lưu lượng truy cập (Shorts Feed vs Search vs Browse).
- `[UNKNOWN]` Phân bố nhân khẩu học thực tế (chưa kiểm chứng giả thuyết nhóm tuổi `18–34`).
- `[UNKNOWN]` Lý do thuật toán phân phối của YouTube ở mốc `~69 giờ` *(nghiêm cấm suy diễn thuật toán)*.
