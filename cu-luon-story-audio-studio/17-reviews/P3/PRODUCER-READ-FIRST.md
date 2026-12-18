# PRODUCER READ FIRST — BẢN TÓM TẮT CHO EXECUTIVE PRODUCER (P3 — ĐỒNG BỘ SSOT P3.2)

> **Cập nhật P3.2:** Xem bản tóm tắt sửa lỗi toàn vẹn & kiểm định thực thi tại **[../P3.2/PRODUCER-READ-FIRST.md](../P3.2/PRODUCER-READ-FIRST.md)**.
> **Khuyến nghị đọc trước khi mở phân tích:**
> 1. **[IDEA-BLIND-TEST-V2.md](IDEA-BLIND-TEST-V2.md)** — Đọc độc lập Top 10 V2 (`IB2-01`..`IB2-10` xáo trộn, không điểm số, không `CL-IDEA-`, không lộ Top 5).
> 2. Sau đó mở **[IDEA-SELECTION-REPORT.md](IDEA-SELECTION-REPORT.md)** (sinh tự động từ SSOT) và **[CREATIVE-QUALITY-REVIEW.md](CREATIVE-QUALITY-REVIEW.md)**.  
> *Trạng thái hiện tại: `P0 = APPROVED`, `P1 = APPROVED`, `P2 = APPROVED`, `P3 = WAITING_APPROVAL` (`WAITING_PRODUCER_REVIEW`, chưa viết kịch bản P4, chưa tạo audio/voice).*

---

## 1. Các hạng mục đã hoàn thiện ở P3.1 & P3.2
1. **Chất liệu đời sống & 60 Idea Cards (`CL-IDEA-0001`..`0060`):** Reference Study kênh `quá Siêu` (`yUtHuQ2bits`: `TRANSCRIPT_REVIEWED`, 3 video mới: `METADATA_ONLY`), `40` quan sát sinh hoạt (`OBS-01`..`OBS-40`), sửa `CL-IDEA-0003` lên `version: 1.1.0`, bổ sung `30` premise mới `CL-IDEA-0031`..`0060`.
2. **Đồng bộ SSOT & Sinh báo cáo tự động (P3.2 — FIX 01):** Chuẩn hóa `03-story-engine/ideas/P3_SELECTION_SSOT.yaml` và `16-tools/generate_p3_reports.py`; validator `P3_10_SSOT_MAPPING_INTEGRITY` chặn mọi sai lệch mapping.
3. **External Originality strict whitelist (P3.2 — FIX 02):** `assess_external_originality()` xử lý thận trọng `SOURCE_ACCESS_LIMITED`, `METADATA_ONLY`, `UNKNOWN`, `EMPTY`, `MISSING_EVIDENCE`; toàn bộ Top 10 V2 giữ trạng thái trung thực `INSUFFICIENT_RELEVANT_EVIDENCE` + `NEEDS_HUMAN_REVIEW`.
4. **Kiểm tra dữ liệu thật 60 cards / 1.770 cặp & Executable QA (P3.2 — FIX 03 & FIX 04):** Quét đủ `1.770` cặp thật (`PUBLISHED=0`, `UNPRODUCED=60`), `30/30` tests (`T01`–`T30`) thực thi thật qua validator và `17/17` regression & negative tests.

## 2. Top 5 V2 đề xuất theo Rubric V2 (đồng bộ 100% YAML gốc — SSOT)
1. **`CL-IDEA-0031` (`IB2-05`) — *Miếng Ngon Gắp Cho Con*** (`Phòng khách` | Bố Lé, Cu Lươn, Mẹ Lé | Phi tài chính | `CM-02` | Điểm `85`).
2. **`CL-IDEA-0037` (`IB2-03`) — *Tưới Cây Hứng Ké*** (`Sân và cổng` | Bố Lé, Bác Tám | Không Cu Lươn, Phi tài chính | `CM-09` | Điểm `85`).
3. **`CL-IDEA-0041` (`IB2-02`) — *Mật Thư Hai Mươi Nghìn*** (`Phòng khách` | Ông Nội, Cu Lươn, Mẹ Lé | Tài chính | `CM-03` | Điểm `83`).
4. **`CL-IDEA-0045` (`IB2-07`) — *Cần Câu Một Trăm Nghìn*** (`Phòng khách` | Bố Lé, Mẹ Lé, Bác Tám | Không Cu Lươn, Tài chính | `CM-02` | Điểm `83` — *cảnh báo mô-típ quen*).
5. **`CL-IDEA-0003` (`IB2-09`, `v1.1.0`) — *Gói Hàng Trả Hộ*** (`Sân và cổng` | Bà Hàng Xóm, Bố Lé | Không Cu Lươn, Tài chính | `CM-03` | Điểm `81`).

## 3. Danh sách 5 ứng viên Producer quan tâm (FIX 05 — `WAITING_PRODUCER_REVIEW`, chưa tự phê duyệt)
1. `CL-IDEA-0033` (`IB2-10`) — **Chuyên Gia Thời Sự Mất Canh** (Bố Lé, Ông Nội, Cu Lươn | `CM-09` | Điểm `78`)
2. `CL-IDEA-0039` (`IB2-01`) — **Quét Mãi Một Chiếc Lá** (Bố Lé, Bác Tám | `CM-09` | Điểm `80`)
3. `CL-IDEA-0031` (`IB2-05`) — **Miếng Ngon Gắp Cho Con** (Bố Lé, Cu Lươn, Mẹ Lé | `CM-02` | Điểm `85`)
4. `CL-IDEA-0037` (`IB2-03`) — **Tưới Cây Hứng Ké** (Bố Lé, Bác Tám | `CM-09` | Điểm `85`)
5. `CL-IDEA-0041` (`IB2-02`) — **Mật Thư Hai Mươi Nghìn** (Ông Nội, Cu Lươn, Mẹ Lé | `CM-03` | Điểm `83`)

## 4. Quyết định cần Executive Producer chốt ([OPEN-QUESTIONS.md](OPEN-QUESTIONS.md))
1. Xác nhận danh sách ứng viên chốt sang Phase P4 (trong đó có thể chọn từ nhóm 5 ứng viên Producer quan tâm ở Mục 3; lưu ý xếp cách `0037` và `0039` ít nhất 2–3 tập vì cùng cặp Bố Lé–Bác Tám & `CM-09`).
2. Phê duyệt Phase P3 (`P3 = APPROVED`) để mở **Phase P4 — Script Engine** cùng backlog Character Blind Test độc lập (`KI-P3-04`).
