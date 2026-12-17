# STORY ENGINE REGRESSION & TARGETED TESTS REPORT (`T01`–`T24` — P3.1)

- **Công cụ thực thi:** `16-tools/story_engine_checks.py` *(chạy thật, không hardcode PASS)*
- **Nhãn dữ liệu kiểm thử:** `SIMULATED_TEST_DATA` *(tách biệt hoàn toàn khỏi dữ liệu lịch sử thật)*
- **Kiểm tra kho Idea Cards:** `60` Permanent IDs duy nhất (`CL-IDEA-0001`..`0060`), `schema_errors = 0`.
- **Minh bạch giới hạn:** Internal Originality hiện sử dụng chuẩn hóa `CM-ID` + so khớp cấu trúc + Jaccard từ vựng; **chưa phải** semantic AI detection -> các ca nghi vấn đồng nghĩa khác từ vựng được chuyển `EDITORIAL_REVIEW_REQUIRED`.

| Test | Input | Expected Result | Actual Result | Evidence | Trạng thái | Giới hạn còn tồn tại |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- |
| `T01` | Cùng chủ đề, khác câu chuyện | ALLOW + LEVEL_1_SAME_TOPIC_ALLOWED | `ALLOW ['LEVEL_1_SAME_TOPIC_ALLOWED']` | `check_internal_originality_pair()` | **PASS** | Phụ thuộc đặt tên topic nhất quán |
| `T02` | Đổi bối cảnh nhưng giữ nguyên twist | WARN_OR_REJECT + RESKINNED_LOCATION_SAME_TWIST | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE', 'RESKINNED_LOCATION_SAME_TWIST', 'LEVEL_4_SAME_MECHANISM_AND_TWIST']` | `check_internal_originality_pair()` | **PASS** | Chưa bắt được twist diễn đạt khác hoàn toàn từ vựng |
| `T03` | Đổi nhân vật nhưng giữ nguyên punchline | WARN_OR_REJECT + RESKINNED_CHARACTER_SAME_PUNCHLINE | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE', 'RESKINNED_CHARACTER_SAME_PUNCHLINE']` | `check_internal_originality_pair()` | **PASS** | Dựa trên ngưỡng Jaccard >= 0.40 |
| `T04` | Diễn đạt lại cùng một câu chốt | WARN_OR_REJECT + LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE']` | `check_internal_originality_pair()` | **PASS** | Chỉ bắt paraphrase có chồng từ vựng |
| `T05` | Bố Lé thua liên tục 5 tập | WARN_BO_LE_LOSING_STREAK_5 | `['WARN_BO_LE_LOSING_STREAK_5']` | `check_series_variety_window(w=5)` | **PASS** | Ngưỡng 5 tập là đề xuất biên tập |
| `T06` | Cu Lươn chốt câu liên tục 10 tập | WARN_CU_LUON_PUNCHLINE_STREAK_10 | `['WARN_CU_LUON_PUNCHLINE_STREAK_10']` | `check_series_variety_window(w=10)` | **PASS** | Ngưỡng 10 tập là đề xuất biên tập |
| `T07` | Lặp lại liên tục chuyện tiền nong | WARN_FINANCIAL_TOPIC_OVERUSE | `['WARN_FINANCIAL_TOPIC_OVERUSE (5/5)']` | `check_series_variety_window(w=5)` | **PASS** | Ngưỡng >60% là đề xuất biên tập |
| `T08` | Trend đã hết hạn (status=EXPIRED) | BLOCK | `blocked=True` | `Trend lifecycle gate` | **PASS** | Cần cập nhật ngày hết hạn định kỳ bằng tay |
| `T09` | Nguồn nghiên cứu không xác minh được | INSUFFICIENT_RELEVANT_EVIDENCE + requires_human_review=True | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | `assess_external_originality()` | **PASS** | Không tự thay thế kiểm tra thủ công |
| `T10` | Ý tưởng không có người thắng (winner=None) | VALID (0 errors) | `errors=[]` | `validate_idea_card_schema()` | **PASS** | Chỉ kiểm kiểu dữ liệu |
| `T11` | Ý tưởng chỉ có 1 nhân vật | VALID (0 errors) | `errors=[]` | `validate_idea_card_schema()` | **PASS** | Cần biên tập xác nhận sức hút 1 vai |
| `T12` | Ý tưởng có nhiều người cùng thắng (list) | VALID (0 errors) | `errors=[]` | `validate_idea_card_schema()` | **PASS** | Chỉ kiểm kiểu dữ liệu |
| `T13` | Bố Lé nằm trong danh sách nhiều người thua liên tục 5 tập | WARN_BO_LE_LOSING_STREAK_5 | `['WARN_BO_LE_LOSING_STREAK_5']` | `as_char_set() membership check` | **PASS** | Cần nhập đúng mã CL-CHR-002 |
| `T14` | Cu Lươn cùng người khác sở hữu punchline liên tục 10 tập | WARN_CU_LUON_PUNCHLINE_STREAK_10 | `['WARN_CU_LUON_PUNCHLINE_STREAK_10']` | `as_char_set() membership check` | **PASS** | Cần nhập đúng mã CL-CHR-001 |
| `T15` | Mẹ Lé cùng người khác chốt câu quá thường xuyên (4/5) | WARN_ME_LE_ENDING_OVERUSE | `['WARN_ME_LE_ENDING_OVERUSE (4/5)']` | `as_char_set() membership check` | **PASS** | Ngưỡng >60% là đề xuất biên tập |
| `T16` | 5 tập về COD, lãi suất, khuyến mãi, hoàn tiền, mặc cả (không có chữ 'tiền' trong topic) | WARN_FINANCIAL_TOPIC_OVERUSE (5/5) | `['WARN_FINANCIAL_TOPIC_OVERUSE (5/5)']; fin_count=5` | `FINANCIAL_TAXONOMY` | **PASS** | Cần mở rộng thêm thuật ngữ mới nếu phát sinh |
| `T17` | Cùng cơ chế hài (CM-02) nhưng khác tình huống | ALLOW + LEVEL_3_SAME_MECHANISM | `ALLOW ['LEVEL_3_SAME_MECHANISM']` | `check_internal_originality_pair()` | **PASS** | Chỉ cảnh báo ở mức Series Variety nếu lặp liên tiếp |
| `T18` | Cùng tình huống nhưng khác cơ chế | ALLOW + LEVEL_2_SAME_SITUATION (không kết luận sao chép) | `ALLOW ['LEVEL_2_SAME_SITUATION']` | `check_internal_originality_pair()` | **PASS** | Cần biên tập xem góc khai thác có đủ mới |
| `T19` | Hai punchline cùng ý nghĩa nhưng khác phần lớn từ vựng | EDITORIAL_REVIEW_REQUIRED | `EDITORIAL_REVIEW_REQUIRED ['EDITORIAL_REVIEW_REQUIRED_POTENTIAL_PARAPHRASE']` | `check_internal_originality_pair()` | **PASS** | Không có semantic AI; bắt buộc biên tập đọc duyệt |
| `T20` | Nguồn đối chiếu video không liên quan R0 | can_claim_low_risk=False + INSUFFICIENT_RELEVANT_EVIDENCE | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | `assess_external_originality()` | **PASS** | Cần truy vấn lại bằng từ khóa tốt hơn hoặc Human Review |
| `T21` | Chỉ có metadata (METADATA_ONLY) cho nguồn R2 | can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW | `{'risk_level': 'UNVERIFIED_METADATA_ONLY', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | `assess_external_originality()` | **PASS** | Phải đọc transcript hoặc xem video mới xác nhận được |
| `T22` | Cùng CM-ID (CM-02) nhưng khác cách viết mô tả | Nhận diện đúng LEVEL_3_SAME_MECHANISM | `ALLOW ['LEVEL_3_SAME_MECHANISM']` | `extract_cm_id()` | **PASS** | Yêu cầu ghi mã CM-XX trong trường comedy_mechanism |
| `T23` | Hai ý tưởng cùng có twist=None | ALLOW (không coi trùng twist) | `ALLOW []` | `check_internal_originality_pair()` | **PASS** | Đảm bảo không báo lỗi giả cho tập không twist |
| `T24` | Dữ liệu thiếu bằng chứng liên quan (chỉ có R1) | status=INSUFFICIENT_RELEVANT_EVIDENCE + risk_level=UNVERIFIED | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | `assess_external_originality()` | **PASS** | Cần bổ sung khảo sát trước sản xuất |

- **Tổng hợp:** `24/24 PASS`.
