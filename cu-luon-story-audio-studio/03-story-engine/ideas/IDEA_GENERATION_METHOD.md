# IDEA GENERATION METHOD — PHƯƠNG PHÁP PHÁT TRIỂN PREMISE & SCHEMA IDEA CARD (P3.5)

- **Phiên bản:** `v1.0` (`PROPOSED` / `WAITING_APPROVAL`)
- **Phạm vi:** Chuẩn hóa phương pháp phát triển ý tưởng từ đời sống Việt Nam đến cấp `IDEA CARD` (tuyệt đối không viết kịch bản hoàn chỉnh tại P3).

---

## 1. Mười một nguồn phát triển Premise của Vũ Trụ Cu Lươn

1. **Quan sát sinh hoạt:** Nhắc tắt điện, gói túi nilon, cất hộp nhựa, chia mâm cơm, nhận hàng shipper.
2. **Mâu thuẫn lợi ích:** Ai chịu thiệt vài nghìn, ai được ngồi chỗ mát, ai phải đi mua đồ.
3. **Lời nói dối nhỏ:** Nói giảm giá đồ mới mua, viện cớ bận né nhờ vả, giả vờ không thấy tin nhắn.
4. **Sĩ diện:** Khoe đồ trước ngõ, tranh trả tiền, giữ mặt mũi trước hàng xóm.
5. **Hiểu nhầm:** Nghe nửa câu, nhầm đồ vật, nhầm người nhận, hiểu theo nghĩa đen.
6. **Thói quen đặc trưng người Việt:** Sổ ghi tiền mừng, hộp bánh đựng kim chỉ, xin thêm hành ớt, cất lọ thủy tinh, mặc cả cuối buổi chợ.
7. **Đồ vật quen thuộc:** Điều khiển TV, phích nước, cầu dao điện, cân đồng hồ, biên lai thu tiền, mã QR, ổ cắm chia điện.
8. **Khác biệt thế hệ:** Ông Nội thực dụng đồ cũ vs Bố Lé thích đồ mới vs Cu Lươn nhanh nhạy công nghệ.
9. **Sự khôn lỏi:** Lách chữ quy định, dùng chính câu nói của đối phương để phản đòn.
10. **Mong muốn của trẻ con:** Quà vặt, đồ chơi, xem hoạt hình, né việc nhà mà không mất lòng người lớn.
11. **Quan hệ giữa các nhân vật:** Khai thác 21 cặp trong [../../02-universe/relationships/RELATIONSHIP_MATRIX.md](../../02-universe/relationships/RELATIONSHIP_MATRIX.md), đảm bảo có thể đảo ngược vị thế (không ai luôn thắng hay luôn thua).

---

## 2. Quy trình phễu 6 bước của Story Engine (Cập nhật P3.1 — Observation First)
0. **Bước 0 — Observation First (Quan sát trước khi viết):** Ghi nhận hiện tượng sinh hoạt Việt Nam thật vào [../research/VIETNAMESE_LIFE_OBSERVATIONS.md](../research/VIETNAMESE_LIFE_OBSERVATIONS.md) **trước khi nghĩ twist**; bám sát 5 trụ cột Nét Duyên Việt Nam trong [../research/VIETNAMESE_HUMOR_REFERENCE.md](../research/VIETNAMESE_HUMOR_REFERENCE.md) (*Chi tiết có đời sống, Hài bằng cách quan sát, Hài tỉnh bơ, Hài có tình người, Hài có nhiều lớp*).
1. **Bước 1 — Tạo Premise thô:** Viết premise ngắn (`<= 2–3` câu) từ chất liệu quan sát, ưu tiên có miếng hài giữa chuyện và hành động thị giác thay vì chỉ dồn vào một cú twist cuối.
2. **Bước 2 — Sàng lọc loại sớm:** Loại premise yếu, dễ đoán, trùng nội bộ hoặc vi phạm Character Bible -> chuyển vào `03-story-engine/archive/REJECTED_PREMISES.md`.
3. **Bước 3 — Chuẩn hóa Idea Cards:** Cấp mã nối tiếp bất biến (`CL-IDEA-*`, không bao giờ ghi đè ID cũ), điền đủ **22 trường Originality & Series Variety + 10 trường metadata quản trị**.
4. **Bước 4 — Sàng lọc Top 10 & Kiểm định:** Chạy Internal Originality, External Originality (phân loại `R0`–`R5`, cấm dùng `R0` làm bằng chứng), Series Variety (12 chiều + membership + taxonomy tài chính), Comedy Potential Test 10 câu và Rubric 100 điểm mới (9 tiêu chí).
5. **Bước 5 — Blind Test & Đề xuất Top 5:** Trình bày Top 10 xáo trộn trung tính trong `IDEA-BLIND-TEST-V2.md` để Creative Director/EP đọc trước khi xem báo cáo chọn lọc.

---

## 3. Đối chiếu & Chuẩn hóa Schema `IDEA_CARD` với `00-governance/ARCHITECTURE.md`

Kiểm tra trực tiếp [../../00-governance/ARCHITECTURE.md](../../00-governance/ARCHITECTURE.md) (Mục 3.2):
- **Phát hiện đồng bộ:** Trong danh sách 22 trường ở prompt P3 (Mục 08), các mục 1–14 khớp 100% Nhóm A, các mục 15–21 liệt kê 7/8 trường của Nhóm B và bỏ trống tên mục 22 để đối chiếu `ARCHITECTURE.md`.
- **Xác nhận trường thứ 22 chính thức theo `ARCHITECTURE.md`:** **`conflict_type`** *(Loại xung đột: sĩ diện, mặc cả, nhờ vả, đấu trí, hiểu nhầm, tiết kiệm, tiêu chuẩn kép...)*. Không phát hiện trường trùng lặp; toàn bộ 22 trường được giữ nguyên đúng tên khóa trong `ARCHITECTURE.md`.

### Danh mục đầy đủ 32 trường của một `IDEA_CARD` chuẩn
- **22 trường Originality & Series Variety (`ARCHITECTURE.md` Mục 3.2):**
  `inspiration_source`, `keywords`, `topic`, `conflict`, `character_ids`, `motivations`, `hook`, `comedy_mechanism`, `twist`, `punchline`, `similar_episodes`, `referenced_competitors`, `research_date`, `research_evidence`, `story_pattern`, `conflict_type`, `winner_character`, `loser_character`, `twist_type`, `ending_type`, `character_dynamic`, `punchline_owner`.
  *(Lưu ý: `winner_character`, `loser_character`, `punchline_owner` cho phép `null`, 1 ID `CL-CHR-*` hoặc danh sách nhiều `CL-CHR-*`.)*
- **10 trường Metadata quản trị (P3 Mục 08):**
  `idea_id`, `title`, `version`, `status`, `target_duration`, `location`, `required_props`, `production_complexity`, `evergreen_or_trend`, `evidence_level`.
