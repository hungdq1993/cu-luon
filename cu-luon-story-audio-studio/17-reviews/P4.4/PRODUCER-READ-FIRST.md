# PRODUCER READ FIRST — HỒ SƠ NGHIỆM THU P4.4 (COMEDY BEATS & COMIC TIMING)

- **Trạng thái:** `WAITING_PRODUCER_REVIEW` *(chưa duyệt P4.3 hay P4.4, chưa mở P4.5, chưa sản xuất audio/voice/animation)*.
- **Nhánh Git:** `beta` | **Baseline:** `9ba7d69`.

---

## 1. Thứ tự đọc khuyến nghị (Đọc 2 Blind Test TRƯỚC)

1. **[COMEDY-BLIND-TEST.md](COMEDY-BLIND-TEST.md)** — **ĐỌC ĐẦU TIÊN.** 14 đoạn ngắn (`CBT-01`..`CBT-14`) gồm 12 phiên bản so sánh điểm kết (`A/B/C`) của 4 mẫu ưu tiên và 2 đoạn thử nghiệm ý tưởng mới hoàn toàn, đã trộn ngẫu nhiên (không xếp cùng tình huống cạnh nhau, không điểm số, không nhãn `A/B/C`, không giải thích).
2. **[CHARACTER-VOICE-TEST-V2.md](CHARACTER-VOICE-TEST-V2.md)** — **ĐỌC THỨ HAI.** 6 trích đoạn thoại mới (`CV2-01`..`CV2-06`) tập trung tách biệt 3 giọng văn **Cu Lươn – Bố Lé – Ông Nội** (mỗi vai 2 đoạn, không tên nhân vật, không ngoại hình, không đạo cụ đặc trưng, không đại từ quan hệ).
3. **[COMEDY-BEATS-ENGINE.md](COMEDY-BEATS-ENGINE.md)** — Hiệu chỉnh từ P4.3 (`PPB-09/07/06/08` và bài học tiêu cực `PPB-10`), 10 kỹ thuật `CB01`–`CB10` (đã đối chiếu tái sử dụng với `CM`/`PP`), 8 nguyên tắc Humor Economy và bảng nhịp nghỉ dự toán (`ESTIMATED` — `NEEDS_VOICE_VERIFICATION`).
4. **[COMEDY-TIMING-AUDIT.md](COMEDY-TIMING-AUDIT.md)** — Bảng kiểm định thời lượng khách quan do `16-tools/hook_timing_calculator.py --mode comedy` xuất tự động ở đúng `3.4 tiếng/giây` (khung `10.0–20.0s`).
5. **[COMEDY-INTERNAL-EVALUATION.md](COMEDY-INTERNAL-EVALUATION.md)** — **MỞ SAU CÙNG.** Ánh xạ đầy đủ `CBT-01`..`CBT-14`, đáp án `CV2-01`..`CV2-06`, bảng tự kiểm định `C01`–`C14` kèm nhược điểm thật.
6. **[VALIDATION-RESULTS.md](VALIDATION-RESULTS.md)** — Bằng chứng kiểm định timing, độ sạch Blind Test và toàn bộ bộ hồi quy workspace.

---

## 2. Tóm tắt nhanh thay đổi chính

- **Hiệu chỉnh P4.3:** Giữ nguyên toàn bộ bản gốc P4.3; cập nhật riêng nhận xét đánh giá nội bộ cho `PPB-10` tại [../P4.3/DIALOGUE-INTERNAL-EVALUATION.md](../P4.3/DIALOGUE-INTERNAL-EVALUATION.md) phản ánh đúng lỗi thiếu logic & lệch cá tính Mẹ Lé.
- **Character Voice Patch:** 6 đoạn test mới `CV2-01`..`CV2-06` xử lý trực tiếp 2 điểm nhầm P4.3 (`CVB-02` Ông Nội/Bố Lé và `CVB-06` Bố Lé/Cu Lươn), không sửa Character Bible đã duyệt.
- **Original Creative Test:** Thêm 2 tình huống chưa từng thử thoại (`CL-IDEA-0035` có Cu Lươn và `CL-IDEA-0045` người lớn đấu trí).
- **Tái sử dụng công cụ:** Chỉ bổ sung chế độ `--mode comedy` tối giản trong `16-tools/hook_timing_calculator.py`, không mở rộng khung QA mới.
