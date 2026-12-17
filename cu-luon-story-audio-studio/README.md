# CU LUON — STORY & AUDIO STUDIO (CLSA)

Hệ thống phát triển kịch bản và sản xuất âm thanh chuyên nghiệp (local-first, file-based, Git-friendly, AI-readable) cho IP hoạt hình hài Việt Nam **VŨ TRỤ CU LƯƠN** — Series chính **XÓM AI CŨNG KHÔN** trên YouTube Shorts.

---

## 1. Định danh dự án

| Trường | Giá trị |
| :--- | :--- |
| **Project Name** | CU LUON — STORY & AUDIO STUDIO |
| **Project Slug** | `cu-luon-story-audio-studio` |
| **Project Code** | `CLSA` |
| **Brand** | VŨ TRỤ CU LƯƠN |
| **Main Series** | `CL-SER-001` — XÓM AI CŨNG KHÔN |
| **Market / Language** | Việt Nam / Tiếng Việt |
| **Primary Platform** | YouTube Shorts |
| **Target Audience** | Dự kiến 18–34 tuổi *(định hướng thử nghiệm, chưa khẳng định xác nhận thị trường)* |
| **Core Premise** | *"Những chuyện nhỏ bằng cái móng tay nhưng cả xóm tính toán như đang làm ăn bạc tỷ."* |
| **Tentative Slogan** | *"Cả xóm ai cũng khôn, thế ai chịu thiệt?"* |

---

## 2. Phạm vi & Ranh giới hệ thống

- **Vai trò của CLSA:** Hệ thống **upstream Story & Audio Studio** chịu trách nhiệm trọn vẹn 23 hạng mục từ Creative Direction, quản lý vũ trụ/nhân vật, Story Engine, Scriptwriting & Script QA, Voice/Music/SFX Studio, Audio Mixing/Mastering đến đóng gói dữ liệu bàn giao (`11-handoff/`) và phân tích cải tiến (`12-analytics/`).
- **Ngoài phạm vi (Out of Scope):** Vẽ nhân vật, rigging, phát triển IK, animation, render video, render thumbnail, xuất bản video, xây dựng website quản trị hoặc SaaS. Các khâu hình ảnh và render video do hệ thống animation độc lập (`/vu-tru-cu-luon`) đảm nhiệm.

Chi tiết đầy đủ xem tại [00-governance/PROJECT_CHARTER.md](00-governance/PROJECT_CHARTER.md) và [00-governance/ARCHITECTURE.md](00-governance/ARCHITECTURE.md).

---

## 3. Cấu trúc Workspace

| Thư mục / File | Mô tả |
| :--- | :--- |
| [AGENTS.md](AGENTS.md) | Quy trình tiếp nối phiên làm việc cho mọi AI agent |
| [PROJECT_STATUS.yaml](PROJECT_STATUS.yaml) | Trạng thái hiện tại của các Phase P0–P12 |
| [CHANGELOG.md](CHANGELOG.md) | Lịch sử phiên bản và thay đổi dự án |
| [00-governance/](00-governance/README.md) | Điều lệ, kiến trúc, roadmap, chính sách duyệt, SSOT, kiểm toán nguồn |
| [01-creative-dna/](01-creative-dna/README.md) | Creative Baseline (P0) và Creative DNA (P1) |
| [02-universe/](02-universe/README.md) | Character Bible, quan hệ, bối cảnh, tính liên tục (P2) |
| [03-story-engine/](03-story-engine/README.md) | Nghiên cứu chủ đề, trend, ý tưởng, chống trùng lặp (P3) |
| [04-script-studio/](04-script-studio/README.md) | Quy chuẩn viết kịch bản, hook, thoại, twist và kiểm định (P4–P5) |
| [05-voice-studio/](05-voice-studio/README.md) | Casting, voice profile, phát âm, sắc thái cảm xúc (P6) |
| [06-music-studio/](06-music-studio/README.md) | Bản sắc âm nhạc, theme, thư viện và bản quyền BGM (P7) |
| [07-sfx-studio/](07-sfx-studio/README.md) | Thư viện SFX hài, foley, ambience, reaction, transition và bản quyền (P8) |
| [08-audio-production/](08-audio-production/README.md) | Timing, mixing, mastering và presets âm thanh (P9) |
| [09-episodes/](09-episodes/README.md) | Vòng đời sản xuất từng tập phim (P10–P11) |
| [10-quality-assurance/](10-quality-assurance/README.md) | Chuẩn QA, checklist, báo cáo kiểm định và regression (P0–P12) |
| [11-handoff/](11-handoff/README.md) | Hợp đồng, manifest và gói bàn giao sang Animation Studio (P9–P11) |
| [12-analytics/](12-analytics/README.md) | Thử nghiệm, dữ liệu hiệu suất thực tế và insight (P12) |
| [13-registry/](13-registry/README.md) | Sổ đăng ký ID chính thức (characters, series, episodes, voices, music, sfx) |
| [14-schemas/](14-schemas/README.md) | JSON Schema cho hợp đồng dữ liệu và kiểm tra cấu trúc |
| [15-templates/](15-templates/README.md) | Biểu mẫu chuẩn dùng chung (Change Request, ...) |
| [16-tools/](16-tools/README.md) | Công cụ Python nhẹ để kiểm tra và đóng gói review |
| [17-reviews/](17-reviews/README.md) | Hồ sơ kiểm duyệt theo từng Phase (hiện có [P0](17-reviews/P0/REVIEW-INDEX.md)) |
| [99-archive/](99-archive/README.md) | Lưu trữ tài liệu/tài sản cũ đã hết hiệu lực |

---

## 4. Kiểm tra kỹ thuật nhanh

Yêu cầu môi trường: Python 3 (`>= 3.10`) và `PyYAML` (xem [16-tools/requirements.txt](16-tools/requirements.txt)).

```bash
python3 16-tools/validate_workspace.py
python3 16-tools/test_validation_regression.py
```

Để đọc nhanh hồ sơ nghiệm thu **Phase P1 — Creative DNA (`v1.0`)** trong ~10 phút, bắt đầu từ [17-reviews/P1/PRODUCER-READ-FIRST.md](17-reviews/P1/PRODUCER-READ-FIRST.md) và [17-reviews/P1/REVIEW-INDEX.md](17-reviews/P1/REVIEW-INDEX.md). Hồ sơ Phase P0 đã được duyệt lưu giữ nguyên vẹn tại [17-reviews/P0/REVIEW-INDEX.md](17-reviews/P0/REVIEW-INDEX.md).
