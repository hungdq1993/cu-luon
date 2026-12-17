# ORIGINALITY ENGINE — KIỂM ĐỊNH INTERNAL (60 PREMISE) & EXTERNAL (TOP 10 V2)

- **Phiên bản:** `v1.1` (cập nhật theo `CLSA-P3.1`, trạng thái `PROPOSED` / `WAITING_APPROVAL`)
- **Bằng chứng External Originality P3.1:** [../../17-reviews/P3/ORIGINALITY-EVIDENCE-RECHECK.md](../../17-reviews/P3/ORIGINALITY-EVIDENCE-RECHECK.md)
- **Kết quả kiểm thử 24 test (`T01`–`T24`):** [TARGETED_TESTS_RESULTS.md](TARGETED_TESTS_RESULTS.md)
- **Nguyên tắc cứng:**
  1. Không đánh đồng *cùng chủ đề* (`LEVEL_1`) với *sao chép*.
  2. Không tuyên bố nguyên bản tuyệt đối và không dùng kết quả `R0` (video không liên quan) hoặc `METADATA_ONLY` để kết luận `LOW_RISK` hay xác nhận cốt truyện khác hoàn toàn.
  3. Mọi câu chốt trùng nghĩa nhưng khác từ vựng đều nằm ngoài giới hạn Jaccard token -> bắt buộc đẩy sang `EDITORIAL_REVIEW_REQUIRED` để người biên tập đọc duyệt.

---

## 1. Internal Originality — Phân tầng 5 cấp, Chuẩn hóa `CM-ID` & Giới hạn Jaccard

### 1.1. 5 cấp độ tương đồng (đồng bộ `00-governance/ARCHITECTURE.md` & `16-tools/story_engine_checks.py`)
1. **Cấp 1 (`LEVEL_1_SAME_TOPIC_ALLOWED`):** Cùng chủ đề lớn -> **ALLOW**, không coi là sao chép.
2. **Cấp 2 (`LEVEL_2_SAME_SITUATION`):** Cùng tình huống gốc (`situation_key` hoặc chồng từ khóa xung đột cao) nhưng khác cơ chế và kết -> **ALLOW kèm cờ `LEVEL_2_SAME_SITUATION`** để biên tập đánh giá góc nhìn có đủ mới không (`T18`).
3. **Cấp 3 (`LEVEL_3_SAME_MECHANISM`):** Cùng mã cơ chế hài (`CM-01`..`CM-14` đã chuẩn hóa bằng `extract_cm_id()`, không phụ thuộc mô tả văn bản dài ngắn) nhưng khác tình huống và twist -> **ALLOW kèm cờ `LEVEL_3_SAME_MECHANISM`** để Series Variety theo dõi tần suất (`T17`, `T22`).
4. **Cấp 4 (`LEVEL_4_SAME_MECHANISM_AND_TWIST`):** Cùng cơ chế và cùng cấu trúc twist (bỏ qua nếu một trong hai có `twist = null` — `T23`) -> **WARN_OR_REJECT**.
5. **Cấp 5 (`LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE` / `RESKINNED_*`):** Trùng punchline, diễn đạt lại sát từ vựng (`Jaccard >= 0.40`), hoặc đổi bối cảnh/nhân vật nhưng giữ nguyên twist/punchline -> **WARN_OR_REJECT** (`T02`, `T03`, `T04`).

### 1.2. Giới hạn kỹ thuật của Jaccard & Chuyển giao `EDITORIAL_REVIEW_REQUIRED`
- Công cụ Python hiện dùng `jaccard(tokens)` trên chuỗi đã bỏ dấu tiếng Việt -> **chỉ phát hiện tốt khi có chồng lấp từ vựng**.
- **Giới hạn đã xác định:** Nếu hai câu chốt dùng từ vựng khác nhau nhưng cùng ý nghĩa (`T19`), thuật toán từ vựng không đủ để kết luận an toàn. Khi trùng `situation_key` + `CM-ID` hoặc cùng `punchline_intent`, engine trả trạng thái **`EDITORIAL_REVIEW_REQUIRED`** thay vì `ALLOW` để biên tập kiểm tra thủ công.
- **Bảo vệ tập không có twist (`T23`):** Hai ý tưởng đều có `twist: null` không bao giờ bị coi là trùng twist.

