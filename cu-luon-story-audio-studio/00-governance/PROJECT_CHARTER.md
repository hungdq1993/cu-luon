# PROJECT CHARTER — CU LUON — STORY & AUDIO STUDIO

- **Document Version:** `1.0`
- **Owner Phase:** `P0`
- **Status:** `WAITING_APPROVAL`
- **Provenance:** `PRODUCER_DECISION`

---

## 1. Định danh dự án (Project Identity)

| Hạng mục | Nội dung chính thức | Phân loại nguồn |
| :--- | :--- | :--- |
| **Project Name** | CU LUON — STORY & AUDIO STUDIO | `PRODUCER_DECISION` |
| **Project Slug** | `cu-luon-story-audio-studio` | `PRODUCER_DECISION` |
| **Project Code** | `CLSA` | `PRODUCER_DECISION` |
| **Brand** | VŨ TRỤ CU LƯƠN | `PRODUCER_DECISION` |
| **Main Series** | `CL-SER-001` — XÓM AI CŨNG KHÔN | `PRODUCER_DECISION` |
| **Market** | Việt Nam | `PRODUCER_DECISION` |
| **Primary Platform** | YouTube Shorts | `PRODUCER_DECISION` |
| **Language** | Tiếng Việt | `PRODUCER_DECISION` |
| **Primary Audience** | Dự kiến 18–34 tuổi | `PRODUCER_DECISION` |
| **Content Category** | Vietnamese Animated Comedy Sitcom | `PRODUCER_DECISION` |

### Định vị sáng tạo (Creative Positioning)
Hoạt hình hài châm biếm những chuyện đời thường, thói khôn vặt, sĩ diện, mặc cả, nhờ vả và tính toán trong gia đình và đời sống xã hội Việt Nam.

### Core Creative Premise
> *"Những chuyện nhỏ bằng cái móng tay nhưng cả xóm tính toán như đang làm ăn bạc tỷ."*

### Brand Slogan dự kiến
> *"Cả xóm ai cũng khôn, thế ai chịu thiệt?"*

> **Lưu ý kiểm chứng thị trường:** Định hướng trên do Executive Producer lựa chọn để xây dựng và kiểm chứng qua các tập thử nghiệm (Pilot & Analytics). Dự án **không tự tuyên bố** đây là ngách đã được thị trường xác nhận thành công.

---

## 2. Cơ cấu tổ chức & Phân quyền (Project Organization)

| Vai trò | Chủ thể | Quyền hạn & Trách nhiệm |
| :--- | :--- | :--- |
| **Executive Producer** | Người dùng | Phê duyệt định hướng; phê duyệt từng Phase; phê duyệt và khóa tài sản chính thức (`APPROVED`/`LOCKED`); quyết định ngân sách; quyết định thay đổi phạm vi. |
| **Creative Director & Solution Architect** | AI cố vấn bên ngoài do Executive Producer chỉ định | Thiết kế kiến trúc; ban hành yêu cầu; review sản phẩm; phát hiện rủi ro; yêu cầu sửa lỗi; đề xuất nghiệm thu. |
| **Production AI** | AI thực thi trong workspace | Đọc yêu cầu; kiểm tra dữ liệu đầu vào; triển khai đúng phạm vi; tự QA/QC; cung cấp bằng chứng; đóng gói bàn giao; sửa lỗi theo yêu cầu review. |

### Giới hạn quyền của Production AI
- **Không** có quyền tự phê duyệt Phase hoặc chuyển trạng thái sang `APPROVED`/`LOCKED`.
- **Không** tự ý thay đổi quyết định đã được duyệt.
- **Không** tự ý mở rộng hoặc thu hẹp phạm vi dự án.

---

## 3. Phạm vi dự án (Project Scope)

### 3.1. IN SCOPE (23 hạng mục chính thức)
1. Creative Direction
2. Universe Management
3. Character Personality
4. Character Relationships
5. Vietnamese Comedy Writing
6. Story Development
7. Trend Research
8. Idea Management
9. Scriptwriting
10. Script Verification
11. Dialogue Writing
12. Voice Casting
13. Voice Direction
14. Music Direction
15. Sound Design
16. Sound Effects
17. Audio Mixing
18. Audio Mastering
19. Quality Assurance
20. Asset Management
21. Animation Handoff
22. Audience Analytics
23. Continuous Improvement

### 3.2. OUT OF SCOPE (Ngoài phạm vi)
- Character Drawing
- Character Rigging
- IK Development
- Animation
- Video Rendering
- Thumbnail Rendering
- Video Publishing
- Xây dựng website quản trị
- Xây dựng SaaS

### 3.3. Quan hệ với hệ thống Animation độc lập
CLSA là hệ thống **upstream** chuyên phát triển câu chuyện, kịch bản và âm thanh hoàn chỉnh để cung cấp dữ liệu đầu vào cho hệ thống animation độc lập hiện có (dựa trên skill `/vu-tru-cu-luon`). CLSA **không tạo lại** hệ thống animation và không sao chép mã nguồn plugin animation vào workspace này. Chi tiết ranh giới xem tại [ARCHITECTURE.md](ARCHITECTURE.md) và [SOURCE_AUDIT.md](SOURCE_AUDIT.md).
