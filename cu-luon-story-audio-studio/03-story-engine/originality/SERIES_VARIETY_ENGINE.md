# SERIES VARIETY ENGINE — KIỂM SOÁT ĐA DẠNG HÓA 3 CỬA SỔ & 12 CHIỀU (CẬP NHẬT P3.1)

- **Phiên bản:** `v1.1` (`PROPOSED` / `WAITING_APPROVAL`)
- **Lưu ý quản trị:** Toàn bộ ngưỡng cảnh báo là **đề xuất biên tập nội bộ**, không phải quy luật thuật toán YouTube. Dữ liệu kiểm thử mang nhãn **`SIMULATED_TEST_DATA`** và tách biệt hoàn toàn với lịch sử Analytics thật.

---

## 1. Khắc phục kỹ thuật P3.1
1. **Hỗ trợ đầy đủ `null`, `string` và `list` (Membership Check):** `winner_character`, `loser_character`, `punchline_owner` được kiểm tra theo tập hợp (`as_char_set()`), đảm bảo phát hiện đúng chuỗi thua/chốt câu của một nhân vật ngay cả khi tập đó có nhiều người cùng thua/cùng chốt (`T13`, `T14`, `T15`).
2. **Taxonomy tài chính chuẩn (`FINANCIAL_TAXONOMY`):** Không còn phụ thuộc duy nhất vào chuỗi `"tiền"`. Tự động nhận diện các chủ đề/tình huống tài chính gồm `COD`, `lãi suất`, `khuyến mãi`, `hoàn tiền`, `mặc cả`, `giảm giá`, `hóa đơn`, `quỹ đen`, `quỹ lớp`, `số dư`, `chuyển khoản`, `tích điểm`, `freeship`, `bảng giá`, `nợ`, `mua bán`, `mua sắm`, `phong bì`... kết hợp cờ `financial_domain` (`T16`).
3. **Phân biệt minh bạch 12 chiều kiểm soát (không báo PASS giả cho phần chưa tự động hóa):**

| # | Chiều theo dõi | Trạng thái triển khai tại P3.1 | Ghi chú kỹ thuật |
| :-: | :--- | :---: | :--- |
| 1 | Nhân vật chính (`character_ids`) | `AUTOMATED_CHECK` | Đếm tần suất & membership trong `story_engine_checks.py` |
| 2 | Cặp nhân vật (`character_dynamic`) | `AUTOMATED_CHECK` | Theo dõi phân bố cặp tương tác |
| 3 | Người thắng (`winner_character`) | `AUTOMATED_CHECK` | Hỗ trợ `null` / `str` / `list` |
| 4 | Người thua (`loser_character`) | `AUTOMATED_CHECK` | Hỗ trợ `null` / `str` / `list` (`T13`) |
| 5 | Người chốt câu (`punchline_owner`) | `AUTOMATED_CHECK` | Hỗ trợ `null` / `str` / `list` (`T14`, `T15`) |
| 6 | Chủ đề (`topic` + `FINANCIAL_TAXONOMY`) | `AUTOMATED_CHECK` | Nhận diện tài chính không phụ thuộc chữ `"tiền"` (`T16`) |
| 7 | Bối cảnh (`location`) | `AUTOMATED_CHECK` | Đếm phân bố bối cảnh trên cửa sổ 5/10/30 |
| 8 | Loại mâu thuẫn (`conflict_type`) | `AUTOMATED_CHECK` | Theo dõi trùng lặp loại xung đột |
| 9 | Cơ chế hài (`comedy_mechanism` / `CM-ID`) | `AUTOMATED_CHECK` | Chuẩn hóa `CM-\d{2}` (`T22`) |
| 10 | Kiểu kết thúc (`ending_type`) | `AUTOMATED_CHECK` | Theo dõi đa dạng kết thúc |
| 11 | Đạo cụ chính (`required_props`) | `AUTOMATED_CHECK` | Cảnh báo lặp vai trò đạo cụ (`SHARED_PROP_ROLE_WATCH`) |
| 12 | Kiểu Hook (`hook`) | `EDITORIAL_CHECK` | Đánh giá sắc thái mở đầu do biên tập thực hiện (chưa tự động hóa ngữ nghĩa; `NOT_IMPLEMENTED` cho semantic hook classification) |

---

## 2. Kết quả kiểm thử trên `SIMULATED_TEST_DATA`
Toàn bộ `T05`–`T07`, `T10`–`T16` đều chạy thật qua `python3 16-tools/story_engine_checks.py` và đạt `PASS` — chi tiết xem [TARGETED_TESTS_RESULTS.md](TARGETED_TESTS_RESULTS.md) và [../../17-reviews/P3/STORY-ENGINE-REGRESSION-REPORT.md](../../17-reviews/P3/STORY-ENGINE-REGRESSION-REPORT.md).
