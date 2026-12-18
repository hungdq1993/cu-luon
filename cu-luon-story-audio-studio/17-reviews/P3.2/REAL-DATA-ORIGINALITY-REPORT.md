# REAL DATA ORIGINALITY & VARIETY REPORT — 60 IDEA CARDS / 1.770 CẶP THẬT (P3.2 — FIX 03)

- **Ngày chạy kiểm định:** `2026-12-18`
- **Công cụ thực thi:** `16-tools/story_engine_checks.py` (`run_real_data_validation()`)
- **Dữ liệu đầu vào:** Toàn bộ `60` Idea Cards thật (`CL-IDEA-0001`..`0030` trong `IDEA_CARDS_30.yaml` + `CL-IDEA-0031`..`0060` trong `IDEA_CARDS_P3_1.yaml`).

---

## 1. Tổng hợp kết quả quét 1.770 cặp ý tưởng thật

| Chỉ số kiểm định dữ liệu thật | Giá trị thực tế | Ý nghĩa |
| :--- | :-: | :--- |
| Tổng số Idea Cards thật | `60` | `60` Permanent ID duy nhất (`schema_errors=0`) |
| Ý tưởng đã xuất bản (`PUBLISHED`) | `0` | Tách biệt hoàn toàn với 2 tập lịch sử tiền CLSA |
| Ý tưởng chưa sản xuất (`UNPRODUCED`) | `60` | Toàn bộ 60 thẻ hiện ở trạng thái phát triển/chờ duyệt |
| Tổng số cặp đã quét (`C(60, 2)`) | `1770` | Đủ `100%` không gian cặp (`60 * 59 / 2 = 1.770`) |
| Cặp bị chặn / cảnh báo nặng (`WARN_OR_REJECT`) | `0` | Không phát hiện trùng `LEVEL_4`/`LEVEL_5`/Reskin |
| Cặp cần biên tập kiểm paraphrase (`EDITORIAL_REVIEW_REQUIRED`) | `0` | Không có cặp trùng đồng thời tình huống + cơ chế |
| Cặp nghi trùng / gần nhau cần lưu ý (`WATCH_NEAR_SIMILAR`) | `23` | Xuất chi tiết ở Mục 2 để biên tập/Producer kiểm soát |
| Cặp chỉ trùng chủ đề (`LEVEL_1_SAME_TOPIC_ALLOWED`) | `22` | **Được phép**, tuyệt đối không tự động loại chỉ vì cùng chủ đề |
| Cặp cùng mã cơ chế (`LEVEL_3_SAME_MECHANISM`) | `203` | Chỉ theo dõi giãn lịch ở Series Variety, không loại |

---

## 2. Danh sách các cặp nghi trùng / gần nhau cần lưu ý và lý do cụ thể

