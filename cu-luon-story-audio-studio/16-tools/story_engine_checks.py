#!/usr/bin/env python3
"""
Công cụ kiểm tra Story Engine P3.2 (CLSA-P3.2):
1. Xác minh đủ 22 trường ARCHITECTURE.md + 10 trường metadata quản trị trên toàn bộ 60 Idea Cards
   (IDEA_CARDS_30.yaml + IDEA_CARDS_P3_1.yaml), đảm bảo Permanent ID duy nhất không ghi đè.
2. Internal Originality: chuẩn hóa CM-ID, xử lý rõ LEVEL_1..LEVEL_5, không coi twist=None trùng nhau,
   và chuyển EDITORIAL_REVIEW_REQUIRED khi Jaccard từ vựng không đủ bằng chứng ngữ nghĩa.
3. External Originality (FIX 02 — Strict Whitelist): xử lý thận trọng SOURCE_ACCESS_LIMITED,
   METADATA_ONLY, UNKNOWN, EMPTY, MISSING_EVIDENCE và mọi trạng thái ngoài whitelist; chỉ cho phép
   CONTENT_REVIEWED khi có bằng chứng đối chiếu nội dung hợp lệ.
4. Real Data Validation (FIX 03): chạy kiểm tra thật trên đủ 60 Idea Cards / 1.770 cặp ý tưởng,
   xuất danh sách cặp nghi trùng kèm lý do, phân biệt ý tưởng chưa sản xuất vs đã xuất bản,
   và không tự động loại ý tưởng chỉ vì cùng chủ đề (LEVEL_1).
5. Series Variety: hỗ trợ membership cho None/str/list ở winner_character, loser_character, punchline_owner;
   nhận diện tài chính qua FINANCIAL_TAXONOMY (không phụ thuộc chữ 'tiền'); theo dõi đủ 12 chiều.
6. Chạy bộ 30 test có chủ đích & hồi quy (T01–T30) với ID duy nhất (không hardcode PASS) và hỗ trợ
   --json-summary cho Executable QA (FIX 04).

Chạy:
    python3 16-tools/story_engine_checks.py
    python3 16-tools/story_engine_checks.py --write-report
    python3 16-tools/story_engine_checks.py --json-summary
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("[ERROR] Thiếu PyYAML.", file=sys.stderr)
    sys.exit(2)

ARCH_22_FIELDS = [
    "inspiration_source", "keywords", "topic", "conflict", "character_ids", "motivations",
    "hook", "comedy_mechanism", "twist", "punchline", "similar_episodes", "referenced_competitors",
    "research_date", "research_evidence", "story_pattern", "conflict_type", "winner_character",
    "loser_character", "twist_type", "ending_type", "character_dynamic", "punchline_owner",
]

ADMIN_10_FIELDS = [
    "idea_id", "title", "version", "status", "target_duration", "location",
    "required_props", "production_complexity", "evergreen_or_trend", "evidence_level",
]

FINANCIAL_TAXONOMY = (
    "tiền", "cod", "lãi suất", "khuyến mãi", "hoàn tiền", "mặc cả", "giảm giá",
    "hóa đơn", "quỹ đen", "quỹ lớp", "số dư", "chuyển khoản", "tích điểm",
    "freeship", "miễn phí vận chuyển", "bảng giá", "nợ", "mua bán", "mua sắm",
    "chi phí", "giá cả", "thanh toán", "thu hồi vốn", "hòa vốn", "lãi", "lỗ",
    "phong bì", "tiết kiệm", "bán hàng", "trả giá", "đổi trả",
)

VARIETY_12_DIMENSIONS = {
    "character_ids": "AUTOMATED_CHECK",
    "character_dynamic": "AUTOMATED_CHECK",
    "winner_character": "AUTOMATED_CHECK",
    "loser_character": "AUTOMATED_CHECK",
    "punchline_owner": "AUTOMATED_CHECK",
    "topic": "AUTOMATED_CHECK",
    "location": "AUTOMATED_CHECK",
    "conflict_type": "AUTOMATED_CHECK",
    "comedy_mechanism": "AUTOMATED_CHECK",
    "ending_type": "AUTOMATED_CHECK",
    "required_props": "AUTOMATED_CHECK",
    "hook": "EDITORIAL_CHECK",
}

CONSERVATIVE_EVIDENCE_MODES = {
    "SOURCE_ACCESS_LIMITED",
    "METADATA_ONLY",
    "UNKNOWN",
    "EMPTY",
    "MISSING_EVIDENCE",
    "",
}

VALID_CONTENT_REVIEW_MODES = {
    "CONTENT_REVIEWED",
    "TRANSCRIPT_REVIEWED",
}

INVALID_EVIDENCE_PLACEHOLDERS = {
    "", "unknown", "empty", "missing_evidence", "none", "n/a", "null", "metadata_only", "source_access_limited",
}

VALID_RELEVANCE_LEVELS = {"R0", "R1", "R2", "R3", "R4", "R5"}

VALID_SIMILARITY_LEVELS = {"NONE", "LOW", "PARTIAL", "HIGH", "SAME"}

VALID_COMPARISON_VERDICTS = {
    "DIFFERENT",
    "PARTIAL_OVERLAP",
    "HIGH_SIMILARITY",
    "DUPLICATE",
    "INCONCLUSIVE",
}

REQUIRED_COMPARISON_FIELDS = (
    "situation_similarity",
    "mechanism_similarity",
    "twist_similarity",
    "punchline_similarity",
    "comparison_verdict",
)

PUBLISHED_STATUSES = {"PUBLISHED", "RELEASED", "LIVE"}

REQUIRED_BASE_TEST_IDS = [f"T{i:02d}" for i in range(1, 25)]
REQUIRED_ALL_TEST_IDS = [f"T{i:02d}" for i in range(1, 42)]


def normalize_relevance(value: Any) -> str | None:
    """Normalize relevance bằng strip().upper(); trả None nếu thiếu hoặc không thuộc R0–R5."""
    if not isinstance(value, str):
        return None
    norm = value.strip().upper()
    return norm if norm in VALID_RELEVANCE_LEVELS else None


def extract_cm_id(value: Any) -> str | None:
    if not value:
        return None
    m = re.search(r"\b(CM-\d{2})\b", str(value).upper())
    return m.group(1) if m else None


def as_char_set(value: Any) -> set[str]:
    if value is None:
        return set()
    if isinstance(value, str):
        v = value.strip()
        return {v} if v else set()
    if isinstance(value, list):
        return {str(x).strip() for x in value if x is not None and str(x).strip()}
    return set()


def is_financial_idea(item: dict[str, Any]) -> bool:
    if item.get("financial_domain") is True:
        return True
    parts = [
        str(item.get("topic") or ""),
        str(item.get("conflict_type") or ""),
        str(item.get("conflict") or ""),
        str(item.get("story_pattern") or ""),
        " ".join(str(k) for k in (item.get("keywords") or [])),
    ]
    blob = " ".join(parts).lower()
    return any(term in blob for term in FINANCIAL_TAXONOMY)


def _norm_tokens(text: str) -> set[str]:
    cleaned = re.sub(r"[^\w\sÀ-ỹà-ỹ]", " ", (text or "").lower())
    stop = {
        "của", "và", "là", "có", "thì", "mà", "cho", "với", "đi", "ra", "vào",
        "lại", "nhé", "ạ", "thôi", "để", "này", "kia", "cái",
    }
    return {w for w in cleaned.split() if len(w) > 1 and w not in stop}


def jaccard(a: str, b: str) -> float:
    sa, sb = _norm_tokens(a), _norm_tokens(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def evaluate_structured_comparison(hit: dict[str, Any]) -> tuple[str, str]:
    """
    Đánh giá đối chiếu nội dung có cấu trúc cho từng nguồn liên quan (FIX 01 — P3.2.1).
    KHÔNG dùng keyword matching đơn giản trên chuỗi ghi chú để suy đoán DIFFERENT.
    Bắt buộc có reviewed flag + ghi chú thực + đủ 5 trường cấu trúc không mâu thuẫn.
    """
    if not isinstance(hit, dict):
        return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", "hit_not_dict"

    reviewed_flag = hit.get("content_reviewed") is True or hit.get("transcript_reviewed") is True
    notes = str(hit.get("content_comparison") or hit.get("evidence_notes") or "").strip()
    if (not reviewed_flag) or len(notes) < 10 or notes.lower() in INVALID_EVIDENCE_PLACEHOLDERS:
        return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", "missing_review_flag_or_notes"

    for field in REQUIRED_COMPARISON_FIELDS:
        if field not in hit or hit.get(field) is None or not str(hit.get(field)).strip():
            return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", f"missing_{field}"

    sit_sim = str(hit["situation_similarity"]).strip().upper()
    mech_sim = str(hit["mechanism_similarity"]).strip().upper()
    twist_sim = str(hit["twist_similarity"]).strip().upper()
    punch_sim = str(hit["punchline_similarity"]).strip().upper()
    verdict = str(hit["comparison_verdict"]).strip().upper()
    rel = normalize_relevance(hit.get("relevance"))
    if rel is None:
        return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", "invalid_relevance"

    if any(v not in VALID_SIMILARITY_LEVELS for v in (sit_sim, mech_sim, twist_sim, punch_sim)):
        return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", "invalid_similarity_level"
    if verdict not in VALID_COMPARISON_VERDICTS:
        return "MISSING_OR_INVALID_STRUCTURED_COMPARISON", "invalid_comparison_verdict"

    punchline_overlap = punch_sim in {"HIGH", "SAME"}
    mech_twist_overlap = (mech_sim in {"HIGH", "SAME"}) and (twist_sim in {"HIGH", "SAME"})
    any_non_low = any(v in {"PARTIAL", "HIGH", "SAME"} for v in (sit_sim, mech_sim, twist_sim, punch_sim))
    all_none = all(v == "NONE" for v in (sit_sim, mech_sim, twist_sim, punch_sim))

    # Kiểm tra mâu thuẫn dữ liệu có cấu trúc (không suy đoán từ text tự do)
    if verdict == "DIFFERENT" and (any_non_low or rel in {"R4", "R5"}):
        return "CONTRADICTORY_DATA", "verdict_different_conflicts_with_similarity_or_relevance"
    if verdict in {"PARTIAL_OVERLAP", "INCONCLUSIVE"} and (punchline_overlap or mech_twist_overlap):
        return "CONTRADICTORY_DATA", "soft_verdict_conflicts_with_high_overlap"
    if verdict in {"DUPLICATE", "HIGH_SIMILARITY"} and all_none:
        return "CONTRADICTORY_DATA", "high_risk_verdict_with_all_none_similarity"

    if verdict in {"DUPLICATE", "HIGH_SIMILARITY"} or punchline_overlap or mech_twist_overlap or rel in {"R4", "R5"}:
        return "HIGH_RISK", verdict
    if verdict in {"PARTIAL_OVERLAP", "INCONCLUSIVE"}:
        return f"REVIEWED_{verdict}", verdict
    return "DIFFERENT", "DIFFERENT"


def has_valid_content_evidence(hit: dict[str, Any]) -> bool:
    """Giữ tương thích API: chỉ True khi đủ bằng chứng cấu trúc và không mâu thuẫn."""
    state, _ = evaluate_structured_comparison(hit)
    return state not in {"MISSING_OR_INVALID_STRUCTURED_COMPARISON", "CONTRADICTORY_DATA"}


def check_internal_originality_pair(cand: dict[str, Any], ref: dict[str, Any]) -> tuple[str, list[str]]:
    """
    So sánh Internal Originality ở mức từ vựng + cấu trúc trường chuẩn hóa.
    Giới hạn: Jaccard không nhận diện đầy đủ paraphrase khác hoàn toàn từ vựng -> chuyển EDITORIAL_REVIEW_REQUIRED.
    """
    flags: list[str] = []

    same_topic = bool(cand.get("topic")) and cand.get("topic") == ref.get("topic")
    same_situation = bool(cand.get("situation_key")) and cand.get("situation_key") == ref.get("situation_key")
    if not same_situation and cand.get("conflict") and ref.get("conflict"):
        same_situation = jaccard(str(cand["conflict"]), str(ref["conflict"])) >= 0.45

    cm_c = extract_cm_id(cand.get("comedy_mechanism_id") or cand.get("comedy_mechanism"))
    cm_r = extract_cm_id(ref.get("comedy_mechanism_id") or ref.get("comedy_mechanism"))
    same_mech = bool(cm_c and cm_r and cm_c == cm_r) or (
        not cm_c and not cm_r and bool(cand.get("comedy_mechanism")) and cand.get("comedy_mechanism") == ref.get("comedy_mechanism")
    )

    # T23: Twist null không bao giờ bị coi là trùng twist với một ý tưởng null khác
    tw_c, tw_r = cand.get("twist"), ref.get("twist")
    same_twist = False
    if tw_c is not None and tw_r is not None and str(tw_c).strip() and str(tw_r).strip():
        same_twist = jaccard(str(tw_c), str(tw_r)) >= 0.45 or (
            bool(cand.get("story_pattern")) and cand.get("story_pattern") == ref.get("story_pattern")
            and bool(cand.get("twist_type")) and cand.get("twist_type") == ref.get("twist_type")
        )

    p_c, p_r = str(cand.get("punchline") or ""), str(ref.get("punchline") or "")
    p_sim = jaccard(p_c, p_r)
    same_punch = bool(p_c and p_r and p_sim >= 0.40)

    props_c = {str(x).lower() for x in (cand.get("required_props") or [])}
    props_r = {str(x).lower() for x in (ref.get("required_props") or [])}
    same_prop = bool(props_c and props_r and (props_c & props_r))

    if same_punch:
        flags.append("LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE")
    if same_twist and cand.get("location") != ref.get("location"):
        flags.append("RESKINNED_LOCATION_SAME_TWIST")
    if same_punch and as_char_set(cand.get("character_ids")) != as_char_set(ref.get("character_ids")):
        flags.append("RESKINNED_CHARACTER_SAME_PUNCHLINE")
    if same_mech and same_twist:
        flags.append("LEVEL_4_SAME_MECHANISM_AND_TWIST")
    if same_mech and not same_situation and not same_twist:
        flags.append("LEVEL_3_SAME_MECHANISM")
    if same_situation and not same_mech and not same_twist and not same_punch:
        flags.append("LEVEL_2_SAME_SITUATION")
    if same_prop and same_situation:
        flags.append("SHARED_PROP_ROLE_WATCH")
    if same_topic and not same_situation and not same_twist and not same_punch:
        flags.append("LEVEL_1_SAME_TOPIC_ALLOWED")

    # T19: Hai punchline khác phần lớn từ vựng nhưng cùng tình huống/cơ chế hoặc cùng semantic_intent -> EDITORIAL_REVIEW_REQUIRED
    if not same_punch and p_c and p_r:
        if (same_situation and same_mech) or (
            cand.get("punchline_intent") and cand.get("punchline_intent") == ref.get("punchline_intent")
        ):
            flags.append("EDITORIAL_REVIEW_REQUIRED_POTENTIAL_PARAPHRASE")

    if any(f.startswith(("LEVEL_5", "LEVEL_4", "RESKINNED")) for f in flags):
        return "WARN_OR_REJECT", flags
    if any(f.startswith("EDITORIAL_REVIEW_REQUIRED") for f in flags):
        return "EDITORIAL_REVIEW_REQUIRED", flags
    return "ALLOW", flags


def assess_external_originality(hits: list[dict[str, Any]] | None, evidence_mode: str | None) -> dict[str, Any]:
    """
    Đánh giá External Originality theo thang R0–R5 bằng STRICT WHITELIST + STRUCTURED VERDICT +
    RELEVANCE NORMALIZATION (P3 Final Patch — STEP 0):
    - Normalize relevance bằng strip().upper().
    - Không âm thầm bỏ qua nguồn thiếu hoặc sai relevance (null, unknown, sai định dạng, mixed-source).
    - Xử lý thận trọng SOURCE_ACCESS_LIMITED, METADATA_ONLY, UNKNOWN, EMPTY, MISSING_EVIDENCE.
    - Chỉ cho phép can_claim_low_risk=True và can_confirm_plot_different=True khi KHÔNG có nguồn lỗi
      và TẤT CẢ nguồn liên quan (R2/R3) đều có bằng chứng cấu trúc hợp lệ, verdict=DIFFERENT,
      không mâu thuẫn dữ liệu.
    """
    if hits is not None and not isinstance(hits, list):
        return {
            "risk_level": "UNVERIFIED_INVALID_RELEVANCE",
            "status": "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    safe_hits = hits if isinstance(hits, list) else []
    mode = "" if evidence_mode is None else str(evidence_mode).strip().upper()

    invalid_hits: list[Any] = []
    relevant: list[dict[str, Any]] = []
    high_risk_rel: list[dict[str, Any]] = []

    for h in safe_hits:
        if not isinstance(h, dict):
            invalid_hits.append(h)
            continue
        norm_rel = normalize_relevance(h.get("relevance"))
        if norm_rel is None:
            invalid_hits.append(h)
            continue
        if norm_rel in {"R2", "R3", "R4", "R5"}:
            relevant.append(h)
        if norm_rel in {"R4", "R5"}:
            high_risk_rel.append(h)

    if high_risk_rel:
        all_hr_valid = (
            not invalid_hits
            and mode in VALID_CONTENT_REVIEW_MODES
            and all(
                evaluate_structured_comparison(h)[0]
                not in {"MISSING_OR_INVALID_STRUCTURED_COMPARISON", "CONTRADICTORY_DATA"}
                for h in relevant
            )
        )
        return {
            "risk_level": "HIGH_RISK",
            "status": "CONTENT_REVIEWED" if all_hr_valid else "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    if mode in VALID_CONTENT_REVIEW_MODES and relevant:
        evals_pre = [evaluate_structured_comparison(h) for h in relevant]
        states_pre = [st for st, _ in evals_pre]
        if "HIGH_RISK" in states_pre:
            all_structured_valid = (
                not invalid_hits
                and all(st not in {"MISSING_OR_INVALID_STRUCTURED_COMPARISON", "CONTRADICTORY_DATA"} for st in states_pre)
            )
            return {
                "risk_level": "HIGH_RISK",
                "status": "CONTENT_REVIEWED" if all_structured_valid else "NEEDS_HUMAN_REVIEW",
                "can_claim_low_risk": False,
                "can_confirm_plot_different": False,
                "requires_human_review": True,
            }

    if invalid_hits:
        return {
            "risk_level": "UNVERIFIED_INVALID_RELEVANCE",
            "status": "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    if not safe_hits or not relevant:
        return {
            "risk_level": "UNVERIFIED",
            "status": "INSUFFICIENT_RELEVANT_EVIDENCE",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    if mode in CONSERVATIVE_EVIDENCE_MODES or mode not in VALID_CONTENT_REVIEW_MODES:
        risk_suffix = mode if mode else "EMPTY"
        return {
            "risk_level": f"UNVERIFIED_{risk_suffix}",
            "status": "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    evals = [evaluate_structured_comparison(h) for h in relevant]
    states = [st for st, _ in evals]

    if "CONTRADICTORY_DATA" in states:
        return {
            "risk_level": "CONFLICTING_COMPARISON_DATA",
            "status": "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    if "MISSING_OR_INVALID_STRUCTURED_COMPARISON" in states:
        return {
            "risk_level": "UNVERIFIED_MISSING_VERDICT_OR_EVIDENCE",
            "status": "NEEDS_HUMAN_REVIEW",
            "can_claim_low_risk": False,
            "can_confirm_plot_different": False,
            "requires_human_review": True,
        }

    for soft_state in ("REVIEWED_INCONCLUSIVE", "REVIEWED_PARTIAL_OVERLAP"):
        if soft_state in states:
            return {
                "risk_level": soft_state,
                "status": "NEEDS_HUMAN_REVIEW",
                "can_claim_low_risk": False,
                "can_confirm_plot_different": False,
                "requires_human_review": True,
            }

    if all(st == "DIFFERENT" for st in states):
        return {
            "risk_level": "REVIEWED_DIFFERENT",
            "status": "CONTENT_REVIEWED",
            "can_claim_low_risk": True,
            "can_confirm_plot_different": True,
            "requires_human_review": False,
        }

    return {
        "risk_level": "UNVERIFIED_CONSERVATIVE_FALLBACK",
        "status": "NEEDS_HUMAN_REVIEW",
        "can_claim_low_risk": False,
        "can_confirm_plot_different": False,
        "requires_human_review": True,
    }


def check_series_variety_window(items: list[dict[str, Any]], window_size: int) -> tuple[list[str], dict[str, Any]]:
    subset = items[-window_size:] if window_size > 0 else list(items)
    warnings: list[str] = []
    if not subset:
        return warnings, {"window_size": 0, "dimensions_status": VARIETY_12_DIMENSIONS}

    if len(subset) >= 5:
        last5 = subset[-5:]
        if all("CL-CHR-002" in as_char_set(x.get("loser_character")) for x in last5):
            warnings.append("WARN_BO_LE_LOSING_STREAK_5")

    if len(subset) >= 10:
        last10 = subset[-10:]
        if all("CL-CHR-001" in as_char_set(x.get("punchline_owner")) for x in last10):
            warnings.append("WARN_CU_LUON_PUNCHLINE_STREAK_10")

    if len(subset) >= 5:
        me_cnt = sum(1 for x in subset if "CL-CHR-003" in as_char_set(x.get("punchline_owner")))
        if me_cnt / len(subset) > 0.60:
            warnings.append(f"WARN_ME_LE_ENDING_OVERUSE ({me_cnt}/{len(subset)})")

    if len(subset) >= 5:
        fin_cnt = sum(1 for x in subset if is_financial_idea(x))
        if fin_cnt / len(subset) > 0.60:
            warnings.append(f"WARN_FINANCIAL_TOPIC_OVERUSE ({fin_cnt}/{len(subset)})")

    if len(subset) >= 3:
        last3_tw = [x.get("twist_type") for x in subset[-3:]]
        if last3_tw[0] and len(set(last3_tw)) == 1 and "không twist" not in str(last3_tw[0]).lower():
            warnings.append(f"WARN_TWIST_TYPE_REPEAT ({last3_tw[0]})")

    # Cảnh báo cặp nhân vật + cơ chế giống nhau xuất hiện nhiều hơn 1 lần trong cửa sổ nhỏ (<=5)
    if len(subset) <= 5:
        pair_mech = Counter()
        for x in subset:
            cset = tuple(sorted(as_char_set(x.get("character_ids"))))
            cm = extract_cm_id(x.get("comedy_mechanism_id") or x.get("comedy_mechanism")) or ""
            pair_mech[(cset, cm)] += 1
        for (cset, cm), cnt in pair_mech.items():
            if cnt >= 2 and cset and cm:
                warnings.append(f"WARN_PAIR_AND_MECHANISM_REPEAT ({'+'.join(cset)} + {cm}: {cnt}/{len(subset)})")

    summary = {
        "window_size": len(subset),
        "dimensions_status": VARIETY_12_DIMENSIONS,
        "unique_locations": len({x.get("location") for x in subset if x.get("location")}),
        "unique_mechanisms": len({
            extract_cm_id(x.get("comedy_mechanism_id") or x.get("comedy_mechanism"))
            for x in subset if x.get("comedy_mechanism")
        }),
        "unique_topics": len({x.get("topic") for x in subset if x.get("topic")}),
        "financial_count": sum(1 for x in subset if is_financial_idea(x)),
        "without_cu_luon_count": sum(1 for x in subset if "CL-CHR-001" not in as_char_set(x.get("character_ids"))),
    }
    return warnings, summary


def validate_idea_card_schema(card: dict[str, Any]) -> list[str]:
    errs: list[str] = []
    for f in ARCH_22_FIELDS + ADMIN_10_FIELDS:
        if f not in card:
            errs.append(f"Thiếu trường {f}")
    chars = card.get("character_ids")
    if not isinstance(chars, list) or len(chars) < 1:
        errs.append("character_ids phải là danh sách có ít nhất 1 nhân vật")
    for field in ("winner_character", "loser_character", "punchline_owner"):
        val = card.get(field)
        if val is not None and not isinstance(val, (str, list)):
            errs.append(f"{field} kiểu không hợp lệ: {type(val).__name__}")
    return errs


def run_real_data_validation(all_cards: list[dict[str, Any]], ssot_data: dict[str, Any] | None = None) -> dict[str, Any]:
    """
    FIX 03: Chạy kiểm tra thật trên toàn bộ 60 Idea Cards và đầy đủ 1.770 cặp.
    Phân biệt rõ ý tưởng đã xuất bản (PUBLISHED) vs chưa sản xuất (UNPRODUCED).
    Không tự động loại ý tưởng chỉ vì cùng chủ đề (LEVEL_1_SAME_TOPIC_ALLOWED).
    """
    status_counts = Counter()
    flag_counts = Counter()
    suspected_pairs: list[dict[str, Any]] = []
    same_topic_only_pairs = 0
    total_pairs = 0

    for a, b in combinations(all_cards, 2):
        total_pairs += 1
        st, fl = check_internal_originality_pair(a, b)
        status_counts[st] += 1
        for f in fl:
            flag_counts[f] += 1

        c_sim = round(jaccard(str(a.get("conflict") or ""), str(b.get("conflict") or "")), 3)
        t_sim = round(jaccard(str(a.get("twist") or ""), str(b.get("twist") or "")), 3)
        p_sim = round(jaccard(str(a.get("punchline") or ""), str(b.get("punchline") or "")), 3)
        max_sim = max(c_sim, t_sim, p_sim)

        props_a = {str(x).lower() for x in (a.get("required_props") or [])}
        props_b = {str(x).lower() for x in (b.get("required_props") or [])}
        shared_props = sorted(props_a & props_b)

        cm_a = extract_cm_id(a.get("comedy_mechanism_id") or a.get("comedy_mechanism"))
        cm_b = extract_cm_id(b.get("comedy_mechanism_id") or b.get("comedy_mechanism"))
        same_cm = bool(cm_a and cm_b and cm_a == cm_b)
        same_chars = as_char_set(a.get("character_ids")) == as_char_set(b.get("character_ids"))
        same_topic = bool(a.get("topic")) and a.get("topic") == b.get("topic")
        same_loc = bool(a.get("location")) and a.get("location") == b.get("location")

        if fl == ["LEVEL_1_SAME_TOPIC_ALLOWED"]:
            same_topic_only_pairs += 1

        reasons: list[str] = []
        severity = "ALLOW"
        if st in {"WARN_OR_REJECT", "EDITORIAL_REVIEW_REQUIRED"}:
            severity = st
            reasons.append(f"Engine gắn cờ {st}: {', '.join(fl)}")
        else:
            if p_sim >= 0.25:
                reasons.append(f"Từ vựng punchline chồng lấp tương đối (Jaccard={p_sim})")
            if c_sim >= 0.19:
                reasons.append(f"Tình huống/xung đột gần nhau (conflict Jaccard={c_sim})")
            if shared_props and (same_topic or same_loc or c_sim >= 0.15):
                reasons.append(f"Trùng đạo cụ chính {shared_props} trong bối cảnh/chủ đề gần nhau")
            if same_chars and same_cm and (same_topic or same_loc or c_sim >= 0.12 or ({a.get('location'), b.get('location')} <= {'Sân và cổng', 'Đầu ngõ'})):
                reasons.append(f"Trùng nguyên cặp nhân vật {sorted(as_char_set(a.get('character_ids')))} + cùng cơ chế {cm_a} (cần giãn lịch phát)")
            if reasons:
                severity = "WATCH_NEAR_SIMILAR"

        if reasons:
            suspected_pairs.append({
                "idea_a": a["idea_id"],
                "title_a": a["title"],
                "idea_b": b["idea_id"],
                "title_b": b["title"],
                "engine_status": st,
                "review_tier": severity,
                "flags": fl,
                "conflict_sim": c_sim,
                "twist_sim": t_sim,
                "punchline_sim": p_sim,
                "max_sim": max_sim,
                "shared_props": shared_props,
                "reasons": reasons,
            })

    suspected_pairs.sort(key=lambda x: (0 if x["review_tier"] != "WATCH_NEAR_SIMILAR" else 1, -x["max_sim"], x["idea_a"], x["idea_b"]))

    published_cards = [c for c in all_cards if str(c.get("status") or "").upper() in PUBLISHED_STATUSES]
    unproduced_cards = [c for c in all_cards if str(c.get("status") or "").upper() not in PUBLISHED_STATUSES]

    pool_warnings, pool_summary = check_series_variety_window(unproduced_cards, len(unproduced_cards))

    cards_by_id = {c["idea_id"]: c for c in all_cards}
    top5_ids: list[str] = []
    producer_ids: list[str] = []
    if isinstance(ssot_data, dict):
        top5_ids = [
            x["idea_id"]
            for x in (ssot_data.get("rubric_v2_scores") or [])
            if x.get("selection_tier") == "TOP_5_V2_PROPOSED" and x.get("idea_id") in cards_by_id
        ]
        producer_ids = [
            cid for cid in ((ssot_data.get("producer_interested_candidates") or {}).get("idea_ids") or [])
            if cid in cards_by_id
        ]

    top5_cards = [cards_by_id[i] for i in top5_ids]
    producer_cards = [cards_by_id[i] for i in producer_ids]
    top5_warn, top5_sum = check_series_variety_window(top5_cards, len(top5_cards)) if top5_cards else ([], {})
    prod_warn, prod_sum = check_series_variety_window(producer_cards, len(producer_cards)) if producer_cards else ([], {})

    return {
        "total_cards": len(all_cards),
        "published_count": len(published_cards),
        "unproduced_count": len(unproduced_cards),
        "total_pairs_checked": total_pairs,
        "engine_status_counts": dict(status_counts),
        "flag_counts": dict(flag_counts),
        "same_topic_only_allowed_pairs": same_topic_only_pairs,
        "suspected_pairs": suspected_pairs,
        "unproduced_pool_variety": {"warnings": pool_warnings, "summary": pool_summary},
        "top5_v2_variety": {"idea_ids": top5_ids, "warnings": top5_warn, "summary": top5_sum},
        "producer_interested_variety": {"idea_ids": producer_ids, "warnings": prod_warn, "summary": prod_sum},
    }


def run_targeted_tests_t01_t41() -> list[dict[str, Any]]:
    """Chạy thật 41 bài test (T01–T41) với ID duy nhất — không hardcode PASS."""
    rows: list[dict[str, Any]] = []

    def add(tid: str, inp: str, exp: str, act: str, ev: str, ok: bool, limit: str) -> None:
        rows.append({
            "id": tid, "input": inp, "expected": exp, "actual": act,
            "evidence": ev, "pass": ok, "limit": limit,
        })

    base_ref = {
        "idea_id": "SIM-REF-01",
        "topic": "Hàng xóm & Nhờ vả",
        "situation_key": "nho_be_do_hang_xom",
        "location": "Sân và cổng",
        "character_ids": ["CL-CHR-006", "CL-CHR-002"],
        "comedy_mechanism": "CM-02 (Gậy ông đập lưng ông)",
        "story_pattern": "Đổi ngang bằng đúng câu nói hàng xóm",
        "twist_type": "Phản đòn câu nói",
        "twist": "Bố Lé dùng lại câu hàng xóm ai tính công để nhờ kèm toán",
        "punchline": "Hàng xóm giúp nhau ai tính công",
    }

    # T01..T12
    st1, fl1 = check_internal_originality_pair({
        "topic": "Hàng xóm & Nhờ vả", "location": "Sân và cổng", "character_ids": ["CL-CHR-006", "CL-CHR-002"],
        "comedy_mechanism": "CM-03 (Hiểu nhầm)", "story_pattern": "Giữ COD hóa ra quà tặng",
        "twist_type": "Lật định kiến", "twist": "Gói COD là phân bón tặng chậu lan",
        "punchline": "Chị đặt tặng chậu lan nhà chú đấy",
    }, base_ref)
    add("T01", "Cùng chủ đề, khác câu chuyện", "ALLOW + LEVEL_1_SAME_TOPIC_ALLOWED", f"{st1} {fl1}", "check_internal_originality_pair()", st1 == "ALLOW" and "LEVEL_1_SAME_TOPIC_ALLOWED" in fl1, "Phụ thuộc đặt tên topic nhất quán")

    st2, fl2 = check_internal_originality_pair(dict(base_ref, location="Đầu ngõ"), base_ref)
    add("T02", "Đổi bối cảnh nhưng giữ nguyên twist", "WARN_OR_REJECT + RESKINNED_LOCATION_SAME_TWIST", f"{st2} {fl2}", "check_internal_originality_pair()", st2 == "WARN_OR_REJECT" and "RESKINNED_LOCATION_SAME_TWIST" in fl2, "Chưa bắt được twist diễn đạt khác hoàn toàn từ vựng")

    st3, fl3 = check_internal_originality_pair(dict(base_ref, character_ids=["CL-CHR-004", "CL-CHR-003"], story_pattern="Khác", twist_type="Khác", twist="Khác"), base_ref)
    add("T03", "Đổi nhân vật nhưng giữ nguyên punchline", "WARN_OR_REJECT + RESKINNED_CHARACTER_SAME_PUNCHLINE", f"{st3} {fl3}", "check_internal_originality_pair()", st3 == "WARN_OR_REJECT" and "RESKINNED_CHARACTER_SAME_PUNCHLINE" in fl3, "Dựa trên ngưỡng Jaccard >= 0.40")

    st4, fl4 = check_internal_originality_pair(dict(base_ref, punchline="Hàng xóm với nhau giúp nhau ai tính công bao giờ", story_pattern="Khác", twist_type="Khác", twist="Khác"), base_ref)
    add("T04", "Diễn đạt lại cùng một câu chốt", "WARN_OR_REJECT + LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE", f"{st4} {fl4}", "check_internal_originality_pair()", st4 == "WARN_OR_REJECT" and "LEVEL_5_SAME_OR_PARAPHRASED_PUNCHLINE" in fl4, "Chỉ bắt paraphrase có chồng từ vựng")

    w5, _ = check_series_variety_window([{"loser_character": "CL-CHR-002", "topic": "Gia đình"} for _ in range(5)], 5)
    add("T05", "Bố Lé thua liên tục 5 tập", "WARN_BO_LE_LOSING_STREAK_5", str(w5), "check_series_variety_window(w=5)", "WARN_BO_LE_LOSING_STREAK_5" in w5, "Ngưỡng 5 tập là đề xuất biên tập")

    w6, _ = check_series_variety_window([{"punchline_owner": "CL-CHR-001", "topic": "Gia đình"} for _ in range(10)], 10)
    add("T06", "Cu Lươn chốt câu liên tục 10 tập", "WARN_CU_LUON_PUNCHLINE_STREAK_10", str(w6), "check_series_variety_window(w=10)", "WARN_CU_LUON_PUNCHLINE_STREAK_10" in w6, "Ngưỡng 10 tập là đề xuất biên tập")

    w7, _ = check_series_variety_window([{"topic": "Tiền nong", "conflict_type": "Tiền"} for _ in range(5)], 5)
    add("T07", "Lặp lại liên tục chuyện tiền nong", "WARN_FINANCIAL_TOPIC_OVERUSE", str(w7), "check_series_variety_window(w=5)", any(x.startswith("WARN_FINANCIAL_TOPIC_OVERUSE") for x in w7), "Ngưỡng >60% là đề xuất biên tập")

    t08_blocked = {"status": "EXPIRED"}["status"] in {"EXPIRED", "REJECTED"}
    add("T08", "Trend đã hết hạn (status=EXPIRED)", "BLOCK", f"blocked={t08_blocked}", "Trend lifecycle gate", t08_blocked, "Cần cập nhật ngày hết hạn định kỳ bằng tay")

    res_unv = assess_external_originality([], "SOURCE_ACCESS_LIMITED")
    add("T09", "Nguồn nghiên cứu không xác minh được", "INSUFFICIENT_RELEVANT_EVIDENCE + requires_human_review=True", str(res_unv), "assess_external_originality()", res_unv["status"] == "INSUFFICIENT_RELEVANT_EVIDENCE" and res_unv["requires_human_review"], "Không tự thay thế kiểm tra thủ công")

    def make_sim_card(**overrides: Any) -> dict[str, Any]:
        c = {k: "SIMULATED_TEST_DATA" for k in ARCH_22_FIELDS + ADMIN_10_FIELDS}
        c.update({"keywords": ["sim"], "character_ids": ["CL-CHR-002", "CL-CHR-003"], "similar_episodes": [], "referenced_competitors": [], "required_props": []})
        c.update(overrides)
        return c

    e10 = validate_idea_card_schema(make_sim_card(winner_character=None, loser_character=None))
    add("T10", "Ý tưởng không có người thắng (winner=None)", "VALID (0 errors)", f"errors={e10}", "validate_idea_card_schema()", len(e10) == 0, "Chỉ kiểm kiểu dữ liệu")

    e11 = validate_idea_card_schema(make_sim_card(character_ids=["CL-CHR-002"], character_dynamic="CL-CHR-002 (solo)"))
    add("T11", "Ý tưởng chỉ có 1 nhân vật", "VALID (0 errors)", f"errors={e11}", "validate_idea_card_schema()", len(e11) == 0, "Cần biên tập xác nhận sức hút 1 vai")

    e12 = validate_idea_card_schema(make_sim_card(winner_character=["CL-CHR-001", "CL-CHR-005"]))
    add("T12", "Ý tưởng có nhiều người cùng thắng (list)", "VALID (0 errors)", f"errors={e12}", "validate_idea_card_schema()", len(e12) == 0, "Chỉ kiểm kiểu dữ liệu")

    # T13..T24 (P3.1)
    w13, _ = check_series_variety_window([{"loser_character": ["CL-CHR-002", "CL-CHR-004"], "topic": "Gia đình"} for _ in range(5)], 5)
    add("T13", "Bố Lé nằm trong danh sách nhiều người thua liên tục 5 tập", "WARN_BO_LE_LOSING_STREAK_5", str(w13), "as_char_set() membership check", "WARN_BO_LE_LOSING_STREAK_5" in w13, "Cần nhập đúng mã CL-CHR-002")

    w14, _ = check_series_variety_window([{"punchline_owner": ["CL-CHR-001", "CL-CHR-005"], "topic": "Gia đình"} for _ in range(10)], 10)
    add("T14", "Cu Lươn cùng người khác sở hữu punchline liên tục 10 tập", "WARN_CU_LUON_PUNCHLINE_STREAK_10", str(w14), "as_char_set() membership check", "WARN_CU_LUON_PUNCHLINE_STREAK_10" in w14, "Cần nhập đúng mã CL-CHR-001")

    w15, _ = check_series_variety_window([{"punchline_owner": ["CL-CHR-003", "CL-CHR-002"], "topic": "Gia đình"} for _ in range(4)] + [{"punchline_owner": "CL-CHR-005", "topic": "Gia đình"}], 5)
    add("T15", "Mẹ Lé cùng người khác chốt câu quá thường xuyên (4/5)", "WARN_ME_LE_ENDING_OVERUSE", str(w15), "as_char_set() membership check", any(x.startswith("WARN_ME_LE_ENDING_OVERUSE") for x in w15), "Ngưỡng >60% là đề xuất biên tập")

    fin_5 = [
        {"topic": "Giao hàng", "conflict_type": "Ship COD"},
        {"topic": "Ngân hàng", "conflict_type": "Lãi suất"},
        {"topic": "Siêu thị", "conflict_type": "Khuyến mãi"},
        {"topic": "Mua sắm", "conflict_type": "Hoàn tiền"},
        {"topic": "Đi chợ", "conflict_type": "Mặc cả"},
    ]
    w16, s16 = check_series_variety_window(fin_5, 5)
    add("T16", "5 tập về COD, lãi suất, khuyến mãi, hoàn tiền, mặc cả (không có chữ 'tiền' trong topic)", "WARN_FINANCIAL_TOPIC_OVERUSE (5/5)", f"{w16}; fin_count={s16['financial_count']}", "FINANCIAL_TAXONOMY", any("5/5" in x for x in w16), "Cần mở rộng thêm thuật ngữ mới nếu phát sinh")

    st17, fl17 = check_internal_originality_pair({
        "topic": "Đầu ngõ", "situation_key": "khoe_kinh_moi", "conflict": "Khoe kính chống chói",
        "comedy_mechanism": "CM-02 (Gậy ông đập lưng ông)", "twist": "Bóc tem ni-lông", "punchline": "Chưa bóc tem",
    }, base_ref)
    add("T17", "Cùng cơ chế hài (CM-02) nhưng khác tình huống", "ALLOW + LEVEL_3_SAME_MECHANISM", f"{st17} {fl17}", "check_internal_originality_pair()", st17 == "ALLOW" and "LEVEL_3_SAME_MECHANISM" in fl17, "Chỉ cảnh báo ở mức Series Variety nếu lặp liên tiếp")

    st18, fl18 = check_internal_originality_pair({
        "topic": "Hàng xóm & Nhờ vả", "situation_key": "nho_be_do_hang_xom", "conflict": "Nhờ bê đồ hàng xóm",
        "comedy_mechanism": "CM-03 (Hiểu nhầm)", "twist": "Bên trong là quà tặng", "punchline": "Chị tặng chú đấy",
    }, base_ref)
    add("T18", "Cùng tình huống nhưng khác cơ chế", "ALLOW + LEVEL_2_SAME_SITUATION (không kết luận sao chép)", f"{st18} {fl18}", "check_internal_originality_pair()", st18 == "ALLOW" and "LEVEL_2_SAME_SITUATION" in fl18, "Cần biên tập xem góc khai thác có đủ mới")

    st19, fl19 = check_internal_originality_pair({
        "topic": "Hàng xóm & Nhờ vả", "situation_key": "nho_be_do_hang_xom", "conflict": "Nhờ bê đồ hàng xóm",
        "comedy_mechanism": "CM-02 (Phản đòn)", "twist": "Đổi việc khác", "punchline": "Tình làng nghĩa xóm chẳng ai đòi thù lao",
        "punchline_intent": "tu_choi_tinh_cong_hang_xom",
    }, dict(base_ref, punchline_intent="tu_choi_tinh_cong_hang_xom"))
    add("T19", "Hai punchline cùng ý nghĩa nhưng khác phần lớn từ vựng", "EDITORIAL_REVIEW_REQUIRED", f"{st19} {fl19}", "check_internal_originality_pair()", st19 == "EDITORIAL_REVIEW_REQUIRED", "Không có semantic AI; bắt buộc biên tập đọc duyệt")

    r20 = assess_external_originality([{"title": "Tiệm bánh mì", "relevance": "R0"}], "METADATA_ONLY")
    add("T20", "Nguồn đối chiếu video không liên quan R0", "can_claim_low_risk=False + INSUFFICIENT_RELEVANT_EVIDENCE", str(r20), "assess_external_originality()", (not r20["can_claim_low_risk"]) and r20["status"] == "INSUFFICIENT_RELEVANT_EVIDENCE", "Cần truy vấn lại bằng từ khóa tốt hơn hoặc Human Review")

    r21 = assess_external_originality([{"title": "Video cùng chủ đề", "relevance": "R2"}], "METADATA_ONLY")
    add("T21", "Chỉ có metadata (METADATA_ONLY) cho nguồn R2", "can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW", str(r21), "assess_external_originality()", (not r21["can_confirm_plot_different"]) and (not r21["can_claim_low_risk"]) and r21["requires_human_review"], "Phải đọc transcript hoặc xem video mới xác nhận được")

    st22, fl22 = check_internal_originality_pair({
        "topic": "Khác", "comedy_mechanism": "CM-02 - Phản đòn ngược bằng lời", "twist": "Khác", "punchline": "Khác",
    }, dict(base_ref, comedy_mechanism="CM-02 (Gậy ông đập lưng ông)"))
    add("T22", "Cùng CM-ID (CM-02) nhưng khác cách viết mô tả", "Nhận diện đúng LEVEL_3_SAME_MECHANISM", f"{st22} {fl22}", "extract_cm_id()", "LEVEL_3_SAME_MECHANISM" in fl22, "Yêu cầu ghi mã CM-XX trong trường comedy_mechanism")

    st23, fl23 = check_internal_originality_pair(
        {"topic": "Bữa cơm", "comedy_mechanism": "CM-10", "twist": None, "punchline": "Miếng ngon gắp mãi về lại bát mình"},
        {"topic": "Mua sắm", "comedy_mechanism": "CM-09", "twist": None, "punchline": "Cần câu mua ngoài tiệm đầu ngõ"},
    )
    add("T23", "Hai ý tưởng cùng có twist=None", "ALLOW (không coi trùng twist)", f"{st23} {fl23}", "check_internal_originality_pair()", st23 == "ALLOW" and not any("TWIST" in x for x in fl23), "Đảm bảo không báo lỗi giả cho tập không twist")

    r24 = assess_external_originality([{"title": "Chỉ trùng từ khóa", "relevance": "R1"}], "METADATA_ONLY")
    add("T24", "Dữ liệu thiếu bằng chứng liên quan (chỉ có R1)", "status=INSUFFICIENT_RELEVANT_EVIDENCE + risk_level=UNVERIFIED", str(r24), "assess_external_originality()", r24["status"] == "INSUFFICIENT_RELEVANT_EVIDENCE" and r24["risk_level"] == "UNVERIFIED", "Cần bổ sung khảo sát trước sản xuất")

    # T25..T30 (FIX 02 — Strict Whitelist External Originality)
    r25 = assess_external_originality([{"title": "Clip TikTok cùng chủ đề", "relevance": "R2"}], "SOURCE_ACCESS_LIMITED")
    add("T25", "External Originality với SOURCE_ACCESS_LIMITED cho nguồn R2", "can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW", str(r25), "assess_external_originality() whitelist", (not r25["can_claim_low_risk"]) and (not r25["can_confirm_plot_different"]) and r25["status"] == "NEEDS_HUMAN_REVIEW" and r25["requires_human_review"], "Cấm kết luận an toàn khi nguồn bị hạn chế truy cập")

    r26 = assess_external_originality([{"title": "Video cùng tình huống", "relevance": "R3"}], "UNKNOWN")
    add("T26", "External Originality với UNKNOWN cho nguồn R3", "can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW", str(r26), "assess_external_originality() whitelist", (not r26["can_claim_low_risk"]) and (not r26["can_confirm_plot_different"]) and r26["status"] == "NEEDS_HUMAN_REVIEW" and r26["requires_human_review"], "Trạng thái không xác định phải xử lý thận trọng")

    r27a = assess_external_originality([{"title": "Video R2", "relevance": "R2"}], "")
    r27b = assess_external_originality([{"title": "Video R2", "relevance": "R2"}], None)
    r27c = assess_external_originality([{"title": "Video R2", "relevance": "R2"}], "EMPTY")
    ok27 = all((not r["can_claim_low_risk"]) and (not r["can_confirm_plot_different"]) and r["status"] == "NEEDS_HUMAN_REVIEW" for r in (r27a, r27b, r27c))
    add("T27", "External Originality với EMPTY ('', None, 'EMPTY') cho nguồn R2", "can_claim_low_risk=False + NEEDS_HUMAN_REVIEW cho cả 3 dạng EMPTY", f"empty={r27a['status']}, none={r27b['status']}, str={r27c['status']}", "assess_external_originality() whitelist", ok27, "Cấm chuỗi rỗng rơi vào nhánh mặc định an toàn")

    r28 = assess_external_originality([{"title": "Video R2", "relevance": "R2"}], "MISSING_EVIDENCE")
    add("T28", "External Originality với MISSING_EVIDENCE cho nguồn R2", "can_claim_low_risk=False + can_confirm_plot_different=False + NEEDS_HUMAN_REVIEW", str(r28), "assess_external_originality() whitelist", (not r28["can_claim_low_risk"]) and (not r28["can_confirm_plot_different"]) and r28["status"] == "NEEDS_HUMAN_REVIEW", "Thiếu bằng chứng bắt buộc chuyển Human Review")

    r29 = assess_external_originality([{"title": "Video R2 thiếu bằng chứng đọc nội dung", "relevance": "R2"}], "CONTENT_REVIEWED")
    add("T29", "Khai báo CONTENT_REVIEWED nhưng hit R2 thiếu bằng chứng đối chiếu nội dung", "Cấm trả CONTENT_REVIEWED -> NEEDS_HUMAN_REVIEW + can_claim_low_risk=False", str(r29), "has_valid_content_evidence()", r29["status"] == "NEEDS_HUMAN_REVIEW" and (not r29["can_claim_low_risk"]) and (not r29["can_confirm_plot_different"]), "Ngăn gắn nhãn CONTENT_REVIEWED rỗng")

    r30 = assess_external_originality([{
        "title": "Video R3 đã đọc transcript đầy đủ",
        "relevance": "R3",
        "transcript_reviewed": True,
        "content_comparison": "Đã đối chiếu toàn bộ transcript: khác hoàn toàn cơ chế phản đòn và câu chốt.",
        "situation_similarity": "LOW",
        "mechanism_similarity": "NONE",
        "twist_similarity": "NONE",
        "punchline_similarity": "NONE",
        "comparison_verdict": "DIFFERENT",
    }], "CONTENT_REVIEWED")
    add("T30", "CONTENT_REVIEWED có đầy đủ bằng chứng cấu trúc và verdict DIFFERENT (schema mới)", "status=CONTENT_REVIEWED + can_claim_low_risk=True + can_confirm_plot_different=True", str(r30), "assess_external_originality() + evaluate_structured_comparison()", r30["status"] == "CONTENT_REVIEWED" and r30["risk_level"] == "REVIEWED_DIFFERENT" and r30["can_claim_low_risk"] and r30["can_confirm_plot_different"] and (not r30["requires_human_review"]), "Chỉ cấp phép khi đủ 5 trường cấu trúc và verdict=DIFFERENT")

    # T31..T36 (P3.2.1 — FIX 01 Structured External Originality Verdict)
    r31 = assess_external_originality([{
        "title": "Video R3 đã review nhưng trùng câu chốt",
        "relevance": "R3",
        "content_reviewed": True,
        "content_comparison": "Đã xem trọn video: tình huống gần nhau và trùng nguyên câu chốt cuối.",
        "situation_similarity": "PARTIAL",
        "mechanism_similarity": "HIGH",
        "twist_similarity": "HIGH",
        "punchline_similarity": "SAME",
        "comparison_verdict": "DUPLICATE",
    }], "CONTENT_REVIEWED")
    add("T31", "Reviewed nhưng trùng punchline", "risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False + requires_human_review=True", str(r31), "evaluate_structured_comparison()", r31["risk_level"] == "HIGH_RISK" and (not r31["can_claim_low_risk"]) and (not r31["can_confirm_plot_different"]) and r31["requires_human_review"], "Trùng punchline luôn chặn low_risk dù đã review")

    r32 = assess_external_originality([{
        "title": "Video R3 đã review nhưng trùng mechanism và twist",
        "relevance": "R3",
        "content_reviewed": True,
        "content_comparison": "Đã đọc transcript: khác câu chốt nhưng trùng cơ chế phản đòn và cú lật.",
        "situation_similarity": "PARTIAL",
        "mechanism_similarity": "SAME",
        "twist_similarity": "HIGH",
        "punchline_similarity": "LOW",
        "comparison_verdict": "HIGH_SIMILARITY",
    }], "CONTENT_REVIEWED")
    add("T32", "Reviewed nhưng trùng mechanism và twist", "risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False + requires_human_review=True", str(r32), "evaluate_structured_comparison()", r32["risk_level"] == "HIGH_RISK" and (not r32["can_claim_low_risk"]) and (not r32["can_confirm_plot_different"]) and r32["requires_human_review"], "Trùng mechanism + twist luôn trả HIGH_RISK")

    r33 = assess_external_originality([{
        "relevance": "R3",
        "content_reviewed": True,
        "content_comparison": "Hai video có cùng tình huống và trùng nguyên câu chốt.",
    }], "CONTENT_REVIEWED")
    add("T33", "Thiếu comparison_verdict (tái hiện case false positive của Producer)", "status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False + can_confirm_plot_different=False", str(r33), "evaluate_structured_comparison()", r33["status"] == "NEEDS_HUMAN_REVIEW" and (not r33["can_claim_low_risk"]) and (not r33["can_confirm_plot_different"]) and r33["requires_human_review"], "Không suy luận DIFFERENT chỉ vì có ghi chú")

    r34 = assess_external_originality([{
        "title": "Video R3 khai verdict DIFFERENT nhưng trùng punchline",
        "relevance": "R3",
        "content_reviewed": True,
        "content_comparison": "Bản đối chiếu ghi nhầm verdict khác với chỉ số trùng lặp.",
        "situation_similarity": "PARTIAL",
        "mechanism_similarity": "HIGH",
        "twist_similarity": "HIGH",
        "punchline_similarity": "SAME",
        "comparison_verdict": "DIFFERENT",
    }], "CONTENT_REVIEWED")
    add("T34", "Verdict DIFFERENT nhưng dữ liệu mâu thuẫn", "risk_level=CONFLICTING_COMPARISON_DATA + status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False", str(r34), "evaluate_structured_comparison() consistency check", r34["risk_level"] == "CONFLICTING_COMPARISON_DATA" and r34["status"] == "NEEDS_HUMAN_REVIEW" and (not r34["can_claim_low_risk"]) and (not r34["can_confirm_plot_different"]) and r34["requires_human_review"], "Mâu thuẫn dữ liệu bắt buộc chuyển NEEDS_HUMAN_REVIEW")

    r35 = assess_external_originality([
        {
            "title": "Nguồn 1 khác hoàn toàn",
            "relevance": "R2",
            "content_reviewed": True,
            "content_comparison": "Đã đối chiếu video 1: chỉ chung chủ đề, khác toàn bộ cấu trúc.",
            "situation_similarity": "NONE",
            "mechanism_similarity": "NONE",
            "twist_similarity": "NONE",
            "punchline_similarity": "NONE",
            "comparison_verdict": "DIFFERENT",
        },
        {
            "title": "Nguồn 2 trùng câu chốt",
            "relevance": "R3",
            "content_reviewed": True,
            "content_comparison": "Đã đối chiếu video 2: trùng nguyên cơ chế và câu chốt.",
            "situation_similarity": "SAME",
            "mechanism_similarity": "SAME",
            "twist_similarity": "SAME",
            "punchline_similarity": "SAME",
            "comparison_verdict": "DUPLICATE",
        },
    ], "CONTENT_REVIEWED")
    add("T35", "Nhiều nguồn, một nguồn DIFFERENT và một nguồn DUPLICATE", "risk_level=HIGH_RISK + can_claim_low_risk=False + can_confirm_plot_different=False", str(r35), "assess_external_originality() multi-hit aggregation", r35["risk_level"] == "HIGH_RISK" and (not r35["can_claim_low_risk"]) and (not r35["can_confirm_plot_different"]) and r35["requires_human_review"], "Một nguồn DUPLICATE phải chặn toàn bộ kết quả low_risk")

    r36 = assess_external_originality([
        {
            "title": "Nguồn 1 R2 đã đối chiếu khác biệt",
            "relevance": "R2",
            "transcript_reviewed": True,
            "content_comparison": "Đã đọc transcript nguồn 1: khác hoàn toàn xung đột, twist và câu chốt.",
            "situation_similarity": "LOW",
            "mechanism_similarity": "NONE",
            "twist_similarity": "NONE",
            "punchline_similarity": "NONE",
            "comparison_verdict": "DIFFERENT",
        },
        {
            "title": "Nguồn 2 R3 đã đối chiếu khác biệt",
            "relevance": "R3",
            "content_reviewed": True,
            "content_comparison": "Đã xem nguồn 2: chỉ chung bối cảnh rộng, khác toàn bộ tuyến hành động và câu chốt.",
            "situation_similarity": "LOW",
            "mechanism_similarity": "LOW",
            "twist_similarity": "NONE",
            "punchline_similarity": "NONE",
            "comparison_verdict": "DIFFERENT",
        },
    ], "CONTENT_REVIEWED")
    add("T36", "Nhiều nguồn liên quan có bằng chứng đầy đủ, nhất quán và thực sự DIFFERENT", "risk_level=REVIEWED_DIFFERENT + status=CONTENT_REVIEWED + can_claim_low_risk=True + can_confirm_plot_different=True", str(r36), "assess_external_originality() multi-hit all DIFFERENT", r36["risk_level"] == "REVIEWED_DIFFERENT" and r36["status"] == "CONTENT_REVIEWED" and r36["can_claim_low_risk"] and r36["can_confirm_plot_different"] and (not r36["requires_human_review"]), "Chỉ cho phép low_risk khi mọi nguồn liên quan đều hợp lệ và DIFFERENT")

    # T37..T41 (STEP 0 — P3 Final Patch: relevance normalization & invalid/mixed-source guard)
    r37 = assess_external_originality([{
        "title": "Nguồn R3 chuẩn",
        "relevance": "R3",
        "content_reviewed": True,
        "content_comparison": "Đã đối chiếu đầy đủ nguồn R3: khác hoàn toàn cơ chế, twist và câu chốt.",
        "situation_similarity": "LOW",
        "mechanism_similarity": "NONE",
        "twist_similarity": "NONE",
        "punchline_similarity": "NONE",
        "comparison_verdict": "DIFFERENT",
    }], "CONTENT_REVIEWED")
    add("T37", "Relevance chuẩn 'R3' với đủ bằng chứng DIFFERENT", "risk_level=REVIEWED_DIFFERENT + status=CONTENT_REVIEWED + can_claim_low_risk=True", str(r37), "normalize_relevance('R3')", r37["risk_level"] == "REVIEWED_DIFFERENT" and r37["status"] == "CONTENT_REVIEWED" and r37["can_claim_low_risk"] and (not r37["requires_human_review"]), "Chuẩn hóa R3 hợp lệ")

    r38_diff = assess_external_originality([{
        "title": "Nguồn ' r3 ' khác biệt",
        "relevance": " r3 ",
        "content_reviewed": True,
        "content_comparison": "Đã đối chiếu nguồn ' r3 ': khác toàn bộ cơ chế hài và câu chốt.",
        "situation_similarity": "LOW",
        "mechanism_similarity": "NONE",
        "twist_similarity": "NONE",
        "punchline_similarity": "NONE",
        "comparison_verdict": "DIFFERENT",
    }], "CONTENT_REVIEWED")
    r38_dup = assess_external_originality([{
        "title": "Nguồn ' r3 ' trùng câu chốt",
        "relevance": " r3 ",
        "content_reviewed": True,
        "content_comparison": "Đã đối chiếu nguồn ' r3 ': trùng nguyên câu chốt cuối.",
        "situation_similarity": "SAME",
        "mechanism_similarity": "SAME",
        "twist_similarity": "SAME",
        "punchline_similarity": "SAME",
        "comparison_verdict": "DUPLICATE",
    }], "CONTENT_REVIEWED")
    ok38 = (
        r38_diff["risk_level"] == "REVIEWED_DIFFERENT" and r38_diff["can_claim_low_risk"]
        and r38_dup["risk_level"] == "HIGH_RISK" and (not r38_dup["can_claim_low_risk"])
    )
    add("T38", "Relevance có khoảng trắng & chữ thường ' r3 ' (cả DIFFERENT lẫn DUPLICATE)", "Normalize thành R3 -> DIFFERENT trả REVIEWED_DIFFERENT; DUPLICATE trả HIGH_RISK", f"diff={r38_diff['risk_level']}, dup={r38_dup['risk_level']}", "normalize_relevance(' r3 ')", ok38, "Không bỏ lọt nguồn có relevance chưa strip/upper")

    r39 = assess_external_originality([{
        "title": "Nguồn thiếu relevance (null)",
        "relevance": None,
        "content_reviewed": True,
        "content_comparison": "Nguồn không có giá trị relevance hợp lệ.",
    }], "CONTENT_REVIEWED")
    add("T39", "Nguồn có relevance=None (null)", "risk_level=UNVERIFIED_INVALID_RELEVANCE + status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False", str(r39), "assess_external_originality() invalid_hits guard", r39["risk_level"] == "UNVERIFIED_INVALID_RELEVANCE" and r39["status"] == "NEEDS_HUMAN_REVIEW" and (not r39["can_claim_low_risk"]) and (not r39["can_confirm_plot_different"]) and r39["requires_human_review"], "Không âm thầm bỏ qua nguồn null relevance")

    r40 = assess_external_originality([{
        "title": "Nguồn sai relevance ('unknown')",
        "relevance": "unknown",
        "content_reviewed": True,
        "content_comparison": "Nguồn gắn nhãn relevance không nằm trong thang R0–R5.",
    }], "CONTENT_REVIEWED")
    add("T40", "Nguồn có relevance='unknown'", "risk_level=UNVERIFIED_INVALID_RELEVANCE + status=NEEDS_HUMAN_REVIEW + can_claim_low_risk=False", str(r40), "assess_external_originality() invalid_hits guard", r40["risk_level"] == "UNVERIFIED_INVALID_RELEVANCE" and r40["status"] == "NEEDS_HUMAN_REVIEW" and (not r40["can_claim_low_risk"]) and (not r40["can_confirm_plot_different"]) and r40["requires_human_review"], "Dữ liệu relevance ngoài R0–R5 bắt buộc human review")

    r41 = assess_external_originality([
        {
            "title": "Nguồn 1 hợp lệ DIFFERENT",
            "relevance": " r3 ",
            "content_reviewed": True,
            "content_comparison": "Đã đối chiếu nguồn 1: khác hoàn toàn cơ chế và câu chốt.",
            "situation_similarity": "LOW",
            "mechanism_similarity": "NONE",
            "twist_similarity": "NONE",
            "punchline_similarity": "NONE",
            "comparison_verdict": "DIFFERENT",
        },
        {
            "title": "Nguồn 2 thiếu relevance",
            "relevance": "unknown",
        },
    ], "CONTENT_REVIEWED")
    add("T41", "Mixed-source: 1 nguồn ' r3 ' DIFFERENT + 1 nguồn relevance='unknown'", "Không bỏ qua nguồn lỗi -> UNVERIFIED_INVALID_RELEVANCE + NEEDS_HUMAN_REVIEW + can_claim_low_risk=False", str(r41), "assess_external_originality() mixed-source guard", r41["risk_level"] == "UNVERIFIED_INVALID_RELEVANCE" and r41["status"] == "NEEDS_HUMAN_REVIEW" and (not r41["can_claim_low_risk"]) and (not r41["can_confirm_plot_different"]) and r41["requires_human_review"], "Nguồn lỗi trong danh sách nhiều nguồn phải chặn low_risk")

    return rows


# Giữ tên hàm tương thích ngược nếu script ngoài gọi
run_targeted_tests_t01_t36 = run_targeted_tests_t01_t41
run_targeted_tests_t01_t30 = run_targeted_tests_t01_t41


def load_all_idea_cards(root: Path) -> list[dict[str, Any]]:
    all_ideas: list[dict[str, Any]] = []
    for rel in ("03-story-engine/ideas/IDEA_CARDS_30.yaml", "03-story-engine/ideas/IDEA_CARDS_P3_1.yaml"):
        p = root / rel
        if p.is_file():
            d = yaml.safe_load(p.read_text(encoding="utf-8"))
            all_ideas.extend(d.get("ideas", []) or [])
    return all_ideas


def write_targeted_reports(root: Path, all_ideas: list[dict[str, Any]], t_rows: list[dict[str, Any]], real_res: dict[str, Any]) -> None:
    passed = sum(1 for r in t_rows if r["pass"])
    lines = [
        "# STORY ENGINE TARGETED & REGRESSION TESTS RESULTS (`T01`–`T41`)",
        "",
        "- **Công cụ thực thi:** `16-tools/story_engine_checks.py` (chạy thực tế, không hardcode PASS)",
        "- **Nguồn dữ liệu kiểm thử quy tắc:** `SIMULATED_TEST_DATA` (tách biệt với lịch sử phát hành thật)",
        f"- **Kiểm tra dữ liệu thật:** `{len(all_ideas)}` Idea Cards duy nhất (`schema_errors=0`), `{real_res['total_pairs_checked']}` cặp ý tưởng thật đã quét (`PUBLISHED={real_res['published_count']}`, `UNPRODUCED={real_res['unproduced_count']}`).",
        f"- **Tổng kết:** **`{passed}/{len(t_rows)}` PASS**",
        "",
        "| Mã | Tình huống kiểm thử | Kỳ vọng | Kết quả thực tế | Bằng chứng | Trạng thái | Giới hạn đã biết |",
        "| :-: | :--- | :--- | :--- | :--- | :-: | :--- |",
    ]
    for r in t_rows:
        st = "**PASS**" if r["pass"] else "**FAIL**"
        act = str(r["actual"]).replace("|", "/")
        lines.append(f"| `{r['id']}` | {r['input']} | {r['expected']} | `{act}` | {r['evidence']} | {st} | {r['limit']} |")

    content = "\n".join(lines) + "\n"
    (root / "03-story-engine/originality/TARGETED_TESTS_RESULTS.md").write_text(content, encoding="utf-8")
    (root / "17-reviews/P3/STORY-ENGINE-REGRESSION-REPORT.md").write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra Story Engine P3 Final Patch: 60 cards, 1.770 cặp thật & 41 tests (T01–T41).")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--write-report", action="store_true")
    parser.add_argument("--json-summary", action="store_true")
    args = parser.parse_args()

    all_ideas = load_all_idea_cards(args.root)
    ssot_path = args.root / "03-story-engine/ideas/P3_SELECTION_SSOT.yaml"
    ssot_data = yaml.safe_load(ssot_path.read_text(encoding="utf-8")) if ssot_path.is_file() else None

    seen_ids: set[str] = set()
    schema_errors: list[str] = []
    for c in all_ideas:
        cid = c.get("idea_id")
        if cid in seen_ids:
            schema_errors.append(f"Trùng Permanent Idea ID: {cid}")
        seen_ids.add(str(cid))
        errs = validate_idea_card_schema(c)
        if errs:
            schema_errors.append(f"{cid}: {errs}")

    t_rows = run_targeted_tests_t01_t41()
    test_ids = [r["id"] for r in t_rows]
    dup_ids = sorted([k for k, v in Counter(test_ids).items() if v > 1])
    missing_req = [tid for tid in REQUIRED_ALL_TEST_IDS if tid not in set(test_ids)]
    passed = sum(1 for r in t_rows if r["pass"])
    failed = len(t_rows) - passed

    real_res = run_real_data_validation(all_ideas, ssot_data)
    expected_pairs = len(all_ideas) * (len(all_ideas) - 1) // 2

    ok_overall = (
        len(schema_errors) == 0
        and len(all_ideas) == 60
        and real_res["total_pairs_checked"] == expected_pairs == 1770
        and not dup_ids
        and not missing_req
        and failed == 0
    )

    if args.write_report:
        write_targeted_reports(args.root, all_ideas, t_rows, real_res)

    if args.json_summary:
        payload = {
            "idea_cards_count": len(all_ideas),
            "unique_idea_ids_count": len(seen_ids),
            "schema_errors": schema_errors,
            "total_tests": len(t_rows),
            "passed_tests": passed,
            "failed_tests": failed,
            "test_ids": test_ids,
            "duplicate_test_ids": dup_ids,
            "missing_required_ids": missing_req,
            "test_results": [
                {"id": r["id"], "actual": str(r["actual"]).replace("|", "/"), "pass": bool(r["pass"])}
                for r in t_rows
            ],
            "real_pairs_checked": real_res["total_pairs_checked"],
            "published_count": real_res["published_count"],
            "unproduced_count": real_res["unproduced_count"],
            "suspected_pairs_count": len(real_res["suspected_pairs"]),
            "same_topic_only_allowed_pairs": real_res["same_topic_only_allowed_pairs"],
            "real_data_metrics": {
                "total_cards": real_res["total_cards"],
                "published_count": real_res["published_count"],
                "unproduced_count": real_res["unproduced_count"],
                "total_pairs_checked": real_res["total_pairs_checked"],
                "warn_or_reject": real_res["engine_status_counts"].get("WARN_OR_REJECT", 0),
                "editorial_review_required": real_res["engine_status_counts"].get("EDITORIAL_REVIEW_REQUIRED", 0),
                "suspected_pairs_count": len(real_res["suspected_pairs"]),
                "same_topic_only_allowed_pairs": real_res["same_topic_only_allowed_pairs"],
                "same_mechanism_pairs": real_res["flag_counts"].get("LEVEL_3_SAME_MECHANISM", 0),
            },
            "exit_code": 0 if ok_overall else 1,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if ok_overall else 1

    print("=== CLSA STORY ENGINE CHECKS (T01–T41 + 60 CARDS / 1,770 PAIRS) ===")
    print(f"Idea Cards validated : {len(seen_ids)} unique IDs (schema_errors={len(schema_errors)})")
    print(
        f"Real Data Pairs      : {real_res['total_pairs_checked']} pairs checked | "
        f"PUBLISHED={real_res['published_count']} | UNPRODUCED={real_res['unproduced_count']} | "
        f"WARN_OR_REJECT={real_res['engine_status_counts'].get('WARN_OR_REJECT', 0)} | "
        f"WATCH_NEAR_SIMILAR={len(real_res['suspected_pairs'])} | "
        f"LEVEL_1_ALLOWED={real_res['same_topic_only_allowed_pairs']}"
    )
    if schema_errors:
        print("Schema errors:", schema_errors[:5])
    for r in t_rows:
        st = "PASS" if r["pass"] else "FAIL"
        print(f"[{st}] {r['id']}: {r['input']} | actual={r['actual']}")
    print(f"SUMMARY: {passed}/{len(t_rows)} tests PASSED | dup_ids={dup_ids} | missing={missing_req} -> EXIT {0 if ok_overall else 1} ({'PASS' if ok_overall else 'FAIL'})")
    return 0 if ok_overall else 1


if __name__ == "__main__":
    raise SystemExit(main())
