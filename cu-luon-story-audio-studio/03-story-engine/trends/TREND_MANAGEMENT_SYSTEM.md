# TREND MANAGEMENT SYSTEM — HỆ THỐNG QUẢN LÝ TREND (P3.3)

- **Phiên bản:** `v1.0` (`PROPOSED` / `WAITING_APPROVAL`)
- **Nguyên tắc cứng:**
  1. Không bắt buộc mỗi tập phải có trend.
  2. Không dùng trend để thay thế miếng hài cốt lõi.
  3. Không gắn nhãn trend hiện tại (`USABLE`) cho từ ngữ/trào lưu chưa có bằng chứng thời gian phù hợp.
  4. Không bắt mọi nhân vật đều nói ngôn ngữ mạng (Ông Nội, Mẹ Lé, Bác Tám gần như không dùng từ lóng Gen Z).

---

## 1. Phân loại 8 nhóm Trend & Vòng đời 6 trạng thái

### 8 nhóm phân loại bắt buộc
1. **Từ lóng** (slang đời thường bền vs lóng mạng ngắn hạn)
2. **Câu nói trending** (catchphrase lan truyền)
3. **Hành vi xã hội** (quét QR từng món nhỏ, check-in, nhận đơn shipper...)
4. **Sự kiện đời sống** (mùa cưới, cắt điện hè, họp phụ huynh, thưởng Tết...)
5. **Xu hướng tiêu dùng** (săn flash sale, freeship, trà chanh/cà phê bình dân...)
6. **Công nghệ** (thanh toán QR, ứng dụng gọi xe/đặt đồ, chế độ máy bay...)
7. **Trào lưu sinh hoạt** (tự làm đồ, so sánh giá siêu thị vs chợ, tích điểm...)
8. **Chủ đề theo mùa** (Tết, Noel, mùa hè nắng nóng, mùa mưa, khai giảng...)

### 6 trạng thái vòng đời Trend
| Trạng thái | Ý nghĩa quản trị | Được phép đưa vào ý tưởng? |
| :--- | :--- | :---: |
| **`NEW`** | Mới phát hiện, chưa đủ bằng chứng thời gian hoặc mức độ lan tỏa. | Chưa |
| **`OBSERVING`** | Đang theo dõi mức độ phù hợp với DNA Cu Lươn và độ bền ngữ cảnh. | Thử nghiệm thận trọng |
| **`USABLE`** | Có bằng chứng thời gian/ngữ cảnh rõ, hợp nhân vật, không phản cảm. | Có (khi hợp tình huống) |
| **`SATURATED`** | Đã bị khai thác dày đặc ngoài thị trường, nguy cơ nhàm cao. | Hạn chế / chỉ dùng nếu lật góc mới |
| **`EXPIRED`** | Đã qua thời điểm nóng hoặc hết mùa — **cấm dùng như trend mới**. | Không |
| **`REJECTED`** | Phản cảm, tục, không hợp DNA, hoặc có rủi ro vi phạm chính sách. | Cấm tuyệt đối |

---

## 2. Bảng theo dõi Trend mẫu (Đủ 9 trường bắt buộc/mục)

*(Ngày kiểm tra gần nhất: `2026-12-17`. Các nền tảng TikTok/Facebook Reels bị hạn chế truy cập trực tiếp được ghi rõ `SOURCE_ACCESS_LIMITED`; không gắn nhãn `USABLE` cho mục thiếu bằng chứng thời gian.)*

