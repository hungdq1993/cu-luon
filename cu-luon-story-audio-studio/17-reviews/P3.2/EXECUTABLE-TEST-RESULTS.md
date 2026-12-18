# EXECUTABLE TEST RESULTS — BẰNG CHỨNG THỰC THI THẬT (P3.2 — FIX 04)

- **Ngày chạy:** `2026-12-18`
- **Nguyên tắc Executable QA:** `16-tools/validate_workspace.py` gọi trực tiếp `python3 16-tools/story_engine_checks.py --json-summary` qua `subprocess.run()`, kiểm tra `exit_code == 0`, kiểm tra tập ID `T01`–`T36` duy nhất, so sánh từng dòng `actual`/`status` và `real_data_metrics` giữa thực thi thật và báo cáo — **không** dùng việc đếm chuỗi `PASS` trong Markdown làm bằng chứng duy nhất.

## 1. Kết quả thực thi `16-tools/story_engine_checks.py` (`T01`–`T36` + 60 cards / 1.770 cặp)
- **Idea Cards thật:** `60` (`schema_errors=0`) | **Cặp đã quét:** `1770` (`PUBLISHED=0`, `UNPRODUCED=60`).
- **Targeted & External Originality Regression Tests:** **`36/36` PASS** (`T01`–`T24` cốt lõi + `T25`–`T36` External Originality strict whitelist & structured verdict, `0` ID trùng, `0` ID thiếu).

