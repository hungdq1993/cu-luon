# 16-tools — Công cụ Kiểm tra & Đóng gói Nhẹ (Python 3)

- **Mục đích:** Cung cấp các script Python 3 nhẹ, phase-aware & atomic, chạy lại được để tự động kiểm tra tính toàn vẹn workspace (`validate_workspace.py`), đóng gói/kiểm chứng nguyên tử 9 bước (`build_review_package.py`) và chạy bộ regression test `T01`–`T12` trên bản sao tạm (`test_validation_regression.py`).
- **Phạm vi trách nhiệm:** Phân biệt kiểm định chung và kiểm định riêng theo Phase, báo rõ `NOT_IMPLEMENTED` cho Phase chưa có validator chuyên môn (không báo PASS giả), đảm bảo mọi bằng chứng kiểm tra kỹ thuật là kết quả chạy thật với exit code chuẩn.
- **Input:** Toàn bộ cấu trúc workspace `cu-luon-story-audio-studio/` và danh sách phụ thuộc tại [requirements.txt](requirements.txt).
- **Output:** Báo cáo kiểm tra (`17-reviews/<phase>/VALIDATION-RESULTS.txt`), `17-reviews/<phase>/FILE-MANIFEST.json`, kết quả regression test (`17-reviews/P0/REGRESSION-TEST-RESULTS.md`) và gói ZIP bàn giao đã kiểm chứng giải nén.
- **Phase sở hữu:** `P0` / `P0.1` (nền tảng phase-aware), mở rộng validator chuyên môn ở từng Phase `P1`–`P12`.
- **Điều kiện được phép thay đổi:** Khai báo rõ mọi thư viện ngoài trong [requirements.txt](requirements.txt); tuyệt đối không hardcode đường dẫn máy cá nhân, không sửa trạng thái dự án thật khi chạy test và không thêm code gọi API tốn phí.
- **Liên kết tới nguồn dữ liệu chính thức:** [validate_workspace.py](validate_workspace.py), [build_review_package.py](build_review_package.py), [test_validation_regression.py](test_validation_regression.py), [../00-governance/SOURCE_OF_TRUTH.md](../00-governance/SOURCE_OF_TRUTH.md).