| # | Ý tưởng A | Ý tưởng B | Mức lưu ý | `conflict` / `twist` / `punchline` | Lý do cụ thể |
| :-: | :--- | :--- | :-: | :-: | :--- |
| `1` | `CL-IDEA-0035` (Đội Hình Dép Thẳng Hàng) | `CL-IDEA-0057` (Đừng Xem Điện Thoại Nữa) | `WATCH_NEAR_SIMILAR` | `0.14` / `0.097` / `0.333` | Từ vựng punchline chồng lấp tương đối (Jaccard=0.333); Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-02 (cần giãn lịch phát) |
| `2` | `CL-IDEA-0022` (Chiến Thuật Ăn Buffet) | `CL-IDEA-0035` (Đội Hình Dép Thẳng Hàng) | `WATCH_NEAR_SIMILAR` | `0.096` / `0.061` / `0.286` | Từ vựng punchline chồng lấp tương đối (Jaccard=0.286) |
| `3` | `CL-IDEA-0015` (Hóa Đơn Chín Mươi Tám Nghìn) | `CL-IDEA-0047` (Quay Lưng Đi Chậm) | `WATCH_NEAR_SIMILAR` | `0.05` / `0.0` / `0.25` | Từ vựng punchline chồng lấp tương đối (Jaccard=0.25) |
| `4` | `CL-IDEA-0029` (Thi Nhịn Xem Điện Thoại) | `CL-IDEA-0035` (Đội Hình Dép Thẳng Hàng) | `WATCH_NEAR_SIMILAR` | `0.231` / `0.062` / `0.0` | Tình huống/xung đột gần nhau (conflict Jaccard=0.231) |
| `5` | `CL-IDEA-0017` (Miếng Thịt Gà Cuối Cùng) | `CL-IDEA-0050` (Sáu Đôi Đũa Trên Không) | `WATCH_NEAR_SIMILAR` | `0.204` / `0.033` / `0.042` | Tình huống/xung đột gần nhau (conflict Jaccard=0.204) |
| `6` | `CL-IDEA-0029` (Thi Nhịn Xem Điện Thoại) | `CL-IDEA-0057` (Đừng Xem Điện Thoại Nữa) | `WATCH_NEAR_SIMILAR` | `0.196` / `0.172` / `0.0` | Tình huống/xung đột gần nhau (conflict Jaccard=0.196) |
| `7` | `CL-IDEA-0017` (Miếng Thịt Gà Cuối Cùng) | `CL-IDEA-0031` (Miếng Ngon Gắp Cho Con) | `WATCH_NEAR_SIMILAR` | `0.191` / `0.185` / `0.043` | Tình huống/xung đột gần nhau (conflict Jaccard=0.191); Trùng đạo cụ chính ['đũa'] trong bối cảnh/chủ đề gần nhau |
| `8` | `CL-IDEA-0013` (Công Tắc Tiết Kiệm Điện) | `CL-IDEA-0057` (Đừng Xem Điện Thoại Nữa) | `WATCH_NEAR_SIMILAR` | `0.156` / `0.133` / `0.087` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-02 (cần giãn lịch phát) |
| `9` | `CL-IDEA-0027` (Đoán Giá Chiếc Áo Mới) | `CL-IDEA-0059` (Không Cần Quà Nhưng Hỏi Chỗ Mua) | `WATCH_NEAR_SIMILAR` | `0.145` / `0.094` / `0.067` | Trùng nguyên cặp nhân vật ['CL-CHR-003', 'CL-CHR-006'] + cùng cơ chế CM-09 (cần giãn lịch phát) |
| `10` | `CL-IDEA-0031` (Miếng Ngon Gắp Cho Con) | `CL-IDEA-0057` (Đừng Xem Điện Thoại Nữa) | `WATCH_NEAR_SIMILAR` | `0.109` / `0.065` / `0.143` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-02 (cần giãn lịch phát) |
| `11` | `CL-IDEA-0037` (Tưới Cây Hứng Ké) | `CL-IDEA-0039` (Quét Mãi Một Chiếc Lá) | `WATCH_NEAR_SIMILAR` | `0.13` / `0.143` / `0.103` | Trùng nguyên cặp nhân vật ['CL-CHR-002', 'CL-CHR-004'] + cùng cơ chế CM-09 (cần giãn lịch phát) |
| `12` | `CL-IDEA-0013` (Công Tắc Tiết Kiệm Điện) | `CL-IDEA-0035` (Đội Hình Dép Thẳng Hàng) | `WATCH_NEAR_SIMILAR` | `0.122` / `0.133` / `0.05` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-02 (cần giãn lịch phát) |
| `13` | `CL-IDEA-0020` (Tự Sửa Vòi Nước) | `CL-IDEA-0051` (Phong Bì Quên Ghi Tên) | `WATCH_NEAR_SIMILAR` | `0.132` / `0.071` / `0.043` | Trùng nguyên cặp nhân vật ['CL-CHR-002', 'CL-CHR-003', 'CL-CHR-004'] + cùng cơ chế CM-04 (cần giãn lịch phát) |
| `14` | `CL-IDEA-0043` (Chuyên Gia Dạy Vợ Đầu Ngõ) | `CL-IDEA-0051` (Phong Bì Quên Ghi Tên) | `WATCH_NEAR_SIMILAR` | `0.091` / `0.097` / `0.125` | Trùng nguyên cặp nhân vật ['CL-CHR-002', 'CL-CHR-003', 'CL-CHR-004'] + cùng cơ chế CM-04 (cần giãn lịch phát) |
| `15` | `CL-IDEA-0006` (Hai Nghìn Tiền Pin) | `CL-IDEA-0019` (Gói Nhỏ Nhất Bao Nhiêu) | `WATCH_NEAR_SIMILAR` | `0.08` / `0.029` / `0.12` | Trùng đạo cụ chính ['điện thoại'] trong bối cảnh/chủ đề gần nhau |
| `16` | `CL-IDEA-0020` (Tự Sửa Vòi Nước) | `CL-IDEA-0043` (Chuyên Gia Dạy Vợ Đầu Ngõ) | `WATCH_NEAR_SIMILAR` | `0.12` / `0.103` / `0.0` | Trùng nguyên cặp nhân vật ['CL-CHR-002', 'CL-CHR-003', 'CL-CHR-004'] + cùng cơ chế CM-04 (cần giãn lịch phát) |
| `17` | `CL-IDEA-0010` (Tờ Giấy Nợ Trong Sách) | `CL-IDEA-0041` (Mật Thư Hai Mươi Nghìn) | `WATCH_NEAR_SIMILAR` | `0.115` / `0.103` / `0.08` | Trùng đạo cụ chính ['tờ 20k'] trong bối cảnh/chủ đề gần nhau |
| `18` | `CL-IDEA-0013` (Công Tắc Tiết Kiệm Điện) | `CL-IDEA-0031` (Miếng Ngon Gắp Cho Con) | `WATCH_NEAR_SIMILAR` | `0.114` / `0.1` / `0.042` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-02 (cần giãn lịch phát) |
| `19` | `CL-IDEA-0008` (Bàn Cờ Tự Vẽ) | `CL-IDEA-0054` (Quỹ Lớp Chuyển Khoản) | `WATCH_NEAR_SIMILAR` | `0.105` / `0.086` / `0.032` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-003'] + cùng cơ chế CM-01 (cần giãn lịch phát) |
| `20` | `CL-IDEA-0005` (Rút Tiền Lẻ Cho Dày) | `CL-IDEA-0030` (Hỏi Lãi Suất Một Tỷ) | `WATCH_NEAR_SIMILAR` | `0.1` / `0.091` / `0.067` | Trùng đạo cụ chính ['quầy ngân hàng'] trong bối cảnh/chủ đề gần nhau |
| `21` | `CL-IDEA-0003` (Gói Hàng Trả Hộ) | `CL-IDEA-0037` (Tưới Cây Hứng Ké) | `WATCH_NEAR_SIMILAR` | `0.098` / `0.098` / `0.059` | Trùng đạo cụ chính ['chậu lan'] trong bối cảnh/chủ đề gần nhau |
| `22` | `CL-IDEA-0004` (Ổ Cắm Hai Lỗ) | `CL-IDEA-0029` (Thi Nhịn Xem Điện Thoại) | `WATCH_NEAR_SIMILAR` | `0.094` / `0.065` / `0.037` | Trùng nguyên cặp nhân vật ['CL-CHR-001', 'CL-CHR-002', 'CL-CHR-003'] + cùng cơ chế CM-07 (cần giãn lịch phát) |
| `23` | `CL-IDEA-0011` (Hai Nghìn Tiền Rau) | `CL-IDEA-0038` (Bốn Lần Thôi Chị Về Đây) | `WATCH_NEAR_SIMILAR` | `0.074` / `0.0` / `0.038` | Trùng nguyên cặp nhân vật ['CL-CHR-003', 'CL-CHR-006'] + cùng cơ chế CM-10 (cần giãn lịch phát) |