| Mã | Tình huống kiểm thử | Kỳ vọng | Kết quả thực tế | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| `T01` | Cùng chủ đề, khác câu chuyện | ALLOW + LEVEL_1_SAME_TOPIC_ALLOWED | `ALLOW ['LEVEL_1_SAME_TOPIC_ALLOWED']` | **PASS** |
| `T02` | Đổi bối cảnh nhưng giữ nguyên twist | WARN_OR_REJECT + RESKINNED_LOCATION_SAME_TWIST | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE', 'RESKINNED_LOCATION_SAME_TWIST', 'LEVEL_4_SAME_MECHANISM_AND_TWIST']` | **PASS** |
| `T03` | Đổi nhân vật nhưng giữ nguyên punchline | WARN_OR_REJECT + RESKINNED_CHARACTER_SAME_PUNCHLINE | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE', 'RESKINNED_CHARACTER_SAME_PUNCHLINE']` | **PASS** |
| `T04` | Diễn đạt lại cùng một câu chốt | WARN_OR_REJECT + LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE | `WARN_OR_REJECT ['LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE']` | **PASS** |
| `T05` | Bố Lé thua liên tục 5 tập | WARN_BO_LE_LOSING_STREAK_5 | `['WARN_BO_LE_LOSING_STREAK_5']` | **PASS** |
| `T06` | Cu Lươn chốt câu liên tục 10 tập | WARN_CU_LUON_PUNCHLINE_STREAK_10 | `['WARN_CU_LUON_PUNCHLINE_STREAK_10']` | **PASS** |
| `T07` | Lặp lại liên tục chuyện tiền nong | WARN_FINANCIAL_TOPIC_OVERUSE | `['WARN_FINANCIAL_TOPIC_OVERUSE (5/5)']` | **PASS** |
| `T08` | Trend đã hết hạn (status=EXPIRED) | BLOCK | `blocked=True` | **PASS** |
| `T09` | Nguồn nghiên cứu không xác minh được | INSUFFICIENT_RELEVANT_EVIDENCE + requires_human_review=True | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T10` | Ý tưởng không có người thắng (winner=None) | VALID (0 errors) | `errors=[]` | **PASS** |
| `T11` | Ý tưởng chỉ có 1 nhân vật | VALID (0 errors) | `errors=[]` | **PASS** |
| `T12` | Ý tưởng có nhiều người cùng thắng (list) | VALID (0 errors) | `errors=[]` | **PASS** |
| `T13` | Bố Lé nằm trong danh sách nhiều người thua liên tục 5 tập | WARN_BO_LE_LOSING_STREAK_5 | `['WARN_BO_LE_LOSING_STREAK_5']` | **PASS** |
| `T14` | Cu Lươn cùng người khác sở hữu punchline liên tục 10 tập | WARN_CU_LUON_PUNCHLINE_STREAK_10 | `['WARN_CU_LUON_PUNCHLINE_STREAK_10']` | **PASS** |
| `T15` | Mẹ Lé cùng người khác chốt câu quá thường xuyên (4/5) | WARN_ME_LE_ENDING_OVERUSE | `['WARN_ME_LE_ENDING_OVERUSE (4/5)']` | **PASS** |
| `T16` | 5 tập về COD, lãi suất, khuyến mãi, hoàn tiền, mặc cả (không có chữ 'tiền' trong topic) | WARN_FINANCIAL_TOPIC_OVERUSE (5/5) | `['WARN_FINANCIAL_TOPIC_OVERUSE (5/5)']; fin_count=5` | **PASS** |
| `T17` | Cùng cơ chế hài (CM-02) nhưng khác tình huống | ALLOW + LEVEL_3_SAME_MECHANISM | `ALLOW ['LEVEL_3_SAME_MECHANISM']` | **PASS** |
| `T18` | Cùng tình huống nhưng khác cơ chế | ALLOW + LEVEL_2_SAME_SITUATION (không kết luận sao chép) | `ALLOW ['LEVEL_2_SAME_SITUATION']` | **PASS** |
| `T19` | Hai punchline cùng ý nghĩa nhưng khác phần lớn từ vựng | EDITORIAL_REVIEW_REQUIRED | `EDITORIAL_REVIEW_REQUIRED ['EDITORIAL_REVIEW_REQUIRED_POTENTIAL_PARAPHRASE']` | **PASS** |
| `T20` | Nguồn đối chiếu video không liên quan R0 | can_claim_low_risk=False + INSUFFICIENT_RELEVANT_EVIDENCE | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T21` | Chỉ có metadata (METADATA_ONLY) cho nguồn R2 | can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW | `{'risk_level': 'UNVERIFIED_METADATA_ONLY', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T22` | Cùng CM-ID (CM-02) nhưng khác cách viết mô tả | Nhận diện đúng LEVEL_3_SAME_MECHANISM | `ALLOW ['LEVEL_3_SAME_MECHANISM']` | **PASS** |
| `T23` | Hai ý tưởng cùng có twist=None | ALLOW (không coi trùng twist) | `ALLOW []` | **PASS** |
| `T24` | Dữ liệu thiếu bằng chứng liên quan (chỉ có R1) | status=INSUFFICIENT_RELEVANT_EVIDENCE + risk_level=UNVERIFIED | `{'risk_level': 'UNVERIFIED', 'status': 'INSUFFICIENT_RELEVANT_EVIDENCE', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T25` | External Originality với SOURCE_ACCESS_LIMITED cho nguồn R2 | can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW | `{'risk_level': 'UNVERIFIED_SOURCE_ACCESS_LIMITED', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T26` | External Originality với UNKNOWN cho nguồn R3 | can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW | `{'risk_level': 'UNVERIFIED_UNKNOWN', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T27` | External Originality với EMPTY ('', None, 'EMPTY') cho nguồn R2 | can_claim_low_risk=False + NEEDS_HUMAN_REVIEW cho cả 3 dạng EMPTY | `empty=NEEDS_HUMAN_REVIEW, none=NEEDS_HUMAN_REVIEW, str=NEEDS_HUMAN_REVIEW` | **PASS** |
| `T28` | External Originality với MISSING_EVIDENCE cho nguồn R2 | can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW | `{'risk_level': 'UNVERIFIED_MISSING_EVIDENCE', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T29` | Khai báo CONTENT_REVIEWED nhưng hit R2 thiếu bằng chứng đối chiếu nội dung | Cấm trả CONTENT_REVIEWED -> NEEDS_HUMAN_REVIEW + can_claim_low_risk=False | `{'risk_level': 'UNVERIFIED_MISSING_VERDICT_OR_EVIDENCE', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T30` | CONTENT_REVIEWED có đầy đủ bằng chứng cấu trúc và verdict DIFFERENT (schema mới) | status=CONTENT_REVIEWED + can_claim_low_risk=True + can_confirm_plot_different=True | `{'risk_level': 'REVIEWED_DIFFERENT', 'status': 'CONTENT_REVIEWED', 'can_claim_low_risk': True, 'can_confirm_plot_different': True, 'requires_human_review': False}` | **PASS** |
| `T31` | Reviewed nhưng trùng punchline | risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False + requires_human_review=True | `{'risk_level': 'HIGH_RISK', 'status': 'CONTENT_REVIEWED', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T32` | Reviewed nhưng trùng mechanism và twist | risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False + requires_human_review=True | `{'risk_level': 'HIGH_RISK', 'status': 'CONTENT_REVIEWED', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T33` | Thiếu comparison_verdict (tái hiện case false positive của Producer) | status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False + can_confirm_plot_different=False | `{'risk_level': 'UNVERIFIED_MISSING_VERDICT_OR_EVIDENCE', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T34` | Verdict DIFFERENT nhưng dữ liệu mâu thuẫn | risk_level=CONFLICTING_COMPARISON_DATA + status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False | `{'risk_level': 'CONFLICTING_COMPARISON_DATA', 'status': 'NEEDS_HUMAN_REVIEW', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T35` | Nhiều nguồn, một nguồn DIFFERENT và một nguồn DUPLICATE | risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False | `{'risk_level': 'HIGH_RISK', 'status': 'CONTENT_REVIEWED', 'can_claim_low_risk': False, 'can_confirm_plot_different': False, 'requires_human_review': True}` | **PASS** |
| `T36` | Nhiều nguồn liên quan có bằng chứng đầy đủ, nhất quán và thực sự DIFFERENT | risk_level=REVIEWED_DIFFERENT + status=CONTENT_REVIEWED + can_claim_low_risk=True + can_confirm_plot_different=True | `{'risk_level': 'REVIEWED_DIFFERENT', 'status': 'CONTENT_REVIEWED', 'can_claim_low_risk': True, 'can_confirm_plot_different': True, 'requires_human_review': False}` | **PASS** |

## 2. Xác minh bổ sung (Negative Tests & Full Workspace Validation)
- `python3 16-tools/validate_workspace.py --phase P3`: kiểm định toàn bộ `12/12 GENERAL` + `10/10 PHASE(P3)` gồm thực thi thật `story_engine_checks.py` (`P3_05`) và kiểm toán SSOT Mapping (`P3_10`).
- `python3 16-tools/test_validation_regression.py`: chạy `21/21` regression & negative tests (`T01`–`T12` phase guard/atomic manifest + `T13`–`T21` negative tests cho sai mapping, lặp dòng mapping, báo cáo giả/lặp ID, sửa cột `actual`/số liệu báo cáo, test thật fail dù Markdown ghi PASS, phá whitelist/verdict External Originality, và tự duyệt ứng viên).
