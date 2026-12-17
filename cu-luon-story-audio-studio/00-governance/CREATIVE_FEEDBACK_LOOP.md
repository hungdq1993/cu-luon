# CREATIVE FEEDBACK LOOP — VÒNG PHẢN HỒI CẢI TIẾN SÁNG TẠO & ÂM THANH

- **Document Version:** `1.0`
- **Owner Phase:** `P0.1` *(kiến trúc quản trị — vận hành thực tế từ P12 và tham chiếu baseline lịch sử từ P1/P3/P4/P5)*
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION`

---

## 1. Mục đích

Thiết lập vòng phản hồi có kiểm soát từ dữ liệu khán giả thực tế (và dữ liệu lịch sử tại [../12-analytics/historical-baseline/BASELINE-COMPARISON.md](../12-analytics/historical-baseline/BASELINE-COMPARISON.md)) quay ngược lại toàn bộ chuỗi phát triển nội dung và sản xuất âm thanh, giúp hệ thống tiến hóa dựa trên bằng chứng mà **không phá vỡ các tài sản đã khóa (`LOCKED`)**.

---

## 2. Luồng phản hồi chuẩn xuyên suốt 9 điểm chạm

```text
P12 Analytics (Dữ liệu khán giả thực tế)
  -> P1 Creative DNA (Bản sắc kênh, phong cách hài, giới hạn ngôn ngữ)
  -> P3 Story Engine (Nghiên cứu chủ đề, ý tưởng, Originality & Series Variety)
  -> P4 Script Engine (Cấu trúc Hook, escalation, ping-pong, twist, ending)
  -> P5 Script QA (Tiêu chuẩn kiểm định SC-G0..SC-G5)
  -> P6 Voice Studio (Casting, voice profile, diễn xuất giọng, phát âm)
  -> P7 Music Studio (Nhạc nhận diện, motif, điểm hard-cut)
  -> P8 SFX Studio (Hiệu ứng hài, foley, mật độ sử dụng)
  -> P9 Audio Mastering (Timing, mixing, mastering, chuẩn handoff)
```

### Bảng vai trò từng điểm chạm trong vòng phản hồi
| Điểm chạm | Tín hiệu đầu vào từ `P12 Analytics` | Loại điều chỉnh có thể đề xuất |
| :--- | :--- | :--- |
| **`P1 Creative DNA`** | Xu hướng tiếp nhận định vị, độ dài, ranh giới hài | Tinh chỉnh nguyên tắc sáng tạo qua Change Request |
| **`P3 Story Engine`** | Mức độ đa dạng chủ đề, mô-típ lặp, phản hồi tuyến nội dung | Điều chỉnh phân bố Series Variety, ưu tiên nhóm chủ đề thử nghiệm |
| **`P4 Script Engine`** | Dữ liệu `Stayed to watch` (Hook 0–3s), `AVD`, rewatch | Thử nghiệm cấu trúc Hook, tốc độ vào mâu thuẫn, biến thể Twist/Ending |
| **`P5 Script QA`** | Lỗi thực tế lọt qua kiểm duyệt kịch bản | Bổ sung tiêu chí kiểm tra thực chứng vào `SC-G0`..`SC-G5` |
| **`P6 Voice Studio`** | Phản hồi khán giả về độ rõ/độ gắt/độ tự nhiên của giọng | Cập nhật chỉ đạo diễn xuất, từ điển phát âm hoặc tạo phiên bản voice mới |
| **`P7 Music Studio`** | Hiệu quả cắt nhịp cảm xúc và nhận diện âm nhạc | Điều chỉnh danh mục motif, điểm hard-cut |
| **`P8 SFX Studio`** | Phản hồi về độ sắc/nhiễu của SFX | Điều chỉnh quy tắc mật độ và lựa chọn SFX |
| **`P9 Audio Mastering`** | Chất lượng nghe trên điện thoại, độ cân bằng thoại/BGM/SFX | Tinh chỉnh preset mixing/mastering và hợp đồng bàn giao |

---

## 3. Cấu trúc bắt buộc cho mọi thay đổi dựa trên dữ liệu (8 trường)

Mỗi đề xuất cải tiến xuất phát từ dữ liệu phân tích **bắt buộc** lưu đầy đủ 8 trường sau (trong `12-analytics/insights/` và gắn vào phiếu Change Request khi chạm tài sản `LOCKED`):

| Trường | Nội dung bắt buộc |
| :--- | :--- |
| **1. `Observation`** | Hiện tượng quan sát được trực tiếp từ dữ liệu thật (`OBSERVED DATA`), nêu rõ mẫu và mốc thời gian chụp snapshot. |
| **2. `Evidence`** | Dẫn chiếu trực tiếp file nguồn dữ liệu, chỉ số định lượng và nhãn nhận thức (`OBSERVED DATA` / `CALCULATED METRIC` / `UNKNOWN`). |
| **3. `Hypothesis`** | Giả thuyết có thể kiểm chứng (`HYPOTHESIS`), tuyệt đối không suy diễn cơ chế thuật toán phân phối không có bằng chứng. |
| **4. `Proposed change`** | Thay đổi cụ thể dự kiến áp dụng và danh sách module/Phase chịu tác động (`P1`, `P3`..`P9`). |
| **5. `Experiment`** | Thiết kế thử nghiệm kiểm chứng (phạm vi tập thử, biến số thay đổi, điều kiện đối chiếu, không khóa cứng công thức duy nhất). |
| **6. `Result`** | Kết quả thực tế thu được sau thử nghiệm (chỉ ghi số liệu thật, không giả lập). |
| **7. `Decision`** | Quyết định cuối cùng của Executive Producer (`ADOPT` / `ITERATE` / `REJECT` / `DEFER`) kèm bằng chứng phê duyệt. |
| **8. `Version history`** | Liên kết phiên bản trước và phiên bản mới theo [NAMING_VERSIONING.md](NAMING_VERSIONING.md). |

---

## 4. Ràng buộc quản trị bắt buộc

1. **Không tự sửa Creative DNA đã `LOCKED` (hoặc bất kỳ tài sản `LOCKED` nào khác) khi chưa có phê duyệt của Executive Producer:** Mọi thay đổi tài sản `LOCKED` bắt buộc đi qua đủ 6 bước tại [CHANGE_POLICY.md](CHANGE_POLICY.md) và dùng biểu mẫu [../15-templates/CHANGE_REQUEST_TEMPLATE.md](../15-templates/CHANGE_REQUEST_TEMPLATE.md).
2. **Không hồi tố tự động lên các tập đã hoàn thành (`09-episodes/completed/`):** Phiên bản quy chuẩn mới chỉ áp dụng cho tập mới trừ khi có quyết định mở lại tập cụ thể.
3. **Không biến dữ liệu lịch sử (`12-analytics/historical-baseline/`) thành luật cứng:** Dữ liệu lịch sử (`N = 2` tập tiền-CLSA) chỉ là đầu vào tham khảo cho `P1`, `P3`, `P4`, `P5`, không thay thế quy trình thử nghiệm Pilot P10 và dữ liệu thực tế P12.
