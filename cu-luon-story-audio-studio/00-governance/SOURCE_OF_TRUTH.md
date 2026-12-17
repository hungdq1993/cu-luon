# SOURCE OF TRUTH — BẢN ĐỒ NGUỒN DỮ LIỆU CHÍNH THỨC (SSOT)

- **Document Version:** `1.1` *(cập nhật P0.1)*
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Nguyên tắc:** Mỗi nhóm dữ liệu cốt lõi chỉ có **một nguồn chính thức duy nhất**. Mọi tài liệu khác chỉ dẫn chiếu (reference) tới file bên dưới, không sao chép duy trì nhiều phiên bản độc lập.

---

## 1. Bảng ánh xạ Single Source of Truth

| Miền dữ liệu | Nguồn chính thức duy nhất (Relative Path) | Phase sở hữu | Ghi chú |
| :--- | :--- | :---: | :--- |
| Quy trình phiên làm việc AI | [../AGENTS.md](../AGENTS.md) | `P0` | Bắt buộc đọc đầu tiên mỗi phiên |
| Trạng thái Phase & tiến độ dự án | [../PROJECT_STATUS.yaml](../PROJECT_STATUS.yaml) | `P0`–`P12` | Cập nhật cuối mỗi phiên làm việc |
| Lịch sử thay đổi phiên bản | [../CHANGELOG.md](../CHANGELOG.md) | `P0`–`P12` | Ghi nhận mọi mốc phát hành |
| Điều lệ, định danh & phạm vi dự án | [PROJECT_CHARTER.md](PROJECT_CHARTER.md) | `P0` | Xác định IN/OUT OF SCOPE |
| Kiến trúc hệ thống & ranh giới kỹ thuật | [ARCHITECTURE.md](ARCHITECTURE.md) | `P0` | Bao gồm Script QA, Originality, Audio, Handoff |
| Lộ trình tổng thể P0–P12 | [ROADMAP.md](ROADMAP.md) | `P0` | 9 trường bắt buộc cho từng Phase |
| Chính sách Gate & phê duyệt | [APPROVAL_POLICY.md](APPROVAL_POLICY.md) | `P0` | 3 hệ thống Gate & 10 trạng thái |
| Quy chuẩn ID & phiên bản | [NAMING_VERSIONING.md](NAMING_VERSIONING.md) | `P0` | ID bất biến & 5 loại version |
| Chính sách kiểm soát thay đổi | [CHANGE_POLICY.md](CHANGE_POLICY.md) | `P0` | Quy trình sửa tài sản `LOCKED` |
| Nhật ký quyết định dự án | [DECISION_LOG.md](DECISION_LOG.md) | `P0`–`P12` | Tách rõ `PRODUCER_DECISION` vs `PROPOSED` |
| Sổ đăng ký rủi ro | [RISK_REGISTER.md](RISK_REGISTER.md) | `P0`–`P12` | Theo dõi rủi ro kỹ thuật & vận hành |
| Báo cáo kiểm toán tài liệu gốc | [SOURCE_AUDIT.md](SOURCE_AUDIT.md) | `P0` | Audit read-only ZIP & skill `/vu-tru-cu-luon` |
| Vòng phản hồi cải tiến sáng tạo | [CREATIVE_FEEDBACK_LOOP.md](CREATIVE_FEEDBACK_LOOP.md) | `P0.1` (vận hành `P12`) | Luồng `P12 -> P1..P9` với 8 trường dữ liệu & khóa Change Control |
| Dữ liệu lịch sử hiệu suất tiền-CLSA | [../12-analytics/historical-baseline/BASELINE-COMPARISON.md](../12-analytics/historical-baseline/BASELINE-COMPARISON.md) | `P0.1` (tham khảo `P1/P3/P4/P5`) | Snapshot YouTube Studio *Bựa Bank* & *Thầy Lang Bác Tám* |
| Baseline sáng tạo đầu vào | [../01-creative-dna/CREATIVE_BASELINE.md](../01-creative-dna/CREATIVE_BASELINE.md) | `P0` | Baseline gốc từ Executive Producer |
| Bộ Creative Bible v1.0 (Creative DNA) | [../01-creative-dna/README.md](../01-creative-dna/README.md) | `P1` | Gồm 8 tài liệu cốt lõi (`BRAND_IDENTITY`, `AUDIENCE_PROFILE`, `COMEDY_DNA`, `DIALOGUE_STYLE_GUIDE`, `STORYTELLING_PRINCIPLES`, `CONTENT_PILLARS`, `ANTI_AI_SLOP`, `HISTORICAL_LESSONS`) + `calibration/` |
| Sổ đăng ký nhân vật & role mapping | [../13-registry/characters.yaml](../13-registry/characters.yaml) | `P0` (mở rộng ở `P2`) | 7 nhân vật lõi `CL-CHR-001`..`007` |
| Sổ đăng ký series & tuyến nội dung | [../13-registry/series.yaml](../13-registry/series.yaml) | `P0` (mở rộng ở `P3`) | `CL-SER-001` và `CL-ARC-001`..`005` |
| Sổ đăng ký tập phim | [../13-registry/episodes.yaml](../13-registry/episodes.yaml) | `P10`–`P12` | Hiện rỗng hợp lệ tại P0 |
| Sổ đăng ký giọng nói | [../13-registry/voices.yaml](../13-registry/voices.yaml) | `P6` | Hiện rỗng hợp lệ tại P0 |
| Sổ đăng ký âm nhạc (BGM) | [../13-registry/music.yaml](../13-registry/music.yaml) | `P7` | Hiện rỗng hợp lệ tại P0 |
| Sổ đăng ký hiệu ứng âm thanh (SFX) | [../13-registry/sfx.yaml](../13-registry/sfx.yaml) | `P8` | Hiện rỗng hợp lệ tại P0 |
| Công cụ kiểm tra kỹ thuật (phase-aware) | [../16-tools/validate_workspace.py](../16-tools/validate_workspace.py) | `P0.1` | Kiểm tra chung (12 hạng mục) + kiểm tra riêng theo Phase |
| Bộ kiểm thử hồi quy validator (`T01`–`T12`) | [../16-tools/test_validation_regression.py](../16-tools/test_validation_regression.py) | `P0.2` | Chạy trên bản sao tạm, không sửa trạng thái dự án thật |
| Hồ sơ review Phase P0 (`APPROVED`) | [../17-reviews/P0/REVIEW-INDEX.md](../17-reviews/P0/REVIEW-INDEX.md) | `P0` | Đã phê duyệt trên `CLSA-P0-REVIEW-v1.2.zip` — giữ nguyên bất biến |
| Hồ sơ review Phase P1 (`WAITING_APPROVAL`) | [../17-reviews/P1/REVIEW-INDEX.md](../17-reviews/P1/REVIEW-INDEX.md) | `P1` | Điểm vào đọc nghiệm thu P1 gồm [../17-reviews/P1/PRODUCER-READ-FIRST.md](../17-reviews/P1/PRODUCER-READ-FIRST.md) |

---

## 2. Quy tắc xử lý xung đột nguồn

1. Nếu một tài liệu mô tả (ví dụ `README.md` hoặc báo cáo tóm tắt) khác với file SSOT tương ứng trong bảng trên, **file SSOT là nguồn có hiệu lực cao hơn** và tài liệu mô tả phải được cập nhật đồng bộ.
2. Nếu có xung đột giữa tài liệu tham chiếu bên ngoài (`vn-shorts-studio-pro-v1.0.0.zip` hoặc skill `/vu-tru-cu-luon`) với quyết định của Executive Producer trong [PROJECT_CHARTER.md](PROJECT_CHARTER.md) / [DECISION_LOG.md](DECISION_LOG.md), **quyết định của Executive Producer luôn ưu tiên cao nhất** và xung đột phải được ghi nhận trong [SOURCE_AUDIT.md](SOURCE_AUDIT.md).
