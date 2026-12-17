# 05-voice-studio — Casting, Voice Profile, Phát âm & Diễn xuất Giọng

- **Mục đích:** Quản lý quy trình casting (`casting/`), hồ sơ giọng theo nhân vật (`profiles/`), từ điển phiên âm tiếng Việt (`pronunciation/`), chuẩn chỉ đạo cảm xúc (`emotions/`) và mẫu tham chiếu (`references/`).
- **Phạm vi trách nhiệm:** Thiết kế lớp quản lý giọng nói tách biệt nhà cung cấp (ưu tiên ElevenLabs), đảm bảo đồng nhất giọng đọc và phát âm tự nhiên.
- **Input:** `02-universe/characters/`, `04-script-studio/`, [../13-registry/characters.yaml](../13-registry/characters.yaml), tham chiếu trong [../00-governance/SOURCE_AUDIT.md](../00-governance/SOURCE_AUDIT.md).
- **Output:** Voice Profiles `CL-VO-*` đã nghe duyệt, từ điển phiên âm TTS, cập nhật [../13-registry/voices.yaml](../13-registry/voices.yaml).
- **Phase sở hữu:** `P6` (hiện tại ở P0 không gọi API, không casting, không lưu key).
- **Điều kiện được phép thay đổi:** Chỉ triển khai sau khi `P2`, `P4` được `APPROVED` và có phê duyệt ngân sách thử nghiệm voice từ Executive Producer.
- **Liên kết tới nguồn dữ liệu chính thức:** [../13-registry/voices.yaml](../13-registry/voices.yaml), [../13-registry/characters.yaml](../13-registry/characters.yaml), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).
