# OPEN QUESTIONS — TRẠNG THÁI CHỐT ĐỊNH HƯỚNG (CẬP NHẬT P0.1)

Toàn bộ 5 câu hỏi mở từ bản review P0 `v1.0` đã được **Executive Producer** ban hành định hướng chính thức trong chỉ đạo **CLSA-P0.1 — FOUNDATION REWORK** ngày `2026-12-17` và ghi nhận vào [../../00-governance/DECISION_LOG.md](../../00-governance/DECISION_LOG.md) (`CL-DEC-011`..`CL-DEC-015`).

---

| Mã | Câu hỏi gốc (v1.0) | Quyết định chính thức của Executive Producer (P0.1) | Trạng thái | Mã QĐ |
| :-: | :--- | :--- | :---: | :---: |
| **Q1** | Chọn baseline tham chiếu giữa `vn-shorts-studio-pro-v1.0.0.zip` (15/12) và skill `/vu-tru-cu-luon` cục bộ (16/12) | Tham chiếu **cả ZIP và skill cục bộ**; kiểm chứng từng quy tắc ở Phase tương ứng (chưa khóa sớm tại P0). | `RESOLVED` | `CL-DEC-011` |
| **Q2** | Xác nhận ranh giới CLSA so với skill `/vu-tru-cu-luon` | **CLSA phụ trách Story + Audio** (upstream); **Animation Studio là hệ thống downstream độc lập** liên thông qua `11-handoff/`. | `RESOLVED` | `CL-DEC-012` |
| **Q3** | Hướng chuẩn hóa tên vai (`bo_lun` vs `bo_le`, `me_le` vs `me_ngheo`) | Áp dụng mô hình 4 lớp: **Permanent ID + display name + animation role + legacy aliases** (chuẩn hóa `CL-CHR-002`: `Bố Lé` / `Bố Lùn` / `bo_lun` / `bo_le`; không sửa source animation downstream). | `RESOLVED` | `CL-DEC-013` |
| **Q4** | Hướng xử lý xung đột LUFS, BGM, audio mix | **LUFS, BGM, audio mix được kiểm chứng tại Phase P9** (giữ nguyên trạng thái tham chiếu tại P0–P8). | `RESOLVED` | `CL-DEC-014` |
| **Q5** | Quy ước đường dẫn xuất thành phẩm | **Đường dẫn xuất được cấu hình linh hoạt** (qua `CLSA_EXPORT_OUTPUT_DIR` trong `.env.example` / config chạy), tuyệt đối **không hardcode đường dẫn máy cá nhân**. | `RESOLVED` | `CL-DEC-015` |

---

## Câu hỏi mở mới tại P0.1
- **Không có câu hỏi mở mới chặn Phase P0.** Sau khi Executive Producer và Creative Director nghiệm thu `CLSA-P0-REVIEW-v1.1.zip` (`P0 = APPROVED`), dự án sẵn sàng chuyển sang **Phase P1 — Creative DNA**.