| Mã | Nhóm | Tên trend / hành vi | Nguồn & Bằng chứng | Ngày phát hiện / Kiểm tra gần nhất | Ngữ cảnh sử dụng | Nhân vật phù hợp | Nguy cơ lỗi thời / Phản cảm | Khả năng dùng sau khi hết trend | Trạng thái |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :---: |
| `TR-001` | Công nghệ | Quét mã QR thanh toán món nhỏ 2k–50k | Quan sát phổ biến đời sống VN & YouTube Shorts (`METADATA_ONLY`) | `2026-12-17` / `2026-12-17` | Quán cà phê, tiệm tạp hóa, quán phở | Bố Lé, Nhân Viên, Bác Tám | Lỗi thời: Thấp (đã thành thói quen) / Phản cảm: Không | Rất cao (evergreen) | **`USABLE`** |
| `TR-002` | Xu hướng tiêu dùng | Săn mã freeship & flash sale đêm khuya | YouTube Shorts đời sống VN (`OBSERVED`) | `2026-12-17` / `2026-12-17` | Mẹ Lé/Bố Lé đặt đồ online, shipper gọi cổng | Mẹ Lé, Bố Lé, Cu Lươn | Lỗi thời: Thấp / Phản cảm: Không | Cao (evergreen) | **`USABLE`** |
| `TR-003` | Sự kiện đời sống | Mùa cưới / tân gia cuối năm & sổ ghi mừng | Phù hợp thời điểm tháng 12 (`2026-12-17`) | `2026-12-17` / `2026-12-17` | Bàn ăn gia đình, đầu ngõ | Bố Lé, Mẹ Lé, Bác Tám | Lỗi thời: Theo mùa / Phản cảm: Không | Cao (lặp lại hàng năm) | **`USABLE`** |
| `TR-004` | Chủ đề theo mùa | Mua sắm & dọn nhà cận Tết / Noel | Thời điểm tháng 12 (`2026-12-17`); có sẵn set `set_tap_hoa_noel.js` | `2026-12-17` / `2026-12-17` | Tiệm tạp hóa, phòng khách, sân cổng | Cả 7 nhân vật | Lỗi thời: Hết mùa sau Tết / Phản cảm: Không | Tái sử dụng theo mùa năm sau | **`OBSERVING`** |
| `TR-005` | Hành vi xã hội | So sánh giá "combo khuyến mãi" vs mua lẻ | Quan sát thực tế siêu thị/tạp hóa (`SEARCH_CANDIDATE`) | `2026-12-17` / `2026-12-17` | Tiệm tạp hóa, chợ, địa điểm dịch vụ | Mẹ Lé, Nhân Viên, Bố Lé | Lỗi thời: Thấp / Phản cảm: Không | Rất cao (evergreen) | **`USABLE`** |
| `TR-006` | Trào lưu sinh hoạt | Nhờ chụp ảnh / quay clip check-in góc nhà | Quan sát YouTube Shorts (`OBSERVED`) | `2026-12-17` / `2026-12-17` | Sân cổng, quán nước | Bà Hàng Xóm, Bố Lé | Lỗi thời: Thấp / Phản cảm: Không | Cao | **`OBSERVING`** |
| `TR-007` | Câu nói trending | *"Đỉnh nóc kịch trần"* / *"quá đã cái nư"* | Slang mạng đã xuất hiện từ 2024–2025 (`SOURCE_ACCESS_LIMITED` cho TikTok live) | `2026-12-17` / `2026-12-17` | Không khuyên dùng trong thoại chính | Không nhân vật nào cần | Lỗi thời: Cao (đã bão hòa/cũ) / Phản cảm: Gây cảm giác AI slop | Thấp | **`SATURATED`** |
| `TR-008` | Chủ đề theo mùa | Mùa thi đại học / nắng nóng đỉnh điểm tháng 6 | Thời điểm hiện tại là tháng 12 (`2026-12-17`) | `2026-12-17` / `2026-12-17` | Chỉ mở lại khi vào mùa hè | Bố Lé, Bác Tám, Cu Lươn | Lỗi thời: Đã qua mùa 2026 / Phản cảm: Không | Chờ mùa hè năm sau | **`EXPIRED`** |
| `TR-009` | Từ lóng | Từ lóng viết tắt lách từ tục hoặc câu chửi trend | Chặn theo `BRAND_IDENTITY.md` & `CHILD_CHARACTER_PROTECTION.md` | `2026-12-17` / `2026-12-17` | Cấm sử dụng trong toàn bộ vũ trụ | Không | Phản cảm: Rất cao (vi phạm lằn ranh đỏ) | Không | **`REJECTED`** |
| `TR-010` | Câu nói trending | Câu nói viral ngắn hạn chưa rõ nguồn thời gian | Thiếu bằng chứng thời gian thực (`SOURCE_ACCESS_LIMITED` TikTok/Reels) | `2026-12-17` / `2026-12-17` | Chờ EP xác nhận hoặc bổ sung bằng chứng | Chưa xác định | Lỗi thời: Cao / Phản cảm: Chưa kiểm chứng | Thấp | **`NEW`** |
