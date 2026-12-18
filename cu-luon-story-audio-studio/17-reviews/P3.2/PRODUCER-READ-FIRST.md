# PRODUCER READ FIRST — BẢN TÓM TẮT NGHIỆM THU P3.2 (STORY ENGINE INTEGRITY & VALIDATION FIX)

- **Repository / Branch:** `hungdq1993/cu-luon` — nhánh `beta` (baseline `a9661d7`)
- **Ngày hoàn tất:** `2026-12-18`
- **Trạng thái hiện tại:** **`WAITING_PRODUCER_REVIEW`** (`P0/P1/P2 = APPROVED`, `P3 = WAITING_APPROVAL`, `P4..P12 = NOT_STARTED`)
- **Ràng buộc đã tuân thủ:** Không mở P4, không tạo thêm 30 ý tưởng (giữ nguyên 60 Idea Cards), không tạo ZIP, không tạo PR, không merge `main`, không tự phê duyệt production gate hay bất kỳ ứng viên nào.

---

## 1. Tóm tắt 5 hạng mục đã khắc phục trong P3.2
1. **FIX 01 — Single Source of Truth ([MAPPING-AUDIT.md](MAPPING-AUDIT.md)):**
   - Khởi tạo [../../03-story-engine/ideas/P3_SELECTION_SSOT.yaml](../../03-story-engine/ideas/P3_SELECTION_SSOT.yaml) và công cụ sinh báo cáo tự động [../../16-tools/generate_p3_reports.py](../../16-tools/generate_p3_reports.py).
   - Khắc phục triệt để toàn bộ sai lệch của v1.1 trên 10/10 ánh xạ `blind_id -> idea_id -> title -> character -> score -> ranking`, đồng bộ toàn bộ báo cáo P3/P3.1/P3.2 và bật kiểm định tự động `P3_10_SSOT_MAPPING_INTEGRITY` (FAIL ngay nếu có bất kỳ sai lệch nào).
2. **FIX 02 — External Originality Strict Whitelist & Structured Verdict P3.2.1 ([EXECUTABLE-TEST-RESULTS.md](EXECUTABLE-TEST-RESULTS.md)):**
   - Sửa `assess_external_originality()` và `evaluate_structured_comparison()` trong [../../16-tools/story_engine_checks.py](../../16-tools/story_engine_checks.py): xử lý thận trọng `SOURCE_ACCESS_LIMITED`, `METADATA_ONLY`, `UNKNOWN`, `EMPTY`, `MISSING_EVIDENCE`; bắt buộc đủ 5 trường cấu trúc (`situation_similarity`, `mechanism_similarity`, `twist_similarity`, `punchline_similarity`, `comparison_verdict`), không suy luận `DIFFERENT` chỉ từ ghi chú, chặn mọi dữ liệu mâu thuẫn; tổng **`36/36`** tests (`T01`–`T36`).
3. **FIX 03 — Real Data Validation trên 60 Idea Cards / 1.770 cặp ([REAL-DATA-ORIGINALITY-REPORT.md](REAL-DATA-ORIGINALITY-REPORT.md)):**
   - Quét đủ `1.770` cặp thật (`PUBLISHED = 0`, `UNPRODUCED = 60`), xuất đầy đủ danh sách `23` cặp nghi trùng/cần lưu ý (`WATCH_NEAR_SIMILAR`) kèm lý do cụ thể, và giữ nguyên `22` cặp chỉ trùng chủ đề (`LEVEL_1_SAME_TOPIC_ALLOWED`) không tự động loại.
4. **FIX 04 — Executable QA & Report Integrity P3.2.1 ([EXECUTABLE-TEST-RESULTS.md](EXECUTABLE-TEST-RESULTS.md)):**
   - `16-tools/validate_workspace.py` (`P3_05`) thực thi thật `story_engine_checks.py --json-summary`, đối chiếu từng dòng `(id, actual, status)` của 3 báo cáo test và các chỉ số `real_data_metrics` trong `REAL-DATA-ORIGINALITY-REPORT.md`; `P3_10` kiểm tra đủ & duy nhất 10/10 dòng mapping trên 5 báo cáo lựa chọn; tổng **`21/21`** regression & negative tests (`T01`–`T21`).
5. **FIX 05 — Đánh dấu 5 ứng viên Producer quan tâm (chưa tự phê duyệt):**
   - Đã đánh dấu trong `P3_SELECTION_SSOT.yaml` (`approved: false`, `approval_status: WAITING_PRODUCER_REVIEW`) và `13-registry/ideas.yaml` (`producer_interest: true`, `approval_evidence: null`):
     1. `CL-IDEA-0033` (`IB2-10`) — **Chuyên Gia Thời Sự Mất Canh** (Bố Lé, Ông Nội, Cu Lươn | `CM-09`)
     2. `CL-IDEA-0039` (`IB2-01`) — **Quét Mãi Một Chiếc Lá** (Bố Lé, Bác Tám | `CM-09`)
     3. `CL-IDEA-0031` (`IB2-05`) — **Miếng Ngon Gắp Cho Con** (Bố Lé, Cu Lươn, Mẹ Lé | `CM-02`)
     4. `CL-IDEA-0037` (`IB2-03`) — **Tưới Cây Hứng Ké** (Bố Lé, Bác Tám | `CM-09`)
     5. `CL-IDEA-0041` (`IB2-02`) — **Mật Thư Hai Mươi Nghìn** (Ông Nội, Cu Lươn, Mẹ Lé | `CM-03`)

---

## 2. Vấn đề còn lại cần Producer lưu ý trước khi duyệt mở P4
1. **External Originality:** Toàn bộ Top 10 V2 vẫn ở trạng thái `INSUFFICIENT_RELEVANT_EVIDENCE` / `NEEDS_HUMAN_REVIEW` (TikTok/Facebook Reels bị `SOURCE_ACCESS_LIMITED`, YouTube search trả `R0`) -> cần rà soát nhanh thủ công trước khi chốt viết kịch bản P4.
2. **Xếp lịch cặp `0037` và `0039`:** Cả hai đều dùng cặp `Bố Lé – Bác Tám` + cơ chế `CM-09` (`WARN_PAIR_AND_MECHANISM_REPEAT`) -> nếu Producer phê duyệt cả hai, nên xếp phát cách nhau tối thiểu 2–3 tập.
3. **Backlog Character Blind Test độc lập (`KI-P3-04`):** Cần bổ sung bài Character Blind Test độc lập mới (không tái sử dụng tình huống P1/P2/P3) trước khi khóa kịch bản P4.
4. **Technical debt `TD-01`:** Thứ tự commit manifest trước ZIP trong `build_review_package.py` giữ ở backlog bảo trì công cụ.

---

## 3. Tài liệu chi tiết đợt P3.2
- [FIX-REPORT.md](FIX-REPORT.md) — Bảng đối chiếu FIX 01–FIX 05 và bằng chứng
- [MAPPING-AUDIT.md](MAPPING-AUDIT.md) — Kiểm toán SSOT cho 10/10 Blind Test V2 & 60/60 Registry
- [REAL-DATA-ORIGINALITY-REPORT.md](REAL-DATA-ORIGINALITY-REPORT.md) — Kết quả quét 1.770 cặp ý tưởng thật & Variety
- [EXECUTABLE-TEST-RESULTS.md](EXECUTABLE-TEST-RESULTS.md) — Kết quả thực thi thật `T01`–`T30` & Negative Tests
