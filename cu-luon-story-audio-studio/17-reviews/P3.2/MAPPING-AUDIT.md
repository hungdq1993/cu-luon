# MAPPING AUDIT — KIỂM TOÁN SINGLE SOURCE OF TRUTH (P3.2 — FIX 01)

- **Ngày kiểm toán:** `2026-12-18`
- **Nguồn sự thật duy nhất (SSOT):** `03-story-engine/ideas/IDEA_CARDS_30.yaml`, `03-story-engine/ideas/IDEA_CARDS_P3_1.yaml`, `03-story-engine/ideas/P3_SELECTION_SSOT.yaml`, `13-registry/characters.yaml`, `13-registry/ideas.yaml`.
- **Cơ chế chống tái diễn:** Toàn bộ bảng trong `IDEA-SELECTION-REPORT.md`, `SERIES-VARIETY-REPORT.md`, `PRODUCTION-FEASIBILITY.md`, `MAPPING-AUDIT.md` được sinh tự động bởi `16-tools/generate_p3_reports.py`; validator `16-tools/validate_workspace.py` (`P3_10_SSOT_MAPPING_INTEGRITY`) sẽ **FAIL** ngay nếu bất kỳ `blind_id`, `idea_id`, `title`, `character`, `score` hoặc `ranking` nào sai lệch.

---

## 1. Tóm tắt sai lệch đã phát hiện ở P3 v1.1 và trạng thái khắc phục

| Tài liệu bị lệch ở v1.1 | Sai lệch cụ thể đã phát hiện | Khắc phục tại P3.2 |
| :--- | :--- | :--- |
| `17-reviews/P3/IDEA-SELECTION-REPORT.md` | Sai 9/10 ánh xạ `IB2-*`, sai tên 4 ý tưởng (`0033`, `0039`, `0046`, `0053`), sai điểm 8/10 ý tưởng, sai phân bố `CM-ID`/`punchline_owner`. | Sinh tự động 100% từ SSOT -> `0` sai lệch. |
| `17-reviews/P3/SERIES-VARIETY-REPORT.md` | Ghi ngược `winner`/`loser`/`punchline_owner` của `0031`, `0037`, `0041`, `0045`, `0003`; ghi nhầm `Ông Nội` thay cho `Bác Tám` ở `0045`. | Sinh tự động 100% từ YAML gốc -> `0` sai lệch. |
| `17-reviews/P3/PRODUCER-READ-FIRST.md` | Ghi sai nhân vật `0045` (`Ông Nội` thay vì `Bác Tám`), sai `CM-ID` của `0031` (`CM-04` thay vì `CM-02`) và `0041` (`CM-06` thay vì `CM-03`). | Đồng bộ khớp 100% SSOT. |
| `17-reviews/P3/PRODUCTION-FEASIBILITY.md` | Vẫn giữ bảng Top 10 v1.0 cũ (`0004`, `0015`, `0017`...) chưa cập nhật sang Top 10 V2. | Sinh tự động bảng Top 10 V2 từ SSOT. |
| `17-reviews/P3/CREATIVE-QUALITY-REVIEW.md` | Dòng 62 đếm nhầm số cơ chế Top 5 V2 là `4` trong khi YAML gốc có `3` mã `CM-ID` (`CM-02`, `CM-09`, `CM-03`). | Đính chính khớp YAML gốc (`3` mã `CM-ID` khác nhau, đạt `>= 3`). |

---

## 2. Bảng ánh xạ chuẩn 10/10 Blind Test V2 (`blind_id -> idea_id -> title -> character -> score -> ranking`)

| Mã Blind V2 | Idea ID | Tiêu đề chuẩn (SSOT) | Nhân vật (SSOT) | Bối cảnh | `CM-ID` | Điểm (`/100`) | Hạng | Producer quan tâm | Khớp `IDEA-BLIND-TEST-V2.md` |
| :-: | :-: | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |
| `IB2-01` | `CL-IDEA-0039` | Quét Mãi Một Chiếc Lá | Bố Lé, Bác Tám | Đầu ngõ | `CM-09` | `80` | `6` | YES (`NOT_APPROVED`) | **MATCH** |
| `IB2-02` | `CL-IDEA-0041` | Mật Thư Hai Mươi Nghìn | Ông Nội, Cu Lươn, Mẹ Lé | Phòng khách | `CM-03` | `83` | `3` | YES (`NOT_APPROVED`) | **MATCH** |
| `IB2-03` | `CL-IDEA-0037` | Tưới Cây Hứng Ké | Bố Lé, Bác Tám | Sân và cổng | `CM-09` | `85` | `2` | YES (`NOT_APPROVED`) | **MATCH** |
| `IB2-04` | `CL-IDEA-0046` | Mắt Dán Kim Cân | Mẹ Lé, Nhân Viên | Tiệm tạp hóa | `CM-09` | `76` | `9` | NO | **MATCH** |
| `IB2-05` | `CL-IDEA-0031` | Miếng Ngon Gắp Cho Con | Bố Lé, Cu Lươn, Mẹ Lé | Phòng khách | `CM-02` | `85` | `1` | YES (`NOT_APPROVED`) | **MATCH** |
| `IB2-06` | `CL-IDEA-0007` | Chiếc Kính Lão Xịn | Bác Tám, Ông Nội | Đầu ngõ | `CM-04` | `75` | `10` | NO | **MATCH** |
| `IB2-07` | `CL-IDEA-0045` | Cần Câu Một Trăm Nghìn | Bố Lé, Mẹ Lé, Bác Tám | Phòng khách | `CM-02` | `83` | `4` | NO | **MATCH** |
| `IB2-08` | `CL-IDEA-0053` | Quyển Vở Lộn Ngược | Cu Lươn, Bố Lé | Phòng khách | `CM-01` | `78` | `8` | NO | **MATCH** |
| `IB2-09` | `CL-IDEA-0003` | Gói Hàng Trả Hộ | Bà Hàng Xóm, Bố Lé | Sân và cổng | `CM-03` | `81` | `5` | NO | **MATCH** |
| `IB2-10` | `CL-IDEA-0033` | Chuyên Gia Thời Sự Mất Canh | Bố Lé, Ông Nội, Cu Lươn | Phòng khách | `CM-09` | `78` | `7` | YES (`NOT_APPROVED`) | **MATCH** |

---

## 3. Đối chiếu toàn bộ 60 Idea Cards vs `13-registry/ideas.yaml`
- **Tổng Idea Cards trong YAML gốc:** `60` (`CL-IDEA-0001`..`0060`).
- **Khớp `display_name == title` với `13-registry/ideas.yaml`:** **`60/60`** (`0` sai lệch).
- **5 ứng viên Producer quan tâm (`approval_status = WAITING_PRODUCER_REVIEW`, `approved = false`):** `CL-IDEA-0033`, `CL-IDEA-0039`, `CL-IDEA-0031`, `CL-IDEA-0037`, `CL-IDEA-0041`.
