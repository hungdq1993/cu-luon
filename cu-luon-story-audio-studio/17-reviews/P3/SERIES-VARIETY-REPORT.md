# SERIES VARIETY REPORT — BÁO CÁO ĐA DẠNG HÓA SERIES (P3.1)

- **Nguồn chi tiết (SSOT):** [../../03-story-engine/originality/SERIES_VARIETY_ENGINE.md](../../03-story-engine/originality/SERIES_VARIETY_ENGINE.md) và [STORY-ENGINE-REGRESSION-REPORT.md](STORY-ENGINE-REGRESSION-REPORT.md).
- **Minh bạch:** Mọi ngưỡng cảnh báo là **đề xuất biên tập nội bộ**, không phải quy luật YouTube; kiểm thử cửa sổ 5/10/30 chạy trên dữ liệu mô phỏng gắn nhãn **`SIMULATED_TEST_DATA`**, không trộn vào lịch sử thật.

## 1. Phân bố đa dạng trên Top 5 V2 đề xuất sang P4
| Chiều theo dõi | Phân bố trên Top 5 V2 (`0031`, `0037`, `0045`, `0041`, `0003 v1.1`) | Loại kiểm định | Đánh giá |
| :--- | :--- | :---: | :---: |
| **Nhân vật tham gia** | Phủ **6/7 nhân vật lõi** (`001`..`006`); `2/5` tập **không có Cu Lươn** (`0037`, `0045`) | `AUTOMATED_CHECK` | Cân bằng tốt |
| **Người thắng (`winner_character`)** | `CL-CHR-003` (`0031`), `CL-CHR-002` (`0037`, `0003 v1.1`), `CL-CHR-005` (`0045`), `CL-CHR-001` (`0041`) | `AUTOMATED_CHECK` | 4 nhân vật thắng khác nhau |
| **Người thua (`loser_character`)** | `CL-CHR-002` (`0031`), `CL-CHR-004` (`0037`), `CL-CHR-002` (`0045`), `CL-CHR-005` (`0041`), `null` (`0003 v1.1`) | `AUTOMATED_CHECK` | Không có chuỗi thua liên tiếp |
| **Người chốt câu (`punchline_owner`)** | `003`, `002`, `005`, `001`, `006` (5 nhân vật khác nhau hoàn toàn) | `AUTOMATED_CHECK` | 0 trùng lặp |
| **Phân loại tài chính (`FINANCIAL_TAXONOMY`)** | `2/5` phi tài chính (`0031` bữa cơm, `0037` tưới cây), `3/5` có yếu tố mua bán/quà/tiền lẻ (`0045`, `0041`, `0003 v1.1` = `60%`, không vượt ngưỡng `> 60%`) | `AUTOMATED_CHECK` | Trong ngưỡng biên tập |
| **Cơ chế hài (`CM-ID` chuẩn hóa)** | `CM-04`, `CM-09`, `CM-02`, `CM-06`, `CM-03` (5 mã `CM-ID` khác nhau) | `AUTOMATED_CHECK` | 0 trùng lặp |
| **Bối cảnh** | `Bàn ăn gia đình`, `Sân và cổng`, `Phòng khách`, `Phòng khách`, `Sân và cổng` | `AUTOMATED_CHECK` | Đều ưu tiên bối cảnh sẵn có |
| **Mức tình người / cảm xúc / nhịp thoại** | Có đủ hài bữa cơm (`0031`), hài hình thể tỉnh bơ (`0037`), sĩ diện đồ chơi (`0045`), ông cháu (`0041`), tình hàng xóm ấm áp (`0003 v1.1`) | `EDITORIAL_CHECK` | Đủ đa dạng sắc thái |

## 2. Phân tách 12 chiều theo dõi (`AUTOMATED_CHECK` vs `EDITORIAL_CHECK`)
- **8 chiều `AUTOMATED_CHECK`** (đã có logic thực thi trong `16-tools/story_engine_checks.py`): `character_ids`, `winner_character`, `loser_character` (membership check cho cả string và list), `punchline_owner` (membership check), `financial_domain` (theo `FINANCIAL_TAXONOMY`), `comedy_mechanism_id` (chuẩn hóa `CM-XX`), `location`, `twist_type` (bỏ qua `null`).
- **4 chiều `EDITORIAL_CHECK`** (do người biên tập đánh giá, không tự động hóa giả): sắc thái cảm xúc/tình người, chiều sâu quan sát sinh hoạt, nhịp thoại/độ dài dự kiến, mức độ phụ thuộc hình ảnh vs thoại.

## 3. Kết quả kiểm thử bổ sung P3.1 (`SIMULATED_TEST_DATA`, `T01`–`T24`)
- **Membership check trên danh sách nhiều nhân vật:** `T13` (`loser_character` dạng list chứa Bố Lé 5 tập liên tiếp), `T14` (`punchline_owner` dạng list chứa Cu Lươn 10 tập liên tiếp), `T15` (`punchline_owner` dạng list chứa Mẹ Lé 4/5 tập) -> **3/3 PASS**.
- **Nhận diện tài chính mở rộng (`FINANCIAL_TAXONOMY`):** `T16` (5 tập COD, lãi suất, khuyến mãi, hoàn tiền, mặc cả dù không chứa chữ `"tiền"` trong `topic`) -> bắt đúng `WARN_FINANCIAL_TOPIC_OVERUSE (5/5)` -> **PASS**.
- **Phân tầng Internal & External Originality:** `T17`–`T24` (`LEVEL_2`, `LEVEL_3`, `EDITORIAL_REVIEW_REQUIRED`, `R0`/`R1`/`METADATA_ONLY`, `CM-ID`, `twist=None`) -> **8/8 PASS**.
- **Tổng hợp:** **24/24 targeted tests (`T01`–`T24`) PASS** (`exit code 0`).
