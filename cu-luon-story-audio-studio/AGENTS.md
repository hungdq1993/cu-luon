# AGENTS.md — Quy Trình Tiếp Nối Phiên Làm Việc AI (AI Session Continuity)

Tài liệu này là điểm khởi đầu bắt buộc cho **mọi AI agent** khi mở workspace `cu-luon-story-audio-studio` trong một phiên làm việc mới. Mục tiêu là đảm bảo tính liên tục, nhất quán và khả năng chuyển đổi giữa nhiều nhà cung cấp AI mà **không phụ thuộc vào lịch sử chat**.

---

## 1. Thứ tự đọc bắt buộc đầu mỗi phiên làm việc

Trước khi phân tích, đề xuất hoặc chỉnh sửa bất kỳ file nào, AI **phải đọc tuần tự 6 nhóm tài liệu sau**:

1. [AGENTS.md](AGENTS.md) *(tài liệu này — quy tắc vận hành và ranh giới)*
2. [PROJECT_STATUS.yaml](PROJECT_STATUS.yaml) *(trạng thái hiện tại của toàn bộ Phase P0–P12)*
3. [00-governance/SOURCE_OF_TRUTH.md](00-governance/SOURCE_OF_TRUTH.md) *(bản đồ nguồn dữ liệu chính thức duy nhất)*
4. [00-governance/DECISION_LOG.md](00-governance/DECISION_LOG.md) *(các quyết định đã được chốt hoặc đang chờ duyệt)*
5. **Tài liệu Phase đang thực hiện** trong [00-governance/ROADMAP.md](00-governance/ROADMAP.md) và module sở hữu tương ứng
6. **Review report gần nhất có liên quan**, hiện tại là [17-reviews/P0/REVIEW-INDEX.md](17-reviews/P0/REVIEW-INDEX.md) và [17-reviews/P0/P0-QA-REPORT.md](17-reviews/P0/P0-QA-REPORT.md)

---

## 2. Ranh giới dự án & Hệ thống downstream

- **CLSA (`cu-luon-story-audio-studio`)** là hệ thống **upstream Story & Audio Studio** cho IP **Vũ Trụ Cu Lươn** (Series chính: *Xóm Ai Cũng Khôn*).
- **IN SCOPE:** Phát triển định hướng sáng tạo, quản lý vũ trụ, tính cách/quan hệ nhân vật, nghiên cứu trend & ý tưởng, viết và kiểm định kịch bản, voice casting/direction, music/SFX direction, mixing/mastering, QA, quản lý asset, bàn giao dữ liệu cho animation, analytics và cải tiến liên tục.
- **OUT OF SCOPE:** Vẽ nhân vật, rigging, phát triển IK, animation, render video, render thumbnail, đăng video, xây dựng website quản trị hoặc SaaS.
- **Downstream Animation Studio:** Hệ thống dựng hình/render video độc lập dựa trên skill `/vu-tru-cu-luon` (tham chiếu trong [00-governance/SOURCE_AUDIT.md](00-governance/SOURCE_AUDIT.md) và [11-handoff/README.md](11-handoff/README.md)). Tuyệt đối không tạo lại hệ thống animation hoặc copy mã nguồn plugin vào workspace này.

---

## 3. Quy tắc vận hành bắt buộc (Hard Rules)

1. **Không dựa vào trí nhớ chat** để thay thế dữ liệu chính thức trong workspace.
2. **Không tự ý thay đổi phạm vi (scope)** đã chốt trong [00-governance/PROJECT_CHARTER.md](00-governance/PROJECT_CHARTER.md).
3. **Không bỏ qua quyết định đã duyệt** trong [00-governance/DECISION_LOG.md](00-governance/DECISION_LOG.md).
4. **Không tự nhận công việc đã hoàn thành hoặc tự phê duyệt Phase:** Trạng thái `INTERNAL_QA_PASS` không phải là `APPROVED`. Chỉ Executive Producer có quyền chuyển sang `APPROVED` hoặc `LOCKED` (xem [00-governance/APPROVAL_POLICY.md](00-governance/APPROVAL_POLICY.md)).
5. **Không tự suy đoán file hoặc dữ liệu không tồn tại:** Nếu thiếu dữ liệu, gắn nhãn `UNKNOWN` hoặc `BLOCKED` và báo cáo trung thực.
6. **Không tự khóa tài sản (`LOCKED`)** và không ghi đè phiên bản đã duyệt (xem [00-governance/CHANGE_POLICY.md](00-governance/CHANGE_POLICY.md)).
7. **Không che giấu lỗi, xung đột hay mục chưa kiểm chứng:** Mọi vấn đề phải được ghi nhận trong QA report và [17-reviews/P0/KNOWN-ISSUES.md](17-reviews/P0/KNOWN-ISSUES.md) (hoặc bản tương ứng của Phase hiện tại).
8. **Không tự ý chuyển sang Phase kế tiếp** khi Phase hiện tại chưa được Executive Producer phê duyệt.

---

## 4. An toàn bảo mật & Kiểm soát chi phí

- Không bao giờ ghi API key, token, secret hoặc nội dung `~/.elevenlabs_api_key` vào Markdown, YAML, JSON, code, log hoặc review ZIP.
- Không tự ý gọi ElevenLabs API, tạo voice/nhạc/SFX, hoặc chạy dịch vụ phát sinh chi phí khi chưa có phê duyệt và ngân sách từ Executive Producer.
- Không tạo remote repository, không push lên remote, không triển khai hạ tầng bên ngoài.

---

## 5. Checklist bắt buộc khi kết thúc phiên làm việc

Trước khi kết thúc phiên hoặc bàn giao kết quả, AI phải thực hiện đầy đủ 5 bước:

1. **Cập nhật trạng thái** trong [PROJECT_STATUS.yaml](PROJECT_STATUS.yaml).
2. **Cập nhật lịch sử thay đổi** trong [CHANGELOG.md](CHANGELOG.md) nếu có thay đổi thực tế.
3. **Ghi nhận vấn đề tồn tại** (lỗi, xung đột, giới hạn chưa kiểm chứng) trong `KNOWN-ISSUES.md` của Phase hoặc [00-governance/RISK_REGISTER.md](00-governance/RISK_REGISTER.md).
4. **Ghi nhận bước tiếp theo rõ ràng** trong `PROJECT_STATUS.yaml` và báo cáo phiên.
5. **Chạy kiểm tra kỹ thuật** bằng `python3 16-tools/validate_workspace.py` và liệt kê chính xác các file đã tạo/chỉnh sửa trong báo cáo.
