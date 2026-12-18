# 03-story-engine — Hệ thống Nghiên cứu, Trend, Kho Ý tưởng & Originality (v1.1)

- **Mục đích:** Vận hành toàn bộ phễu phát triển ý tưởng dài hạn cho hàng trăm tập: nghiên cứu thị trường & đối thủ (`research/`), quản lý trend có kiểm soát (`trends/`), phát triển & chuẩn hóa ý tưởng `CL-IDEA-*` (`ideas/`), kiểm soát Originality 3 lớp & Series Variety (`originality/`), và lưu trữ premise bị loại (`archive/`).
- **Phạm vi trách nhiệm:** Chỉ phát triển ý tưởng đến cấp `IDEA CARD` (22 trường `ARCHITECTURE.md` + 10 trường metadata quản trị), kiểm định trùng lặp và đề xuất Top 5 chuyển sang P4 — **KHÔNG** viết kịch bản hoàn chỉnh, **KHÔNG** triển khai Script Engine P4, **KHÔNG** tạo audio/animation.
- **Input:** `01-creative-dna/` (`APPROVED`), `02-universe/` (`APPROVED`), [../13-registry/series.yaml](../13-registry/series.yaml), [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md), [../12-analytics/historical-baseline/BASELINE-COMPARISON.md](../12-analytics/historical-baseline/BASELINE-COMPARISON.md).
- **Phase sở hữu:** `P3` (Trạng thái hiện tại: `WAITING_APPROVAL`).
- **Liên kết tới nguồn dữ liệu chính thức:** [../13-registry/ideas.yaml](../13-registry/ideas.yaml), [../13-registry/series.yaml](../13-registry/series.yaml), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).

---

## Danh mục tài liệu Story Engine v1.1 (`03-story-engine/`)

### 1. Nghiên cứu thị trường, đối thủ, chất văn dân dã, quan sát & từ khóa (`research/`)
- [MARKET_RESEARCH_SOP.md](research/MARKET_RESEARCH_SOP.md) — Quy trình khảo sát thị trường 5 nền tảng & chuẩn 10 trường bằng chứng
- [MARKET_AND_COMPETITOR_DATA.md](research/MARKET_AND_COMPETITOR_DATA.md) — Dữ liệu khảo sát công khai thực tế (`17` kênh, `36` video xác minh URL/view/ngày đăng)
- [KEYWORD_LIBRARY.md](research/KEYWORD_LIBRARY.md) — Kho `120` cụm từ khóa tiếng Việt chia `18` nhóm gắn 5 nhãn trạng thái
- [VIETNAMESE_HUMOR_REFERENCE.md](research/VIETNAMESE_HUMOR_REFERENCE.md) — Reference Study kênh `quá Siêu` (`yUtHuQ2bits` + video cùng kênh) & 5 nguyên tắc Nét Duyên Việt Nam
- [VIETNAMESE_LIFE_OBSERVATIONS.md](research/VIETNAMESE_LIFE_OBSERVATIONS.md) — `40` quan sát sinh hoạt Việt Nam (`OBS-01`..`OBS-40`) chia `10` nhóm (*Observation First*)

### 2. Quản lý Trend (`trends/`)
- [TREND_MANAGEMENT_SYSTEM.md](trends/TREND_MANAGEMENT_SYSTEM.md) — 8 nhóm trend, 9 trường theo dõi, 6 trạng thái vòng đời & bảng theo dõi thực tế

### 3. Phễu phát triển & Kho Ý tưởng (`ideas/`)
- [IDEA_GENERATION_METHOD.md](ideas/IDEA_GENERATION_METHOD.md) — Phễu 6 bước (*Observation First*) & đối chiếu schema 22+10 trường
- [RAW_PREMISES_60.md](ideas/RAW_PREMISES_60.md) — 60 premise thô P3 v1.0 (`RAW-01`..`RAW-60`) kèm quyết định `KEEP` (30) / `REJECT` (30)
- [IDEA_CARDS_30.yaml](ideas/IDEA_CARDS_30.yaml) — 30 Idea Card P3 v1.0 (`CL-IDEA-0001`..`0030`, `CL-IDEA-0003` bản `1.1.0`)
- [IDEA_CARDS_30.md](ideas/IDEA_CARDS_30.md) — Bản tóm tắt đọc nhanh 30 Idea Card P3 v1.0
- [P3.1-NEW-PREMISES.md](ideas/P3.1-NEW-PREMISES.md) — 30 premise hoàn toàn mới P3.1 (`CL-IDEA-0031`..`0060`) xuất phát từ `OBS-01`..`OBS-40`
- [IDEA_CARDS_P3_1.yaml](ideas/IDEA_CARDS_P3_1.yaml) — 30 Idea Card P3.1 chuẩn máy đọc (`CL-IDEA-0031`..`0060`) đủ 22+10 trường
- [P3_SELECTION_SSOT.yaml](ideas/P3_SELECTION_SSOT.yaml) — Nguồn sự thật duy nhất cho ánh xạ Blind Test V2, điểm Rubric V2 và 5 ứng viên Producer quan tâm (`WAITING_PRODUCER_REVIEW`)

### 4. Originality & Series Variety (`originality/`)
- [ORIGINALITY_ENGINE.md](originality/ORIGINALITY_ENGINE.md) — Quy chuẩn Internal Originality (`60` premise), giới hạn Jaccard & External Originality thang `R0`–`R5`
- [SERIES_VARIETY_ENGINE.md](originality/SERIES_VARIETY_ENGINE.md) — Cửa sổ 5/10/30 tập, 12 chiều (`AUTOMATED_CHECK` vs `EDITORIAL_CHECK`), membership check & `FINANCIAL_TAXONOMY`
- [TARGETED_TESTS_RESULTS.md](originality/TARGETED_TESTS_RESULTS.md) — Kết quả chạy thật `24` test có chủ đích (`T01`–`T24`) từ `16-tools/story_engine_checks.py`

### 5. Lưu trữ premise bị loại (`archive/`)
- [REJECTED_PREMISES.md](archive/REJECTED_PREMISES.md) — 30 premise bị loại kèm lý do cụ thể