### 1.3. Kết quả rà soát kho 60 Idea Cards (`CL-IDEA-0001`..`0060`)
- **Kho P3 v1.0 (`CL-IDEA-0001`..`0030`):** Giữ nguyên toàn bộ Permanent ID; sửa lỗi logic nội tại của `CL-IDEA-0003` (*Gói Hàng Trả Hộ*) lên `version: 1.1.0` (chỉ giữ một kết duy nhất hợp lý: Bà Hàng Xóm đặt phân bón tặng chậu lan nhà Bố Lé và gửi lại đủ 20 nghìn tiền ship).
- **Kho P3.1 mới (`CL-IDEA-0031`..`0060`):** 30 ý tưởng hoàn toàn mới xuất phát từ `40` quan sát đời sống (`OBS-01`..`OBS-40`). Đối chiếu với 2 tập lịch sử (*Bựa Bank 50K*, *Thầy Lang Bác Tám*), 11 micro-story P1 (`CAL-MS-01`..`11`) và 30 thẻ P3 v1.0 cho kết quả `0` trùng `LEVEL_4`/`LEVEL_5` và `0` trùng Permanent ID (`60` ID duy nhất, `schema_errors = 0`).

---

## 2. External Originality — Thang `R0`–`R5` & Kỷ luật Bằng chứng (P3.1)

### 2.1. Thang phân loại độ liên quan `R0`–`R5`
| Mức | Định nghĩa | Quyền kết luận được phép |
| :---: | :--- | :--- |
| `R0` | Video hoàn toàn không liên quan (ví dụ: tiệm bánh mì, hướng dẫn USB, sticker trang điểm). | **Cấm** dùng để kết luận `LOW_RISK` -> trả `INSUFFICIENT_RELEVANT_EVIDENCE` (`T20`). |
| `R1` | Chỉ trùng từ khóa chủ đề chung, khác hẳn thể loại hoặc bối cảnh hài. | **Cấm** kết luận `LOW_RISK` -> trả `INSUFFICIENT_RELEVANT_EVIDENCE` (`T24`). |
| `R2` | Cùng chủ đề đời sống hài ngắn nhưng chưa xem được nội dung/thoại (`METADATA_ONLY`). | Trả `UNVERIFIED_METADATA_ONLY` + `NEEDS_HUMAN_REVIEW`; **cấm** xác nhận cốt truyện khác (`T21`). |
| `R3` | Cùng tình huống đời sống, đã đọc transcript hoặc xem video (`TRANSCRIPT_REVIEWED` / `CONTENT_REVIEWED`) và khác cơ chế/câu chốt. | Có thể ghi nhận `REVIEWED_DIFFERENT` kèm bằng chứng cụ thể. |
| `R4` | Trùng cốt truyện chính hoặc mạch diễn biến hài. | `HIGH_RISK` — yêu cầu viết lại hoặc loại bỏ. |
| `R5` | Trùng hoặc diễn đạt lại sát câu chốt đặc trưng. | `HIGH_RISK` — chặn ngay. |

### 2.2. Tóm tắt kiểm tra lại Top 10 V2 (P3.1)
- Chi tiết toàn bộ truy vấn YouTube công khai (`yt-dlp`, ngày `2026-12-17`) và phân loại `R0`–`R5` cho Top 10 V2 (`CL-IDEA-0031`, `0033`, `0037`, `0039`, `0041`, `0045`, `0046`, `0053`, `0003 v1.1`, `0007`) nằm tại [../../17-reviews/P3/ORIGINALITY-EVIDENCE-RECHECK.md](../../17-reviews/P3/ORIGINALITY-EVIDENCE-RECHECK.md).
- **Trạng thái trung thực hiện tại:** Các truy vấn văn bản trên YouTube trả về phần lớn video `R0` (không liên quan) ở chế độ `METADATA_ONLY`, đồng thời TikTok/Facebook Reels ở trạng thái `SOURCE_ACCESS_LIMITED`. Do đó **không có ý tưởng nào trong Top 10 V2 được gán nhãn `LOW_RISK`**; toàn bộ đều mang trạng thái **`INSUFFICIENT_RELEVANT_EVIDENCE` + `NEEDS_HUMAN_REVIEW`** trước khi duyệt sản xuất ở P4.
- **Cảnh báo rủi ro mô-típ dân gian/truyện cười quen:** `CL-IDEA-0045` (*Cần Câu Một Trăm Nghìn*) có mô-típ đàn ông khai giảm giá đồ chơi câu cá với vợ — vốn là chất liệu quen trong đời sống/truyện cười mạng; đã gắn cờ cảnh báo rõ trong báo cáo để Creative Director cân nhắc khi chọn ứng viên sang P4.
