# SERIES VARIETY REPORT — BÁO CÁO ĐA DẠNG HÓA SERIES (SINH TỰ ĐỘNG TỪ SSOT, P3.2)

- **Nguồn chi tiết (SSOT):** Sinh tự động bởi `16-tools/generate_p3_reports.py` từ YAML gốc `IDEA_CARDS_30.yaml` + `IDEA_CARDS_P3_1.yaml` và `16-tools/story_engine_checks.py`.
- **Phân tách dữ liệu thật vs mô phỏng:**
  - Kho ý tưởng thật CLSA: **`60`** ý tưởng (`PUBLISHED = 0`, `UNPRODUCED = 60`).
  - Kiểm thử quy tắc cửa sổ (`T05`–`T07`, `T13`–`T16`) chạy trên `SIMULATED_TEST_DATA`, tách biệt hoàn toàn khỏi kho ý tưởng thật.

## 1. Phân bố đa dạng trên Top 5 V2 đề xuất (SSOT)

| Idea ID | Tiêu đề (SSOT) | Nhân vật | Bối cảnh | `CM-ID` | `winner_character` | `loser_character` | `punchline_owner` | Tài chính |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- | :-: |
| `CL-IDEA-0031` | Miếng Ngon Gắp Cho Con | Bố Lé, Cu Lươn, Mẹ Lé | Phòng khách | `CM-02` | Cu Lươn (`CL-CHR-001`) | Bố Lé (`CL-CHR-002`) | Cu Lươn (`CL-CHR-001`) | Không |
| `CL-IDEA-0037` | Tưới Cây Hứng Ké | Bố Lé, Bác Tám | Sân và cổng | `CM-09` | Bác Tám (`CL-CHR-004`) | Bố Lé (`CL-CHR-002`) | Bác Tám (`CL-CHR-004`) | Không |
| `CL-IDEA-0041` | Mật Thư Hai Mươi Nghìn | Ông Nội, Cu Lươn, Mẹ Lé | Phòng khách | `CM-03` | `null` | `null` | Mẹ Lé (`CL-CHR-003`) | Có |
| `CL-IDEA-0045` | Cần Câu Một Trăm Nghìn | Bố Lé, Mẹ Lé, Bác Tám | Phòng khách | `CM-02` | Bác Tám (`CL-CHR-004`) | Bố Lé (`CL-CHR-002`) | Mẹ Lé (`CL-CHR-003`) | Có |
| `CL-IDEA-0003` | Gói Hàng Trả Hộ | Bà Hàng Xóm, Bố Lé | Sân và cổng | `CM-03` | `null` | `null` | Bà Hàng Xóm (`CL-CHR-006`) | Có |

- **Phủ nhân vật:** `6/7` nhân vật lõi; không có Cu Lươn: `3/5`.
- **Cơ chế hài (`CM-ID`):** `3` mã khác nhau (`CM-02`, `CM-03`, `CM-09`).
- **Tài chính (`FINANCIAL_TAXONOMY`):** `3/5`.
- **Bối cảnh:** Phòng khách (`3`), Sân và cổng (`2`).
- **Cảnh báo tự động từ `check_series_variety_window()`:** `Không có cảnh báo`.

## 2. Phân bố đa dạng trên 5 ứng viên Producer quan tâm (FIX 05 — Chưa phê duyệt)

| Idea ID | Tiêu đề (SSOT) | Nhân vật | Bối cảnh | `CM-ID` | `winner_character` | `loser_character` | `punchline_owner` | Tài chính |
| :-: | :--- | :--- | :--- | :-: | :--- | :--- | :--- | :-: |
| `CL-IDEA-0033` | Chuyên Gia Thời Sự Mất Canh | Bố Lé, Ông Nội, Cu Lươn | Phòng khách | `CM-09` | Ông Nội (`CL-CHR-005`), Cu Lươn (`CL-CHR-001`) | Bố Lé (`CL-CHR-002`) | Ông Nội (`CL-CHR-005`) | Không |
| `CL-IDEA-0039` | Quét Mãi Một Chiếc Lá | Bố Lé, Bác Tám | Đầu ngõ | `CM-09` | Bác Tám (`CL-CHR-004`) | `null` | Bác Tám (`CL-CHR-004`) | Không |
| `CL-IDEA-0031` | Miếng Ngon Gắp Cho Con | Bố Lé, Cu Lươn, Mẹ Lé | Phòng khách | `CM-02` | Cu Lươn (`CL-CHR-001`) | Bố Lé (`CL-CHR-002`) | Cu Lươn (`CL-CHR-001`) | Không |
| `CL-IDEA-0037` | Tưới Cây Hứng Ké | Bố Lé, Bác Tám | Sân và cổng | `CM-09` | Bác Tám (`CL-CHR-004`) | Bố Lé (`CL-CHR-002`) | Bác Tám (`CL-CHR-004`) | Không |
| `CL-IDEA-0041` | Mật Thư Hai Mươi Nghìn | Ông Nội, Cu Lươn, Mẹ Lé | Phòng khách | `CM-03` | `null` | `null` | Mẹ Lé (`CL-CHR-003`) | Có |

- **Phủ nhân vật:** `5/7` nhân vật lõi; không có Cu Lươn: `2/5`.
- **Cơ chế hài (`CM-ID`):** `3` mã khác nhau (`CM-02`, `CM-03`, `CM-09`).
- **Tài chính (`FINANCIAL_TAXONOMY`):** `1/5`.
- **Bối cảnh:** Phòng khách (`3`), Đầu ngõ (`1`), Sân và cổng (`1`).
- **Cảnh báo tự động từ `check_series_variety_window()`:** `WARN_PAIR_AND_MECHANISM_REPEAT (CL-CHR-002+CL-CHR-004 + CM-09: 2/5)`.

## 3. Phân bố tổng thể kho 60 ý tưởng chưa sản xuất (`UNPRODUCED = 60`, `PUBLISHED = 0`)
- **Bối cảnh duy nhất:** `11` | **Mã `CM-ID` duy nhất:** `11` | **Chủ đề duy nhất:** `43`.
- **Tỷ lệ tài chính (`FINANCIAL_TAXONOMY`):** `34/60` (`56.7%`).
- **Tỷ lệ không có Cu Lươn:** `34/60` (`56.7%`).
- **Lưu ý xếp lịch sản xuất:** Trong nhóm 5 ứng viên Producer quan tâm, `CL-IDEA-0037` (*Tưới Cây Hứng Ké*) và `CL-IDEA-0039` (*Quét Mãi Một Chiếc Lá*) cùng cặp `Bố Lé – Bác Tám` và cùng cơ chế `CM-09` (`WARN_PAIR_AND_MECHANISM_REPEAT`), nên nếu được Producer duyệt sản xuất cần xếp cách nhau ít nhất 2–3 tập.

## 4. Trạng thái 12 chiều theo dõi (`AUTOMATED_CHECK` vs `EDITORIAL_CHECK`)
- `11` chiều cấu trúc chạy `AUTOMATED_CHECK` trong `16-tools/story_engine_checks.py`; riêng chiều `hook` giữ `EDITORIAL_CHECK` (đánh giá bởi người biên tập).
- Xem chi tiết kết quả 30 targeted/regression tests tại [STORY-ENGINE-REGRESSION-REPORT.md](STORY-ENGINE-REGRESSION-REPORT.md) và [../P3.2/EXECUTABLE-TEST-RESULTS.md](../P3.2/EXECUTABLE-TEST-RESULTS.md).
