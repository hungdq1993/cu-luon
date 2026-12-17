# PRODUCER READ FIRST — BẢN TÓM TẮT CHO EXECUTIVE PRODUCER (P3 — v1.1)

> **Khuyến nghị đọc trước khi mở phân tích:**
> 1. **[IDEA-BLIND-TEST-V2.md](IDEA-BLIND-TEST-V2.md)** — Đọc độc lập Top 10 V2 (`IB2-01`..`IB2-10` xáo trộn, không điểm số, không `CL-IDEA-`, không lộ Top 5).
> 2. Sau đó mở **[CREATIVE-QUALITY-REVIEW.md](CREATIVE-QUALITY-REVIEW.md)** và **[P3.1-REWORK-REPORT.md](P3.1-REWORK-REPORT.md)** để đối chiếu kết quả rework P3.1.  
> *Trạng thái hiện tại: `P0 = APPROVED`, `P1 = APPROVED`, `P2 = APPROVED`, `P3 = WAITING_APPROVAL` (`v1.1`, chưa viết kịch bản P4, chưa tạo audio/voice).*

---

## 1. Ba vấn đề từ review P3 v1.0 đã được xử lý trong `P3.1` (`v1.1`)
1. **Nâng chất liệu đời sống & nét duyên Việt Nam:**
   - Khảo sát công khai thật kênh `quá Siêu` (`yUtHuQ2bits`: `7,185,606 views`, `TRANSCRIPT_REVIEWED` qua `vi-orig` auto-sub; 3 video mới cùng kênh: `METADATA_ONLY`) và rút ra 10 kỹ thuật áp dụng vào đối thoại không narrator ([VIETNAMESE_HUMOR_REFERENCE.md](../../03-story-engine/research/VIETNAMESE_HUMOR_REFERENCE.md)).
   - Xây dựng **`40` quan sát sinh hoạt Việt Nam (`OBS-01`..`OBS-40`)** chia `10` nhóm trước khi viết ý tưởng ([VIETNAMESE_LIFE_OBSERVATIONS.md](../../03-story-engine/research/VIETNAMESE_LIFE_OBSERVATIONS.md)).
   - Sửa lỗi mâu thuẫn kết cục của `CL-IDEA-0003` (*Gói Hàng Trả Hộ*) lên `version: 1.1.0` (giữ nguyên ID), và phát triển **`30` premise hoàn toàn mới (`CL-IDEA-0031`..`0060`)**, mở rộng sổ đăng ký `13-registry/ideas.yaml` lên **`60` Permanent Idea ID duy nhất**.
2. **Sửa kỷ luật External Originality theo thang `R0`–`R5` ([ORIGINALITY-EVIDENCE-RECHECK.md](ORIGINALITY-EVIDENCE-RECHECK.md)):**
   - Loại bỏ hoàn toàn kết luận `LOW_RISK` từ kết quả `R0` (video không liên quan) hoặc `METADATA_ONLY`.
   - Toàn bộ Top 10 V2 giữ trạng thái trung thực **`INSUFFICIENT_RELEVANT_EVIDENCE` + `NEEDS_HUMAN_REVIEW`**, kèm cảnh báo rõ rủi ro mô-típ quen cho `CL-IDEA-0045`.
3. **Vá lỗi & mở rộng Story Engine lên `24/24` targeted tests ([STORY-ENGINE-REGRESSION-REPORT.md](STORY-ENGINE-REGRESSION-REPORT.md)):**
   - Bổ sung membership check cho `loser_character`/`punchline_owner` dạng list (`T13`–`T15`), `FINANCIAL_TAXONOMY` nhận diện COD/lãi suất/khuyến mãi/hoàn tiền/mặc cả (`T16`), `LEVEL_2`/`LEVEL_3` (`T17`–`T18`), `EDITORIAL_REVIEW_REQUIRED` (`T19`), thang `R0`–`R5` (`T20`, `T21`, `T24`), chuẩn hóa `CM-ID` (`T22`), và bảo vệ `twist=None` (`T23`).
   - Ghi nhận trung thực giới hạn tính độc lập của `CHARACTER-BLIND-TEST-V2.md` (dù CD đạt `20/21` và `7/7`) vào backlog trước P4 ([KNOWN-ISSUES.md](KNOWN-ISSUES.md)).

## 2. Top 5 V2 đề xuất chuyển sang Phase P4 ([CREATIVE-QUALITY-REVIEW.md](CREATIVE-QUALITY-REVIEW.md))
*(Chỉ xem sau khi đã đọc `IDEA-BLIND-TEST-V2.md`; cả 5 ứng viên đều dùng bối cảnh sẵn có Animation Studio, 5 mã `CM-ID` khác nhau, 5 `punchline_owner` khác nhau, `2/5` không có Cu Lươn)*:
1. **`CL-IDEA-0031` — *Miếng Ngon Gắp Cho Con*** (`Bàn ăn gia đình` | Bố Lé, Mẹ Lé, Cu Lươn | Phi tài chính | `CM-04`).
2. **`CL-IDEA-0037` — *Tưới Cây Hứng Ké*** (`Sân và cổng` | Bố Lé, Bác Tám | Không Cu Lươn, Phi tài chính, Hài hình thể | `CM-09`).
3. **`CL-IDEA-0045` — *Cần Câu Một Trăm Nghìn*** (`Phòng khách` | Bố Lé, Mẹ Lé, Ông Nội | Không Cu Lươn | `CM-02` — *có gắn cờ rủi ro mô-típ quen để CD cân nhắc*).
4. **`CL-IDEA-0041` — *Mật Thư Hai Mươi Nghìn*** (`Phòng khách` | Ông Nội, Cu Lươn, Mẹ Lé | Hài ông cháu | `CM-06`).
5. **`CL-IDEA-0003` (`v1.1.0`) — *Gói Hàng Trả Hộ*** (`Sân và cổng` | Bà Hàng Xóm, Bố Lé | Tình hàng xóm ấm áp, đã sửa nhất quán kết cục | `CM-03`).

## 3. Quyết định cần Executive Producer chốt ([OPEN-QUESTIONS.md](OPEN-QUESTIONS.md))
1. **Kết quả đọc `IDEA-BLIND-TEST-V2.md`:** Chốt danh sách Top 5 V2 chuyển sang Phase P4 (hoặc hoán đổi `CL-IDEA-0045` với một ứng viên trong nhóm dự bị Top 10 V2 như `CL-IDEA-0033`, `0039`, `0046`, `0053`, `0007`).
2. **Phê duyệt Phase P3 (`P3 = APPROVED`):** Cho phép mở **Phase P4 — Script Engine** cùng backlog bổ sung bài Character Blind Test độc lập trước khi khóa kịch bản P4.
