# MARKET RESEARCH SOP — QUY TRÌNH KHẢO SÁT THỊ TRƯỜNG HÀI ĐỜI THƯỜNG VIỆT NAM (P3.1)

- **Phiên bản:** `v1.0` (`PROPOSED` / `WAITING_APPROVAL`)
- **Phạm vi:** Hướng dẫn chuẩn hóa cách tìm chủ đề, quan sát đối thủ và ghi nhận bằng chứng công khai cho thương hiệu **VŨ TRỤ CU LƯƠN — XÓM AI CŨNG KHÔN** trên thị trường Việt Nam.

---

## 1. Năm nhóm nguồn khảo sát công khai ưu tiên

| Nguồn | Mục tiêu khảo sát | Trạng thái truy cập hiện tại tại P3 |
| :--- | :--- | :--- |
| **1. YouTube Shorts** | Khảo sát kênh hoạt hình hài, hài gia đình, hài đời thường Việt Nam; thu thập URL, tiêu đề, ngày đăng, thời lượng, lượt xem công khai (`METADATA_ONLY`). | **TRUY CẬP ĐƯỢC** (xác minh công khai qua `yt-dlp --skip-download`) |
| **2. TikTok Việt Nam** | Quan sát câu nói trending, hành vi sinh hoạt ngắn, định dạng hài đời thường. | **`SOURCE_ACCESS_LIMITED`** *(chặn crawl ẩn danh / yêu cầu phiên trình duyệt đăng nhập; không tự bịa URL hay view)* |
| **3. Facebook Reels** | Quan sát nhóm nội dung hài gia đình, hàng xóm, chuyện vợ chồng/mẹ con miền Bắc. | **`SOURCE_ACCESS_LIMITED`** *(yêu cầu đăng nhập; không tự bịa URL hay view)* |
| **4. Google Trends** | Kiểm chứng mức độ quan tâm theo mùa (Tết, mất điện hè, khai giảng, cưới hỏi). | **`SOURCE_ACCESS_LIMITED`** *(chưa tích hợp API trực tiếp ở P3; chỉ dùng khi EP cung cấp export hoặc mở truy cập)* |
| **5. Diễn đàn & Cộng đồng công khai** | Ghi nhận tình huống sinh hoạt thật, chuyện hàng xóm, mặc cả, mua sắm online. | **TRUY CẬP MỘT PHẦN** *(qua tìm kiếm công khai; chỉ ghi nguồn có URL xác minh được)* |

---

## 2. Bộ 10 trường bằng chứng bắt buộc cho mỗi mục nghiên cứu

Mọi bằng chứng khảo sát thị trường / đối thủ phải ghi đủ 10 trường sau (thiếu dữ liệu nào ghi đúng `UNKNOWN` hoặc `SOURCE_ACCESS_LIMITED`, **tuyệt đối không bịa**):
1. `platform`: Nền tảng công khai (YouTube Shorts, YouTube, TikTok, Facebook Reels, Forum...).
2. `channel_or_source`: Tên kênh hoặc nguồn công khai.
3. `title`: Tiêu đề gốc nguyên văn.
4. `direct_url`: URL trực tiếp có thể kiểm chứng.
5. `publish_date`: Ngày đăng (`YYYY-MM-DD`) nếu xác minh được; nếu không ghi `UNKNOWN`.
6. `survey_date`: Ngày khảo sát (`YYYY-MM-DD`).
7. `view_count`: Lượt xem công khai tại ngày khảo sát (nếu quan sát được); nếu không ghi `UNKNOWN`.
8. `summary`: Tóm tắt nội dung đúng theo phạm vi đã đọc (`METADATA_ONLY` thì chỉ tóm tắt dựa trên tiêu đề/mô tả công khai, **không tự nhận đã xem video**).
9. `comedy_mechanism`: Cơ chế hài quan sát được hoặc giả thuyết từ tiêu đề (`HYPOTHESIS` nếu `METADATA_ONLY`).
10. `notes_and_limits`: Nhận xét khả năng khác biệt hóa cho Vũ Trụ Cu Lươn + mức độ truy cập (`METADATA_ONLY` / `TRANSCRIPT_REVIEWED` / `VIDEO_REVIEWED` / `SOURCE_ACCESS_LIMITED`).

---

## 3. Quy tắc trung thực dữ liệu (Anti-Fabrication Guardrails)
- **KHÔNG** bịa URL, số view, bình luận, ngày đăng hoặc tên đối thủ.
- **KHÔNG** tự nhận đã xem video (`VIDEO_REVIEWED`) nếu thực tế chỉ trích xuất tiêu đề/metadata (`METADATA_ONLY`).
- **KHÔNG** suy diễn retention hay CTR của đối thủ từ lượt xem công khai.
- **KHÔNG** sao chép lời thoại, cấu trúc đặc trưng hay punchline của đối thủ.