---

## 3. Kiểm tra Series Variety trên dữ liệu thật (phân biệt chưa sản xuất vs đã xuất bản)
- **Nhóm đã xuất bản (`PUBLISHED`):** `0` tập CLSA -> chưa có chuỗi lặp phát hành thực tế; ngưỡng cửa sổ 5/10/30 sẽ áp dụng khi có lịch phát sóng thật ở P10–P12.
- **Nhóm Top 5 V2 đề xuất (`CL-IDEA-0031`, `CL-IDEA-0037`, `CL-IDEA-0041`, `CL-IDEA-0045`, `CL-IDEA-0003`):**
  - Cảnh báo tự động: `Không có cảnh báo`.
  - Thống kê: `unique_mechanisms=3`, `financial_count=3/5`, `without_cu_luon=3/5`.
- **Nhóm 5 ứng viên Producer quan tâm (`CL-IDEA-0033`, `CL-IDEA-0039`, `CL-IDEA-0031`, `CL-IDEA-0037`, `CL-IDEA-0041` — chưa phê duyệt):**
  - Cảnh báo tự động: `WARN_PAIR_AND_MECHANISM_REPEAT (CL-CHR-002+CL-CHR-004 + CM-09: 2/5)`.
  - Thống kê: `unique_mechanisms=3`, `financial_count=1/5`, `without_cu_luon=2/5`.
  - **Khuyến nghị điều phối:** Cả `CL-IDEA-0037` và `CL-IDEA-0039` đều dùng cặp `Bố Lé – Bác Tám` + cơ chế `CM-09`; nếu Producer duyệt cả hai, nên xếp phát cách nhau tối thiểu 2–3 tập.
