# IDEA SELECTION REPORT — TOP 10 V2 & TOP 5 V2 (SINH TỰ ĐỘNG TỪ SSOT, P3.2)

- **Cảnh báo đọc:** Chỉ mở tài liệu này **SAU KHI** đã đọc [IDEA-BLIND-TEST-V2.md](IDEA-BLIND-TEST-V2.md).
- **Nguồn sự thật duy nhất (SSOT):** Sinh tự động bởi `16-tools/generate_p3_reports.py` từ `03-story-engine/ideas/IDEA_CARDS_30.yaml`, `IDEA_CARDS_P3_1.yaml`, `P3_SELECTION_SSOT.yaml` và `13-registry/characters.yaml`.
- **Phân tích chi tiết (Rubric 9 tiêu chí + 10 câu Comedy Potential Test):** [CREATIVE-QUALITY-REVIEW.md](CREATIVE-QUALITY-REVIEW.md).
- **Trạng thái:** `WAITING_PRODUCER_REVIEW` — chưa tự phê duyệt bất kỳ ứng viên nào sang P4.

---

## 1. Bảng ánh xạ chuẩn `blind_id -> idea_id -> title -> score -> ranking` (Top 10 V2)

| Hạng | Mã Blind V2 | Idea ID | Tiêu đề chuẩn (SSOT) | Nhân vật (SSOT) | Bối cảnh | Cơ chế (`CM-ID`) | Điểm (`/100`) | Nhóm đề xuất | Producer quan tâm |
| :-: | :-: | :-: | :--- | :--- | :--- | :-: | :-: | :---: | :---: |
| `1` | `IB2-05` | `CL-IDEA-0031` | **Miếng Ngon Gắp Cho Con** | Bố Lé, Cu Lươn, Mẹ Lé | Phòng khách | `CM-02` | `85` | TOP 5 V2 (Đề xuất) | `PRODUCER_INTERESTED` *(chưa duyệt)* |
| `2` | `IB2-03` | `CL-IDEA-0037` | **Tưới Cây Hứng Ké** | Bố Lé, Bác Tám | Sân và cổng | `CM-09` | `85` | TOP 5 V2 (Đề xuất) | `PRODUCER_INTERESTED` *(chưa duyệt)* |
| `3` | `IB2-02` | `CL-IDEA-0041` | **Mật Thư Hai Mươi Nghìn** | Ông Nội, Cu Lươn, Mẹ Lé | Phòng khách | `CM-03` | `83` | TOP 5 V2 (Đề xuất) | `PRODUCER_INTERESTED` *(chưa duyệt)* |
| `4` | `IB2-07` | `CL-IDEA-0045` | **Cần Câu Một Trăm Nghìn** | Bố Lé, Mẹ Lé, Bác Tám | Phòng khách | `CM-02` | `83` | TOP 5 V2 (Đề xuất) | — |
| `5` | `IB2-09` | `CL-IDEA-0003` | **Gói Hàng Trả Hộ** | Bà Hàng Xóm, Bố Lé | Sân và cổng | `CM-03` | `81` | TOP 5 V2 (Đề xuất) | — |
| `6` | `IB2-01` | `CL-IDEA-0039` | **Quét Mãi Một Chiếc Lá** | Bố Lé, Bác Tám | Đầu ngõ | `CM-09` | `80` | Dự bị Top 10 V2 | `PRODUCER_INTERESTED` *(chưa duyệt)* |
| `7` | `IB2-10` | `CL-IDEA-0033` | **Chuyên Gia Thời Sự Mất Canh** | Bố Lé, Ông Nội, Cu Lươn | Phòng khách | `CM-09` | `78` | Dự bị Top 10 V2 | `PRODUCER_INTERESTED` *(chưa duyệt)* |
| `8` | `IB2-08` | `CL-IDEA-0053` | **Quyển Vở Lộn Ngược** | Cu Lươn, Bố Lé | Phòng khách | `CM-01` | `78` | Dự bị Top 10 V2 | — |
| `9` | `IB2-04` | `CL-IDEA-0046` | **Mắt Dán Kim Cân** | Mẹ Lé, Nhân Viên | Tiệm tạp hóa | `CM-09` | `76` | Dự bị Top 10 V2 | — |
| `10` | `IB2-06` | `CL-IDEA-0007` | **Chiếc Kính Lão Xịn** | Bác Tám, Ông Nội | Đầu ngõ | `CM-04` | `75` | Dự bị Top 10 V2 | — |

## 2. Danh sách 5 ứng viên Producer đánh dấu quan tâm (FIX 05 — Chưa phê duyệt)

- **Trạng thái:** `WAITING_PRODUCER_REVIEW` (`approved: false`, `approval_evidence: null`). Không tự phê duyệt sang P4.

| Thứ tự | Idea ID | Mã Blind V2 | Tiêu đề chuẩn (SSOT) | Nhân vật (SSOT) | Cơ chế (`CM-ID`) | Tài chính (`FINANCIAL_TAXONOMY`) | External Originality |
| :-: | :-: | :-: | :--- | :--- | :-: | :-: | :---: |
| `1` | `CL-IDEA-0033` | `IB2-10` | **Chuyên Gia Thời Sự Mất Canh** | Bố Lé, Ông Nội, Cu Lươn | `CM-09` | Không | `INSUFFICIENT_RELEVANT_EVIDENCE` (`NEEDS_HUMAN_REVIEW`) |
| `2` | `CL-IDEA-0039` | `IB2-01` | **Quét Mãi Một Chiếc Lá** | Bố Lé, Bác Tám | `CM-09` | Không | `INSUFFICIENT_RELEVANT_EVIDENCE` (`NEEDS_HUMAN_REVIEW`) |
| `3` | `CL-IDEA-0031` | `IB2-05` | **Miếng Ngon Gắp Cho Con** | Bố Lé, Cu Lươn, Mẹ Lé | `CM-02` | Không | `INSUFFICIENT_RELEVANT_EVIDENCE` (`NEEDS_HUMAN_REVIEW`) |
| `4` | `CL-IDEA-0037` | `IB2-03` | **Tưới Cây Hứng Ké** | Bố Lé, Bác Tám | `CM-09` | Không | `INSUFFICIENT_RELEVANT_EVIDENCE` (`NEEDS_HUMAN_REVIEW`) |
| `5` | `CL-IDEA-0041` | `IB2-02` | **Mật Thư Hai Mươi Nghìn** | Ông Nội, Cu Lươn, Mẹ Lé | `CM-03` | Có | `INSUFFICIENT_RELEVANT_EVIDENCE` (`NEEDS_HUMAN_REVIEW`) |

## 3. Kiểm tra nhanh độ đa dạng trên Top 5 V2 (tính tự động từ YAML gốc)
- **Mã cơ chế hài (`CM-ID`):** `3` mã khác nhau (`CM-02`, `CM-03`, `CM-09`).
- **Tỷ lệ không có Cu Lươn:** `3/5` tập.
- **Phân loại tài chính (`FINANCIAL_TAXONOMY`):** `3/5` có yếu tố tài chính, `2/5` phi tài chính.
- **Chi tiết kiểm toán ánh xạ & dữ liệu 1.770 cặp thật:** xem [../P3.2/MAPPING-AUDIT.md](../P3.2/MAPPING-AUDIT.md) và [../P3.2/REAL-DATA-ORIGINALITY-REPORT.md](../P3.2/REAL-DATA-ORIGINALITY-REPORT.md).
