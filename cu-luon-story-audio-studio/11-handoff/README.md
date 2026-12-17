# 11-handoff — Hợp đồng & Gói Bàn giao sang Animation Studio

- **Mục đích:** Quản lý hợp đồng dữ liệu (`contracts/`), manifest bàn giao (`manifests/`) và gói dữ liệu xuất sang hệ thống animation độc lập (`/vu-tru-cu-luon`) (`packages/`).
- **Phạm vi trách nhiệm:** Đảm bảo ranh giới sạch giữa CLSA (upstream Story & Audio Studio) và hệ thống animation/render video (downstream), bao gồm 20 trường dữ liệu dự kiến và adapter ánh xạ `CL-CHR-*` -> `animation_role` / `META.timeline` / `META.events`.
- **Input:** Kịch bản đã qua `SC-G5`, audio master + stems + word timestamps đã qua QA tại `08-audio-production/` và `09-episodes/`, đánh giá tương thích tại [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md).
- **Output:** Hợp đồng bàn giao JSON Schema (P9), manifest bàn giao theo tập và gói dữ liệu đã qua integration test (P10–P11).
- **Phase sở hữu:** `P9` (hợp đồng), `P10`–`P11` (manifest & gói bàn giao thực tế).
- **Điều kiện được phép thay đổi:** Tại P0 chỉ xác lập ranh giới; không tuyên bố tương thích hoàn toàn trước khi có integration test thực tế với hệ thống `/vu-tru-cu-luon` ở P10.
- **Liên kết tới nguồn dữ liệu chính thức:** [../00-governance/ARCHITECTURE.md](../00-governance/ARCHITECTURE.md), [../00-governance/SOURCE_AUDIT.md](../00-governance/SOURCE_AUDIT.md), [../13-registry/characters.yaml](../13-registry/characters.yaml).
