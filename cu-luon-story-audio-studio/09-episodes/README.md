# 09-episodes — Quản lý Vòng đời Sản xuất Từng Tập Phim

- **Mục đích:** Tổ chức hồ sơ sản xuất cho từng tập phim (`CL-EP-NNNN`) theo 4 chặng vòng đời: đang phát triển (`development/`), đang sản xuất âm thanh (`production/`), đã hoàn thành (`completed/`) và lưu trữ (`archived/`).
- **Phạm vi trách nhiệm:** Quản lý trọn gói kịch bản sạch, kịch bản TTS, phụ đề hiển thị, stems, timing metadata, final master và báo cáo QA cho từng tập mà không làm hỏng các tập đã hoàn thành.
- **Input:** Ý tưởng đã duyệt từ `03-story-engine/`, chuẩn viết từ `04-script-studio/`, chuẩn âm thanh từ `05`–`08`.
- **Output:** Hồ sơ tập phim hoàn chỉnh kèm revision (`CL-EP-NNNN-rX`) và cập nhật [../13-registry/episodes.yaml](../13-registry/episodes.yaml).
- **Phase sở hữu:** `P10` (Pilot Episode) và `P11` (Production System).
- **Điều kiện được phép thay đổi:** Không viết tập phim tại P0; tập trong `completed/` không bị sửa tự động khi cập nhật Voice hay Character Bible (xem [../00-governance/CHANGE_POLICY.md](../00-governance/CHANGE_POLICY.md)).
- **Liên kết tới nguồn dữ liệu chính thức:** [../13-registry/episodes.yaml](../13-registry/episodes.yaml), [../00-governance/NAMING_VERSIONING.md](../00-governance/NAMING_VERSIONING.md), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).
