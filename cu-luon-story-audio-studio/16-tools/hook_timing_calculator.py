#!/usr/bin/env python3
"""
Công cụ tính toán timing khách quan cho Shorts Hook (P4.2/P4.2.1) và Dialogue Lab (P4.3).
Chỉ phục vụ tính toán thời lượng đọc thoại và đối chiếu timestamp — KHÔNG chấm độ hài.

Công thức cơ sở:
    speech_duration = spoken_syllables / speech_rate
    Default speech_rate = 3.4 tiếng/giây (giả định dự toán, chưa phải voice thật).

Nguyên tắc:
- Tách riêng: character_name, acting_direction, spoken_text, silent_action, pause,
  start_time, end_time, estimated_speech_duration, available_duration.
- Không đếm tên nhân vật và acting_direction.
- Chuẩn hóa số, đơn vị tiền và chữ viết tắt tiếng Việt theo cách đọc dự kiến.
- Cho phép hành động đồng thời với lời thoại (không cộng trùng thời lượng hành động song song).
- Không bỏ qua khoảng nghỉ cần thiết giữa các lượt thoại.
- Không âm thầm bỏ qua dòng thoại lỗi; kiểm tra ID đầy đủ/duy nhất, start < end,
  timeline không đảo thứ tự, và giới hạn thời lượng theo chế độ (không hardcode 5s cho P4.3).
- Đánh dấu từng lượt: PASS | TIMING_OVERFLOW | NEEDS_VOICE_VERIFICATION.

Chạy:
    python3 16-tools/hook_timing_calculator.py --mode hooks
    python3 16-tools/hook_timing_calculator.py --mode dialogue --write-audit
    python3 16-tools/hook_timing_calculator.py --run-self-tests
"""

from __future__ import annotations

import argparse
from collections import Counter
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

DEFAULT_SPEECH_RATE = 3.4  # tiếng/giây (giả định dự toán, chưa phải voice thật)
DEFAULT_TURN_PAUSE = 0.20  # khoảng nghỉ tối thiểu cho lượt có lời thoại
NARROW_MARGIN_SEC = 0.20   # biên dự phòng < 0.20s -> NEEDS_VOICE_VERIFICATION

TIMING_SOURCE_START = "<!-- TIMING_SOURCE_START -->"
TIMING_SOURCE_END = "<!-- TIMING_SOURCE_END -->"

# Hỗ trợ dấu gạch ngang thông dụng trong timestamp: en-dash (–), em-dash (—), ASCII hyphen (-)
TURN_LINE_RE = re.compile(
    r"^- `(\d+(?:\.\d+)?)\s*[–—-]\s*(\d+(?:\.\d+)?)s` \| \*\*([^*]+?):\*\* (.+)$"
)
BLIND_TURN_LINE_RE = re.compile(r"^- \*\*([^*]+?):\*\* (.+)$")

ABBREV_MAP = {
    "tv": "ti vi",
    "cod": "xê ô đê",
    "cccd": "căn cước công dân",
    "app": "áp",
    "usb": "u ét bê",
}

DIGIT_WORDS = {
    "0": "không", "1": "một", "2": "hai", "3": "ba", "4": "bốn",
    "5": "năm", "6": "sáu", "7": "bảy", "8": "tám", "9": "chín",
}


def _int_to_vi_words(n: int) -> str:
    if n < 10:
        return DIGIT_WORDS[str(n)]
    if n == 10:
        return "mười"
    if n < 20:
        return f"mười {'lăm' if n == 15 else DIGIT_WORDS[str(n - 10)]}"
    if n < 100:
        tens, ones = divmod(n, 10)
        base = f"{DIGIT_WORDS[str(tens)]} mươi"
        if ones == 0:
            return base
        if ones == 1:
            return f"{base} mốt"
        if ones == 5:
            return f"{base} lăm"
        return f"{base} {DIGIT_WORDS[str(ones)]}"
    if n < 1000:
        h, rem = divmod(n, 100)
        base = f"{DIGIT_WORDS[str(h)]} trăm"
        if rem == 0:
            return base
        if rem < 10:
            return f"{base} linh {DIGIT_WORDS[str(rem)]}"
        return f"{base} {_int_to_vi_words(rem)}"
    if n < 1_000_000:
        th, rem = divmod(n, 1000)
        base = f"{_int_to_vi_words(th)} nghìn"
        return base if rem == 0 else f"{base} {_int_to_vi_words(rem)}"
    m, rem = divmod(n, 1_000_000)
    base = f"{_int_to_vi_words(m)} triệu"
    return base if rem == 0 else f"{base} {_int_to_vi_words(rem)}"


def normalize_spoken_vietnamese(text: str) -> str:
    """Chuẩn hóa số, đơn vị tiền, phần trăm và chữ viết tắt theo cách đọc tiếng Việt dự kiến."""
    s = text.strip()
    if not s:
        return ""

    def repl_vnd(m: re.Match[str]) -> str:
        raw_num = int(m.group(1).replace(".", ""))
        return f"{_int_to_vi_words(raw_num)} đồng"

    s = re.sub(r"\b(\d{1,3}(?:\.\d{3})+)\s*đ\b", repl_vnd, s, flags=re.I)
    s = re.sub(r"\b(\d+)\s*k\b", lambda m: f"{_int_to_vi_words(int(m.group(1)))} nghìn", s, flags=re.I)
    s = re.sub(
        r"\b(\d+),(\d+)\b",
        lambda m: f"{_int_to_vi_words(int(m.group(1)))} phẩy {_int_to_vi_words(int(m.group(2)))}",
        s,
    )
    s = re.sub(r"\b(\d+)\s*%", lambda m: f"{_int_to_vi_words(int(m.group(1)))} phần trăm", s)
    s = re.sub(r"\b(\d+)\b", lambda m: _int_to_vi_words(int(m.group(1))), s)

    tokens = re.findall(r"[A-Za-zÀ-ỹ0-9]+", s)
    out: list[str] = []
    for tok in tokens:
        low = tok.lower()
        if low in ABBREV_MAP:
            out.extend(ABBREV_MAP[low].split())
        else:
            out.append(tok)
    return " ".join(out)


def count_syllables(spoken_text: str) -> tuple[int, str]:
    norm = normalize_spoken_vietnamese(spoken_text)
    if not norm:
        return 0, ""
    return len(norm.split()), norm


def _extract_scoped_text(txt: str) -> str:
    if TIMING_SOURCE_START in txt and TIMING_SOURCE_END in txt:
        start_idx = txt.index(TIMING_SOURCE_START) + len(TIMING_SOURCE_START)
        end_idx = txt.index(TIMING_SOURCE_END, start_idx)
        return txt[start_idx:end_idx]
    return txt


def parse_timed_blocks(
    md_path: Path,
    prefix: str,
    speech_rate: float = DEFAULT_SPEECH_RATE,
    min_duration: float | None = None,
    max_duration: float | None = None,
    expected_count: int | None = None,
    check_sequence: bool = True,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Parse các khối có timestamp và kiểm định chặt chẽ ID, dòng thoại, timeline và thời lượng."""
    errors: list[str] = []
    if not md_path.exists():
        return [], [f"FILE_NOT_FOUND: Không tìm thấy {md_path}"]

    scoped = _extract_scoped_text(md_path.read_text(encoding="utf-8"))
    parts = re.split(r"^## `([^`]+)`\s*$", scoped, flags=re.M)
    if len(parts) < 3:
        return [], [f"NO_BLOCKS_FOUND: Không tìm thấy block ## `{prefix}-XX` trong {md_path.name}"]

    id_re = re.compile(rf"^{re.escape(prefix)}-(\d{{2}})$")
    items: list[dict[str, Any]] = []
    seen_ids: list[str] = []

    for i in range(1, len(parts), 2):
        block_id = parts[i].strip()
        body = parts[i + 1]
        seen_ids.append(block_id)

        if not id_re.match(block_id):
            errors.append(f"INVALID_ID_FORMAT: Block `{block_id}` không đúng định dạng `{prefix}-XX`.")

        turns: list[dict[str, Any]] = []
        total_syllables = 0
        total_speech_dur = 0.0
        total_silent_dur = 0.0
        total_reaction_dur = 0.0
        total_pause_dur = 0.0
        declared_end = 0.0
        prev_start = -1.0
        prev_end = 0.0
        any_turn_overflow = False
        any_turn_verify = False

        for line_offset, raw_line in enumerate(body.splitlines(), start=1):
            s = raw_line.strip()
            if (
                not s
                or s == "---"
                or s.startswith("**Bối cảnh:**")
                or s.startswith("**Điểm cắt kết thúc:**")
                or s.startswith("<!--")
                or s.startswith("> ")
                or s.startswith("*(")
            ):
                continue

            # Mọi dòng bullet `- ` hoặc dòng chứa `**...:**` trong block đều phải đúng cú pháp lượt thoại
            if s.startswith("- ") or re.search(r"\*\*[^*]+:\*\*", s):
                m = TURN_LINE_RE.match(s)
                if not m:
                    errors.append(
                        f"MALFORMED_TURN_LINE: `{block_id}` dòng {line_offset} sai cú pháp timestamp/lượt thoại: {s}"
                    )
                    continue

                st_f, en_f = float(m.group(1)), float(m.group(2))
                char_name = m.group(3).strip()
                content = m.group(4).strip()

                if st_f < 0 or st_f >= en_f:
                    errors.append(
                        f"INVALID_TIME_RANGE: `{block_id}` lượt {len(turns) + 1} có start >= end hoặc âm (`{st_f}–{en_f}s`)."
                    )
                if turns and (st_f < prev_start - 1e-9 or st_f < prev_end - 1e-9):
                    errors.append(
                        f"REVERSED_OR_OVERLAPPING_TIMELINE: `{block_id}` lượt {len(turns) + 1} bắt đầu lúc `{st_f}s` "
                        f"trước khi lượt trước kết thúc (`{prev_end}s`)."
                    )

                prev_start = st_f
                prev_end = en_f
                avail = round(en_f - st_f, 2)
                declared_end = max(declared_end, en_f)

                directions = [d.strip() for d in re.findall(r"\*\(([^)]*)\)\*", content)]
                spoken_raw = re.sub(r"\*\([^)]*\)\*", "", content).strip()
                syl, norm_spoken = count_syllables(spoken_raw)

                if syl > 0:
                    acting_dir = "; ".join(directions)
                    silent_act = ""
                    reaction_beat = ""
                    pause = DEFAULT_TURN_PAUSE
                    est_speech = round(syl / speech_rate, 2)
                    req_dur = round(est_speech + pause, 2)
                    margin = round(avail - req_dur, 2)
                    if est_speech > avail or req_dur > avail + 0.05:
                        status = "TIMING_OVERFLOW"
                        any_turn_overflow = True
                    elif margin < NARROW_MARGIN_SEC:
                        status = "NEEDS_VOICE_VERIFICATION"
                        any_turn_verify = True
                    else:
                        status = "PASS"
                    total_syllables += syl
                    total_speech_dur += est_speech
                    total_pause_dur += pause
                else:
                    acting_dir = ""
                    dir_text = "; ".join(directions)
                    low_dir = dir_text.lower()
                    is_reaction = any(
                        kw in low_dir
                        for kw in (
                            "đứng hình", "khựng", "nhướn mày", "dừng tay",
                            "nín cười", "thở dài", "chớp mắt", "nhìn chằm chằm",
                            "nhìn ", "ngước", "đơ", "cất tiền", "rút lui",
                        )
                    )
                    if is_reaction:
                        silent_act = ""
                        reaction_beat = dir_text
                        total_reaction_dur += avail
                    else:
                        silent_act = dir_text
                        reaction_beat = ""
                        total_silent_dur += avail
                    pause = 0.0
                    est_speech = 0.0
                    if avail < 0.70:
                        status = "NEEDS_VOICE_VERIFICATION"
                        any_turn_verify = True
                    else:
                        status = "PASS"

                turns.append({
                    "turn_no": len(turns) + 1,
                    "character_name": char_name,
                    "spoken_text": spoken_raw,
                    "normalized_spoken": norm_spoken,
                    "spoken_syllables": syl,
                    "acting_direction": acting_dir,
                    "silent_action": silent_act,
                    "reaction_beat": reaction_beat,
                    "pause": pause,
                    "start_time": st_f,
                    "end_time": en_f,
                    "available_duration": avail,
                    "estimated_speech_duration": est_speech,
                    "status": status,
                })

        if not turns:
            errors.append(f"EMPTY_TURNS: Block `{block_id}` không có lượt thoại hợp lệ nào.")

        total_speech_exact = round(total_syllables / speech_rate, 2)
        total_required = round(total_speech_exact + total_silent_dur + total_reaction_dur + total_pause_dur, 2)
        exceeds_total_declared = total_speech_exact > declared_end
        exceeds_max = max_duration is not None and declared_end > max_duration + 1e-9
        below_min = min_duration is not None and declared_end < min_duration - 1e-9

        if exceeds_max:
            errors.append(
                f"EXCEEDS_MAX_DURATION: `{block_id}` dài `{declared_end:.2f}s` vượt giới hạn `{max_duration:.2f}s`."
            )
        if below_min:
            errors.append(
                f"BELOW_MIN_DURATION: `{block_id}` dài `{declared_end:.2f}s` thấp hơn mức tối thiểu `{min_duration:.2f}s`."
            )

        if any_turn_overflow or exceeds_total_declared or exceeds_max:
            overall_status = "TIMING_OVERFLOW"
        elif any_turn_verify or (declared_end - total_required < 0.15):
            overall_status = "NEEDS_VOICE_VERIFICATION"
        else:
            overall_status = "PASS"

        items.append({
            "hook_id": block_id,
            "turns": turns,
            "total_syllables": total_syllables,
            "total_speech_duration": total_speech_exact,
            "total_silent_duration": round(total_silent_dur, 2),
            "total_reaction_duration": round(total_reaction_dur, 2),
            "total_pause_duration": round(total_pause_dur, 2),
            "total_required_duration": total_required,
            "declared_end": round(declared_end, 2),
            "exceeds_total_declared": exceeds_total_declared,
            "overall_status": overall_status,
        })

    # Kiểm tra trùng ID
    for bid, cnt in Counter(seen_ids).items():
        if cnt > 1:
            errors.append(f"DUPLICATE_ID: ID `{bid}` xuất hiện {cnt} lần.")

    # Kiểm tra số lượng kỳ vọng
    if expected_count is not None and len(items) != expected_count:
        errors.append(f"COUNT_MISMATCH: Thực tế có {len(items)} block `{prefix}`, kỳ vọng {expected_count}.")

    # Kiểm tra tính liên tục của ID (01..N)
    if check_sequence and seen_ids:
        target_n = expected_count if expected_count is not None else len(set(seen_ids))
        expected_ids = [f"{prefix}-{idx:02d}" for idx in range(1, target_n + 1)]
        missing = [eid for eid in expected_ids if eid not in set(seen_ids)]
        if missing:
            errors.append(f"MISSING_ID: Thiếu ID theo chuỗi liên tục: {', '.join(missing)}.")

    return items, errors


def parse_blind_test_hooks(md_path: Path, prefix: str, speech_rate: float = DEFAULT_SPEECH_RATE) -> list[dict[str, Any]]:
    """Hàm tương thích ngược trả về danh sách block."""
    items, _ = parse_timed_blocks(md_path, prefix, speech_rate=speech_rate)
    return items


def verify_dialogue_blind_test_parity(
    timed_items: list[dict[str, Any]],
    blind_test_path: Path,
    prefix: str = "PPB",
) -> list[str]:
    """Đối chiếu 100% tên nhân vật và lời thoại giữa nguồn timing và file Blind Test."""
    errors: list[str] = []
    if not blind_test_path.exists():
        return [f"BLIND_TEST_NOT_FOUND: Không tìm thấy {blind_test_path}"]

    txt = blind_test_path.read_text(encoding="utf-8")
    parts = re.split(r"^## `([^`]+)`\s*$", txt, flags=re.M)
    blind_map: dict[str, list[tuple[str, str]]] = {}

    for i in range(1, len(parts), 2):
        bid = parts[i].strip()
        body = parts[i + 1]
        turns: list[tuple[str, str]] = []
        for raw_line in body.splitlines():
            s = raw_line.strip()
            if not s or s == "---" or s.startswith("**Bối cảnh:**"):
                continue
            m = BLIND_TURN_LINE_RE.match(s)
            if m:
                char_name = m.group(1).strip()
                spoken_raw = re.sub(r"\*\([^)]*\)\*", "", m.group(2)).strip()
                turns.append((char_name, spoken_raw))
        blind_map[bid] = turns

    timed_ids = [item["hook_id"] for item in timed_items]
    if set(timed_ids) != set(blind_map.keys()):
        errors.append(
            f"BLIND_TEST_MISMATCH: Tập ID không khớp giữa nguồn timing ({sorted(timed_ids)}) "
            f"và {blind_test_path.name} ({sorted(blind_map.keys())})."
        )
        return errors

    for item in timed_items:
        bid = item["hook_id"]
        t_pairs = [(t["character_name"], t["spoken_text"]) for t in item["turns"]]
        b_pairs = blind_map[bid]
        if len(t_pairs) != len(b_pairs):
            errors.append(
                f"BLIND_TEST_MISMATCH: `{bid}` lệch số lượt (timing={len(t_pairs)}, blind={len(b_pairs)})."
            )
            continue
        for idx, ((tc, ts), (bc, bs)) in enumerate(zip(t_pairs, b_pairs), start=1):
            if tc != bc or ts != bs:
                errors.append(
                    f"BLIND_TEST_MISMATCH: `{bid}` lượt {idx} lệch nội dung "
                    f"(timing=`{tc}: {ts}` vs blind=`{bc}: {bs}`)."
                )
    return errors


def render_audit_markdown(old_hooks: list[dict[str, Any]], new_hooks: list[dict[str, Any]], speech_rate: float) -> str:
    old_n = len(old_hooks)
    new_n = len(new_hooks)
    old_total_over = sum(1 for h in old_hooks if h["exceeds_total_declared"])
    old_any_over = sum(1 for h in old_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_over = sum(1 for h in new_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_pass = sum(1 for h in new_hooks if h["overall_status"] == "PASS")
    new_verify = sum(1 for h in new_hooks if h["overall_status"] == "NEEDS_VOICE_VERIFICATION")

    lines = [
        f"# HOOK TIMING AUDIT — ĐỐI CHIẾU {old_n} HOOK CŨ (P4.2) VÀ {new_n} HOOK MỚI (P4.2.1)",
        "",
        "- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py` (không chấm độ hài).",
        f"- **Giả định dự toán:** `speech_rate = {speech_rate} tiếng/giây`, `pause = {DEFAULT_TURN_PAUSE:.2f}s` cho mỗi lượt có thoại, **chưa phải voice thật**.",
        "- **Quy tắc đếm:** Không đếm tên nhân vật và `acting_direction`; hành động song song với thoại không cộng trùng thời lượng; hành động câm độc lập giữ nguyên quỹ thời gian `silent_action`.",
        "",
        "## 1. Tóm tắt đối chiếu tổng thể",
        f"- **{old_n} hook cũ (`HK`):** **`{old_total_over}/{old_n}`** hook có tổng `speech_duration > declared_end`; **`{old_any_over}/{old_n}`** hook bị `TIMING_OVERFLOW` khi tính chi tiết từng lượt.",
        f"- **{new_n} hook mới (`H2`):** **`{new_over}/{new_n}`** `TIMING_OVERFLOW` (`{new_pass}/{new_n}` `PASS`, `{new_verify}/{new_n}` `NEEDS_VOICE_VERIFICATION`), toàn bộ kiểm tra trong khung `0–5.0s` ở đúng `{speech_rate} tiếng/giây`.",
        "",
        "---",
        "",
        f"## 2. Bảng tổng hợp {old_n} Hook cũ (`17-reviews/P4.2/HOOK-BLIND-TEST.md`)",
        "",
        "| Mã cũ | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]
    for h in old_hooks:
        lines.append(
            f"| `{h['hook_id']}` | `{len(h['turns'])}` | `{h['total_syllables']}` | `{h['total_speech_duration']:.2f}s` | `{h['total_silent_duration']:.2f}s` | `{h['total_pause_duration']:.2f}s` | `{h['total_required_duration']:.2f}s` | `{h['declared_end']:.2f}s` | `{h['overall_status']}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        f"## 3. Bảng tổng hợp {new_n} Hook mới (`17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md`)",
        "",
        "| Mã mới | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ])
    for h in new_hooks:
        lines.append(
            f"| `{h['hook_id']}` | `{len(h['turns'])}` | `{h['total_syllables']}` | `{h['total_speech_duration']:.2f}s` | `{h['total_silent_duration']:.2f}s` | `{h['total_pause_duration']:.2f}s` | `{h['total_required_duration']:.2f}s` | `{h['declared_end']:.2f}s` | `{h['overall_status']}` |"
        )

    def append_turn_table(title: str, group: list[dict[str, Any]]) -> None:
        lines.extend([
            "",
            "---",
            "",
            f"## {title}",
            "",
            "| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |",
            "| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |",
        ])
        for h in group:
            for t in h["turns"]:
                sp = f"{t['spoken_text']} (`{t['spoken_syllables']}`)" if t["spoken_syllables"] > 0 else "—"
                ad = t["acting_direction"] or "—"
                sa = t["silent_action"] or "—"
                lines.append(
                    f"| `{h['hook_id']}` | `{t['turn_no']}` | {t['character_name']} | {sp} | {ad} | {sa} | `{t['pause']:.2f}s` | `{t['start_time']:.1f}–{t['end_time']:.1f}s` | `{t['available_duration']:.2f}s` | `{t['estimated_speech_duration']:.2f}s` | `{t['status']}` |"
                )

    append_turn_table(f"4. Chi tiết từng lượt — {new_n} Hook mới", new_hooks)
    append_turn_table(f"5. Chi tiết từng lượt — {old_n} Hook cũ", old_hooks)

    return "\n".join(lines) + "\n"


def render_dialogue_audit_markdown(
    dialogues: list[dict[str, Any]],
    speech_rate: float,
    min_duration: float,
    max_duration: float,
    phase_label: str = "P4.3",
    title_prefix: str = "DIALOGUE TIMING AUDIT",
    blind_filename: str = "PING-PONG-BLIND-TEST.md",
    prefix: str = "PPB",
    mode_name: str = "dialogue",
) -> str:
    n = len(dialogues)
    over = sum(1 for d in dialogues if d["overall_status"] == "TIMING_OVERFLOW")
    passed = sum(1 for d in dialogues if d["overall_status"] == "PASS")
    verify = sum(1 for d in dialogues if d["overall_status"] == "NEEDS_VOICE_VERIFICATION")

    lines = [
        f"# {title_prefix} — KIỂM ĐỊNH THỜI LƯỢNG {n} ĐOẠN THOẠI ({phase_label})",
        "",
        f"- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode {mode_name}` (không chấm độ hài, không dùng giới hạn cứng 5s của Hook Engine).",
        f"- **Giả định dự toán (`ESTIMATED` — `NEEDS_VOICE_VERIFICATION`):** `speech_rate = {speech_rate} tiếng/giây`, `pause = {DEFAULT_TURN_PAUSE:.2f}s` cho mỗi lượt có thoại, khung mục tiêu `{min_duration:.1f}–{max_duration:.1f}s` (**chưa phải voice thật**).",
        f"- **Đối chiếu đồng bộ:** 100% tên nhân vật và lời thoại trong nguồn timestamp đã được đối chiếu khớp tuyệt đối với [{blind_filename}]({blind_filename}).",
        "",
        "## 1. Tóm tắt kiểm định tổng thể",
        f"- **Tổng số đoạn kiểm định:** **`{n}`** (`{prefix}-01`..`{prefix}-{n:02d}`).",
        f"- **Kết quả timing:** **`{over}/{n}`** `TIMING_OVERFLOW`, **`{passed}/{n}`** `PASS`, **`{verify}/{n}`** `NEEDS_VOICE_VERIFICATION`.",
        f"- **Phạm vi thời lượng thực tế (`ESTIMATED`):** `{min(d['declared_end'] for d in dialogues):.1f}s` – `{max(d['declared_end'] for d in dialogues):.1f}s` (đạt khung `{min_duration:.1f}–{max_duration:.1f}s` ở đúng `{speech_rate} tiếng/giây`, không tăng tốc độ đọc).",
        "",
        "---",
        "",
        f"## 2. Bảng tổng hợp {n} đoạn ({phase_label})",
        "",
        "| Mã Blind | Số lượt | Tiếng thoại | `speech_dur` (`3.4/s`) | `silent_act` | `pause` | Tổng cần | Khai báo | Trạng thái tổng |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]
    for d in dialogues:
        lines.append(
            f"| `{d['hook_id']}` | `{len(d['turns'])}` | `{d['total_syllables']}` | `{d['total_speech_duration']:.2f}s` | `{d['total_silent_duration']:.2f}s` | `{d['total_pause_duration']:.2f}s` | `{d['total_required_duration']:.2f}s` | `{d['declared_end']:.2f}s` | `{d['overall_status']}` |"
        )

    lines.extend([
        "",
        "---",
        "",
        f"## 3. Chi tiết từng lượt thoại — {n} đoạn ({phase_label})",
        "",
        "| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái |",
        "| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |",
    ])
    for d in dialogues:
        for t in d["turns"]:
            sp = f"{t['spoken_text']} (`{t['spoken_syllables']}`)" if t["spoken_syllables"] > 0 else "—"
            ad = t["acting_direction"] or "—"
            sa = t["silent_action"] or "—"
            lines.append(
                f"| `{d['hook_id']}` | `{t['turn_no']}` | {t['character_name']} | {sp} | {ad} | {sa} | `{t['pause']:.2f}s` | `{t['start_time']:.1f}–{t['end_time']:.1f}s` | `{t['available_duration']:.2f}s` | `{t['estimated_speech_duration']:.2f}s` | `{t['status']}` |"
            )

    return "\n".join(lines) + "\n"


def evaluate_timing_sensitivity(
    md_path: Path,
    prefix: str,
    min_duration: float | None = None,
    max_duration: float | None = None,
    expected_count: int | None = None,
    rates: tuple[float, float, float] = (3.2, 3.4, 3.6),
) -> tuple[list[dict[str, Any]], dict[float, list[dict[str, Any]]], list[str]]:
    """Đánh giá độ nhạy timing ở 3 tốc độ dự toán (3.2 / 3.4 / 3.6 tiếng/s) trên cùng mốc thời gian."""
    by_rate: dict[float, list[dict[str, Any]]] = {}
    base_errors: list[str] = []
    for r in rates:
        items, errs = parse_timed_blocks(
            md_path,
            prefix=prefix,
            speech_rate=r,
            min_duration=min_duration,
            max_duration=max_duration,
            expected_count=expected_count,
        )
        by_rate[r] = items
        if r == 3.4:
            base_errors = errs

    rows: list[dict[str, Any]] = []
    base_items = by_rate[3.4]
    idx_maps = {r: {it["hook_id"]: it for it in items} for r, items in by_rate.items()}

    for base in base_items:
        bid = base["hook_id"]
        it32 = idx_maps[3.2][bid]
        it34 = idx_maps[3.4][bid]
        it36 = idx_maps[3.6][bid]
        if it34["overall_status"] == "TIMING_OVERFLOW":
            cls = "TIMING_REWORK"
        elif it32["overall_status"] == "TIMING_OVERFLOW":
            cls = "VOICE_SENSITIVE"
        else:
            cls = "ROBUST"
        rows.append({
            "hook_id": bid,
            "turns_count": len(it34["turns"]),
            "total_syllables": it34["total_syllables"],
            "speech_32": it32["total_speech_duration"],
            "speech_34": it34["total_speech_duration"],
            "speech_36": it36["total_speech_duration"],
            "silent": it34["total_silent_duration"],
            "pause": it34["total_pause_duration"],
            "declared_end": it34["declared_end"],
            "status_32": it32["overall_status"],
            "status_34": it34["overall_status"],
            "status_36": it36["overall_status"],
            "sensitivity": cls,
        })
    return rows, by_rate, base_errors


def render_twist_sensitivity_audit_markdown(
    rows: list[dict[str, Any]],
    base_items: list[dict[str, Any]],
    min_duration: float,
    max_duration: float,
    blind_filename: str = "TWIST-BLIND-TEST.md",
) -> str:
    n = len(rows)
    robust = sum(1 for r in rows if r["sensitivity"] == "ROBUST")
    sensitive = sum(1 for r in rows if r["sensitivity"] == "VOICE_SENSITIVE")
    rework = sum(1 for r in rows if r["sensitivity"] == "TIMING_REWORK")
    over32 = sum(1 for r in rows if r["status_32"] == "TIMING_OVERFLOW")
    over34 = sum(1 for r in rows if r["status_34"] == "TIMING_OVERFLOW")
    over36 = sum(1 for r in rows if r["status_36"] == "TIMING_OVERFLOW")

    lines = [
        f"# TWIST TIMING AUDIT — KIỂM ĐỊNH ĐỘ NHẠY 3 TỐC ĐỘ CHO {n} ĐOẠN (P4.5)",
        "",
        "- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode twist` (không chấm độ hài, không giả định tốc độ voice chính thức).",
        f"- **Giả định dự toán (`ESTIMATED` — `NEEDS_VOICE_VERIFICATION`):** Kiểm tra đồng thời ở 3 tốc độ `3.2` / `3.4` / `3.6 tiếng/giây`, `pause = {DEFAULT_TURN_PAUSE:.2f}s` cho mỗi lượt có thoại, khung mục tiêu `{min_duration:.1f}–{max_duration:.1f}s`.",
        f"- **Đối chiếu đồng bộ:** 100% tên nhân vật và lời thoại trong nguồn timestamp đã được đối chiếu khớp tuyệt đối với [{blind_filename}]({blind_filename}).",
        "",
        "## 1. Tóm tắt độ nhạy timing 3 tốc độ",
        f"- **Tổng số đoạn kiểm định:** **`{n}`** (`TWT-01`..`TWT-{n:02d}`), phạm vi thời lượng `{min(r['declared_end'] for r in rows):.1f}s` – `{max(r['declared_end'] for r in rows):.1f}s`.",
        f"- **Tỷ lệ overflow theo tốc độ:** `3.2 tiếng/s`: **`{over32}/{n}`** | `3.4 tiếng/s`: **`{over34}/{n}`** | `3.6 tiếng/s`: **`{over36}/{n}`**.",
        f"- **Phân loại độ nhạy:** **`{robust}/{n}` `ROBUST`** | **`{sensitive}/{n}` `VOICE_SENSITIVE`** | **`{rework}/{n}` `TIMING_REWORK`**.",
        "",
        "---",
        "",
        f"## 2. Bảng độ nhạy 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/s`) — {n} đoạn P4.5",
        "",
        "| Mã Blind | Số lượt | Tiếng thoại | `speech@3.2` | `speech@3.4` | `speech@3.6` | `silent` | `pause` | Khai báo | Trạng thái `3.2` | Trạng thái `3.4` | Trạng thái `3.6` | Phân loại |",
        "| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]
    for r in rows:
        lines.append(
            f"| `{r['hook_id']}` | `{r['turns_count']}` | `{r['total_syllables']}` | `{r['speech_32']:.2f}s` | `{r['speech_34']:.2f}s` | `{r['speech_36']:.2f}s` | `{r['silent']:.2f}s` | `{r['pause']:.2f}s` | `{r['declared_end']:.2f}s` | `{r['status_32']}` | `{r['status_34']}` | `{r['status_36']}` | **`{r['sensitivity']}`** |"
        )

    lines.extend([
        "",
        "---",
        "",
        f"## 3. Chi tiết từng lượt thoại tại mức chuẩn `3.4 tiếng/s` — {n} đoạn P4.5",
        "",
        "| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `pause` | `start–end` | `avail` | `est_speech` | Trạng thái (`3.4`) |",
        "| :-: | :-: | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |",
    ])
    for d in base_items:
        for t in d["turns"]:
            sp = f"{t['spoken_text']} (`{t['spoken_syllables']}`)" if t["spoken_syllables"] > 0 else "—"
            ad = t["acting_direction"] or "—"
            sa = t["silent_action"] or "—"
            lines.append(
                f"| `{d['hook_id']}` | `{t['turn_no']}` | {t['character_name']} | {sp} | {ad} | {sa} | `{t['pause']:.2f}s` | `{t['start_time']:.1f}–{t['end_time']:.1f}s` | `{t['available_duration']:.2f}s` | `{t['estimated_speech_duration']:.2f}s` | `{t['status']}` |"
            )

    return "\n".join(lines) + "\n"


def run_self_tests() -> int:
    """Chạy 8 bài test tự kiểm định (gồm negative CLI tests cho 3 lỗi P4.2.1 và chế độ Dialogue P4.3)."""
    script_path = Path(__file__).resolve()
    results: list[tuple[str, bool, str]] = []

    with tempfile.TemporaryDirectory(prefix="clsa_timing_test_") as tmp:
        tmp_dir = Path(tmp)

        def run_cli(md_text: str, name: str, extra_args: list[str]) -> subprocess.CompletedProcess[str]:
            p = tmp_dir / name
            p.write_text(md_text, encoding="utf-8")
            cmd = [sys.executable, str(script_path), "--input", str(p), *extra_args]
            return subprocess.run(cmd, capture_output=True, text=True, check=False)

        # ST01: Hook 5.0s hợp lệ dùng cả en-dash (–) và ASCII hyphen (-) -> EXIT 0
        st01_md = (
            "## `H2-01`\n"
            "- `0.0–2.0s` | **Bác Tám:** *(gọi qua tường)* Vòi nay yếu thế chú?\n"
            "- `2.0-5.0s` | **Bố Lé:** *(khựng tay)* Hỏi làm gì?\n"
        )
        r1 = run_cli(st01_md, "st01.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "1"])
        results.append(("ST01_VALID_5S_DASH_VARIANTS", r1.returncode == 0, f"exit={r1.returncode}"))

        # ST02 (Bug #1): Hook dài 6.0s vượt giới hạn 5.0s -> EXIT 1
        st02_md = (
            "## `H2-01`\n"
            "- `0.0–2.5s` | **Bác Tám:** Vòi nay yếu thế chú?\n"
            "- `2.5–6.0s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r2 = run_cli(st02_md, "st02.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "1"])
        ok2 = r2.returncode != 0 and "EXCEEDS_MAX_DURATION" in (r2.stdout + r2.stderr)
        results.append(("ST02_BUG1_6S_HOOK_MUST_FAIL", ok2, f"exit={r2.returncode}"))

        # ST03 (Bug #2): Timestamp sai dấu phân cách (~) không được bỏ qua âm thầm -> EXIT 1
        st03_md = (
            "## `H2-01`\n"
            "- `0.0~2.0s` | **Bác Tám:** Vòi nay yếu thế chú?\n"
            "- `2.0–4.0s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r3 = run_cli(st03_md, "st03.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "1"])
        ok3 = r3.returncode != 0 and "MALFORMED_TURN_LINE" in (r3.stdout + r3.stderr)
        results.append(("ST03_BUG2_BAD_SEPARATOR_MUST_FAIL", ok3, f"exit={r3.returncode}"))

        # ST04 (Bug #3): Trùng Hook ID (H2-01 xuất hiện 2 lần) -> EXIT 1
        st04_md = (
            "## `H2-01`\n"
            "- `0.0–2.5s` | **Bác Tám:** Vòi nay yếu thế chú?\n\n"
            "## `H2-01`\n"
            "- `0.0–2.5s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r4 = run_cli(st04_md, "st04.md", ["--prefix", "H2", "--max-duration", "5.0"])
        ok4 = r4.returncode != 0 and "DUPLICATE_ID" in (r4.stdout + r4.stderr)
        results.append(("ST04_BUG3_DUPLICATE_ID_MUST_FAIL", ok4, f"exit={r4.returncode}"))

        # ST05: start >= end -> EXIT 1
        st05_md = (
            "## `H2-01`\n"
            "- `2.0–2.0s` | **Bác Tám:** Vòi nay yếu thế?\n"
            "- `3.0–1.5s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r5 = run_cli(st05_md, "st05.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "1"])
        ok5 = r5.returncode != 0 and "INVALID_TIME_RANGE" in (r5.stdout + r5.stderr)
        results.append(("ST05_START_GE_END_MUST_FAIL", ok5, f"exit={r5.returncode}"))

        # ST06: Timeline đảo thứ tự -> EXIT 1
        st06_md = (
            "## `H2-01`\n"
            "- `0.0–2.5s` | **Bác Tám:** Vòi nay yếu thế?\n"
            "- `1.5–3.5s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r6 = run_cli(st06_md, "st06.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "1"])
        ok6 = r6.returncode != 0 and "REVERSED_OR_OVERLAPPING_TIMELINE" in (r6.stdout + r6.stderr)
        results.append(("ST06_REVERSED_TIMELINE_MUST_FAIL", ok6, f"exit={r6.returncode}"))

        # ST07: Thiếu ID / lệch số lượng + kiểm tra không hardcode số 7 trong output
        st07_md = (
            "## `H2-01`\n"
            "- `0.0–2.0s` | **Bác Tám:** Vòi nay yếu?\n\n"
            "## `H2-03`\n"
            "- `0.0–2.0s` | **Bố Lé:** Hỏi làm gì?\n"
        )
        r7 = run_cli(st07_md, "st07.md", ["--prefix", "H2", "--max-duration", "5.0", "--expected-count", "3"])
        out7 = r7.stdout + r7.stderr
        ok7 = (
            r7.returncode != 0
            and "COUNT_MISMATCH" in out7
            and "MISSING_ID" in out7
            and "(2)" in out7
            and "(7)" not in out7
        )
        results.append(("ST07_MISSING_ID_AND_DYNAMIC_COUNT", ok7, f"exit={r7.returncode}"))

        # ST08: Dialogue mode 10–18s (không hardcode 5s cho P4.3)
        st08_ok_md = (
            "## `PPB-01`\n"
            "- `0.0–3.5s` | **Cu Lươn:** Mẹ ơi lớp con đóng quỹ năm chục.\n"
            "- `3.5–7.5s` | **Mẹ Lé:** Đọc số tài khoản cô giáo đây.\n"
            "- `7.5–11.0s` | **Cu Lươn:** Cô bảo nộp tiền mặt ạ.\n"
            "- `11.0–14.5s` | **Mẹ Lé:** Để mẹ nhắn hỏi cô luôn.\n"
        )
        r8_ok = run_cli(
            st08_ok_md, "st08_ok.md",
            ["--prefix", "PPB", "--min-duration", "10.0", "--max-duration", "18.0", "--expected-count", "1"],
        )
        st08_short_md = (
            "## `PPB-01`\n"
            "- `0.0–4.0s` | **Cu Lươn:** Mẹ ơi đóng quỹ.\n"
            "- `4.0–8.5s` | **Mẹ Lé:** Đưa số tài khoản đây.\n"
        )
        r8_short = run_cli(
            st08_short_md, "st08_short.md",
            ["--prefix", "PPB", "--min-duration", "10.0", "--max-duration", "18.0", "--expected-count", "1"],
        )
        st08_long_md = (
            "## `PPB-01`\n"
            "- `0.0–9.5s` | **Cu Lươn:** Mẹ ơi lớp con đóng quỹ năm chục.\n"
            "- `9.5–19.2s` | **Mẹ Lé:** Đọc số tài khoản cô giáo đây.\n"
        )
        r8_long = run_cli(
            st08_long_md, "st08_long.md",
            ["--prefix", "PPB", "--min-duration", "10.0", "--max-duration", "18.0", "--expected-count", "1"],
        )
        ok8 = (
            r8_ok.returncode == 0
            and r8_short.returncode != 0
            and "BELOW_MIN_DURATION" in (r8_short.stdout + r8_short.stderr)
            and r8_long.returncode != 0
            and "EXCEEDS_MAX_DURATION" in (r8_long.stdout + r8_long.stderr)
        )
        results.append((
            "ST08_DIALOGUE_10_18S_BOUNDS",
            ok8,
            f"ok={r8_ok.returncode}, short={r8_short.returncode}, long={r8_long.returncode}",
        ))

        # ST09: Kiểm tra phân loại độ nhạy 3 tốc độ (3.2 / 3.4 / 3.6 tiếng/s): ROBUST, VOICE_SENSITIVE, TIMING_REWORK
        st09_path = tmp_dir / "st09.md"
        st09_path.write_text(
            "## `TWT-01`\n"
            "- `0.0–4.5s` | **Cu Lươn:** Mẹ ơi đóng quỹ lớp năm chục.\n"
            "- `4.5–9.0s` | **Mẹ Lé:** Đọc số tài khoản cô đây.\n"
            "- `9.0–13.0s` | **Cu Lươn:** Cô thu tiền mặt ạ.\n\n"
            "## `TWT-02`\n"
            "- `0.0–3.25s` | **Bác Tám:** Hôm qua năm phút đầy gốc. Nay mới ướt mặt.\n"
            "- `3.25–8.0s` | **Bố Lé:** Nước nhà em yếu thật.\n"
            "- `8.0–13.0s` | **Bác Tám:** Không sao, bên này vẫn nhỏ đều.\n\n"
            "## `TWT-03`\n"
            "- `0.0–2.0s` | **Bác Tám:** Hôm qua năm phút đầy gốc. Nay mới ướt mặt.\n"
            "- `2.0–7.5s` | **Bố Lé:** Nước nhà em yếu thật.\n"
            "- `7.5–13.0s` | **Bác Tám:** Không sao, bên này vẫn nhỏ đều.\n",
            encoding="utf-8",
        )
        rows9, _, errs9 = evaluate_timing_sensitivity(
            st09_path, prefix="TWT", min_duration=12.0, max_duration=25.0, expected_count=3
        )
        cls_map = {r["hook_id"]: r["sensitivity"] for r in rows9}
        ok9 = (
            not errs9
            and cls_map.get("TWT-01") == "ROBUST"
            and cls_map.get("TWT-02") == "VOICE_SENSITIVE"
            and cls_map.get("TWT-03") == "TIMING_REWORK"
        )
        results.append(("ST09_SENSITIVITY_3_RATES", ok9, f"classes={cls_map}"))

    print("=== HOOK TIMING CALCULATOR SELF-TESTS ===")
    passed = 0
    for name, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print(f"[{tag}] {name}: {detail}")
    print(f"SUMMARY: {passed}/{len(results)} PASS")
    return 0 if passed == len(results) else 1


def _classify_duration_tier(sec: float) -> str:
    if sec <= 15.0:
        return "Micro Short (10–15s)"
    if sec <= 25.0:
        return "Standard Short (16–25s)"
    return "Extended Short (26–35s)"


def render_fullscript_audit_markdown(
    rows: list[dict[str, Any]],
    base_items: list[dict[str, Any]],
    min_duration: float,
    max_duration: float,
    blind_filename: str = "FULL-SCRIPT-BLIND-TEST.md",
    phase_label: str = "P4.6",
    prefix: str = "FSB",
) -> str:
    n = len(rows)
    robust = sum(1 for r in rows if r["sensitivity"] == "ROBUST")
    sensitive = sum(1 for r in rows if r["sensitivity"] == "VOICE_SENSITIVE")
    rework = sum(1 for r in rows if r["sensitivity"] == "TIMING_REWORK")

    lines = [
        f"# FULL SCRIPT TIMING AUDIT — KIỂM ĐỊNH ĐỘ NHẠY 3 TỐC ĐỘ CHO {n} KỊCH BẢN ({phase_label})",
        "",
        f"- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py --mode fullscript` (đọc trực tiếp nguồn sự thật duy nhất từ [{blind_filename}]({blind_filename}), không chấm độ hài).",
        f"- **3 tốc độ dự toán (`ESTIMATED` — chưa phải voice thật, chưa sinh audio):** `3.2 tiếng/giây`, `3.4 tiếng/giây`, `3.6 tiếng/giây`; `pause = {DEFAULT_TURN_PAUSE:.2f}s`/lượt thoại; khung linh hoạt `{min_duration:.1f}–{max_duration:.1f}s`.",
        "- **Nguyên tắc tách lớp:** Tách riêng `spoken_text`, `acting_direction` (song song — không tính trùng thời lượng), `silent_action`, `pause`, `reaction_beat`, và `total_estimated_duration`.",
        "",
        "## 1. Tóm tắt độ nhạy timing tổng thể",
        f"- **Tổng số kịch bản kiểm định:** **`{n}`** (`{prefix}-01`..`{prefix}-{n:02d}`).",
        f"- **Phân loại 3 tốc độ:** **`{robust}/{n}`** `ROBUST` | **`{sensitive}/{n}`** `VOICE_SENSITIVE` | **`{rework}/{n}`** `TIMING_REWORK`.",
        f"- **Phạm vi thời lượng thực tế (`ESTIMATED`):** `{min(r['declared_end'] for r in rows):.1f}s` – `{max(r['declared_end'] for r in rows):.1f}s`.",
        "",
        "---",
        "",
        f"## 2. Ma trận độ nhạy 3 tốc độ (`3.2` / `3.4` / `3.6 tiếng/s`) — {n} kịch bản",
        "",
        "| Mã | Phân khúc thời lượng | Lượt | Tiếng | `speech (3.4)` | `silent_act` | `reaction_beat` | `pause` | `total_est` | `3.2/s` | `3.4/s` | `3.6/s` | Phân loại |",
        "| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]
    for r, b in zip(rows, base_items):
        tier = _classify_duration_tier(r["declared_end"])
        lines.append(
            f"| `{r['hook_id']}` | {tier} | `{r['turns_count']}` | `{r['total_syllables']}` | "
            f"`{b['total_speech_duration']:.2f}s` | `{b['total_silent_duration']:.2f}s` | `{b['total_reaction_duration']:.2f}s` | "
            f"`{b['total_pause_duration']:.2f}s` | `{r['declared_end']:.1f}s` | "
            f"`{r['status_32']}` | `{r['status_34']}` | `{r['status_36']}` | **`{r['sensitivity']}`** |"
        )

    lines.extend([
        "",
        "---",
        "",
        f"## 3. Chi tiết tách lớp từng lượt thoại ở mức cơ sở `3.4 tiếng/giây` — {n} kịch bản",
        "",
        "| Mã | Lượt | Nhân vật | `spoken_text` (số tiếng) | `acting_direction` (song song) | `silent_action` | `reaction_beat` | `pause` | `start–end` | `avail` | `est_3.4` | Trạng thái |",
        "| :-: | :-: | :--- | :--- | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: |",
    ])
    for b in base_items:
        for t in b["turns"]:
            sp = f"{t['spoken_text']} (`{t['spoken_syllables']}`)" if t["spoken_syllables"] > 0 else "—"
            ad = t["acting_direction"] or "—"
            sa = t["silent_action"] or "—"
            rb = t["reaction_beat"] or "—"
            lines.append(
                f"| `{b['hook_id']}` | `{t['turn_no']}` | {t['character_name']} | {sp} | {ad} | {sa} | {rb} | `{t['pause']:.2f}s` | `{t['start_time']:.1f}–{t['end_time']:.1f}s` | `{t['available_duration']:.2f}s` | `{t['estimated_speech_duration']:.2f}s` | `{t['status']}` |"
            )

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Tính timing khách quan cho Shorts Hook (P4.2/P4.2.1) và Dialogue Lab (P4.3)."
    )
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--mode", choices=["hooks", "dialogue", "comedy", "twist", "fullscript"], default="hooks")
    parser.add_argument("--input", type=Path, default=None, help="Kiểm tra một file markdown độc lập.")
    parser.add_argument("--source", type=Path, default=None, help="Ghi đè file nguồn cho chế độ fullscript.")
    parser.add_argument("--audit-output", type=Path, default=None, help="Ghi đè đường dẫn xuất báo cáo audit.")
    parser.add_argument("--phase-label", type=str, default=None, help="Nhãn phase cho báo cáo audit.")
    parser.add_argument("--blind-test", type=Path, default=None, help="File Blind Test đối chiếu parity (chế độ dialogue).")
    parser.add_argument("--prefix", type=str, default=None)
    parser.add_argument("--speech-rate", type=float, default=DEFAULT_SPEECH_RATE)
    parser.add_argument("--min-duration", type=float, default=None)
    parser.add_argument("--max-duration", type=float, default=None)
    parser.add_argument("--expected-count", type=int, default=None)
    parser.add_argument("--write-audit", action="store_true")
    parser.add_argument("--run-self-tests", action="store_true")
    args = parser.parse_args()

    if args.run_self_tests:
        return run_self_tests()

    # Chế độ kiểm tra file độc lập (dùng cho test/audit nhanh)
    if args.input is not None:
        prefix = args.prefix or "H2"
        items, errors = parse_timed_blocks(
            args.input,
            prefix=prefix,
            speech_rate=args.speech_rate,
            min_duration=args.min_duration,
            max_duration=args.max_duration,
            expected_count=args.expected_count,
        )
        over = sum(1 for h in items if h["overall_status"] == "TIMING_OVERFLOW")
        print(f"=== SINGLE FILE TIMING CHECK ({args.input.name}, speech_rate={args.speech_rate} tiếng/s) ===")
        print(f"Parsed blocks ({len(items)}): overflow={over}/{len(items)}, errors={len(errors)}")
        for e in errors:
            print(f"  [ERROR] {e}")
        return 0 if (not errors and over == 0 and len(items) > 0) else 1

    if args.mode == "fullscript":
        src_path = args.source or (args.root / "17-reviews/P4.6/FULL-SCRIPT-BLIND-TEST.md")
        audit_path = args.audit_output or (args.root / "17-reviews/P4.6/FULL-SCRIPT-TIMING-AUDIT.md")
        min_d = 10.0 if args.min_duration is None else args.min_duration
        max_d = 35.0 if args.max_duration is None else args.max_duration
        exp_n = 5 if args.expected_count is None else args.expected_count
        prefix = args.prefix or "FSB"
        phase_label = args.phase_label or "P4.6"

        rows, by_rate, base_errors = evaluate_timing_sensitivity(
            src_path,
            prefix=prefix,
            min_duration=min_d,
            max_duration=max_d,
            expected_count=exp_n,
        )
        base_items = by_rate[3.4]
        rework = sum(1 for r in rows if r["sensitivity"] == "TIMING_REWORK")
        sensitive = sum(1 for r in rows if r["sensitivity"] == "VOICE_SENSITIVE")
        robust = sum(1 for r in rows if r["sensitivity"] == "ROBUST")

        if args.write_audit and not base_errors and rework == 0:
            audit_path.parent.mkdir(parents=True, exist_ok=True)
            audit_path.write_text(
                render_fullscript_audit_markdown(
                    rows, base_items, min_d, max_d,
                    blind_filename=src_path.name, phase_label=phase_label, prefix=prefix,
                ),
                encoding="utf-8",
            )

        print(f"=== FULL SCRIPT TIMING SENSITIVITY ({phase_label}, rates=3.2/3.4/3.6 tiếng/s, bounds={min_d:.1f}-{max_d:.1f}s) ===")
        print(
            f"{phase_label} scripts ({len(rows)}): ROBUST={robust}/{len(rows)}, "
            f"VOICE_SENSITIVE={sensitive}/{len(rows)}, TIMING_REWORK={rework}/{len(rows)}, errors={len(base_errors)}"
        )
        for r, b in zip(rows, base_items):
            print(
                f"  {r['hook_id']}: tier={_classify_duration_tier(r['declared_end'])} | turns={r['turns_count']} | "
                f"syl={r['total_syllables']:2d} | silent={b['total_silent_duration']:.1f}s | react={b['total_reaction_duration']:.1f}s | "
                f"3.2={r['status_32']} | 3.4={r['status_34']} | 3.6={r['status_36']} | decl={r['declared_end']:.1f}s | class={r['sensitivity']}"
            )
        for e in base_errors:
            print(f"  [ERROR] {e}")
        return 0 if (not base_errors and rework == 0) else 1

    if args.mode == "twist":
        src_path = args.root / "17-reviews/P4.5/TWIST-INTERNAL-EVALUATION.md"
        blind_path = args.blind_test or (args.root / "17-reviews/P4.5/TWIST-BLIND-TEST.md")
        audit_path = args.root / "17-reviews/P4.5/TWIST-TIMING-AUDIT.md"
        min_d = 12.0 if args.min_duration is None else args.min_duration
        max_d = 25.0 if args.max_duration is None else args.max_duration
        exp_n = 12 if args.expected_count is None else args.expected_count
        prefix = args.prefix or "TWT"

        rows, by_rate, base_errors = evaluate_timing_sensitivity(
            src_path,
            prefix=prefix,
            min_duration=min_d,
            max_duration=max_d,
            expected_count=exp_n,
        )
        base_items = by_rate[3.4]
        parity_errors = verify_dialogue_blind_test_parity(base_items, blind_path, prefix=prefix)
        all_errors = base_errors + parity_errors
        rework = sum(1 for r in rows if r["sensitivity"] == "TIMING_REWORK")
        sensitive = sum(1 for r in rows if r["sensitivity"] == "VOICE_SENSITIVE")
        robust = sum(1 for r in rows if r["sensitivity"] == "ROBUST")

        if args.write_audit and not all_errors and rework == 0:
            audit_path.parent.mkdir(parents=True, exist_ok=True)
            audit_path.write_text(
                render_twist_sensitivity_audit_markdown(
                    rows, base_items, min_d, max_d, blind_filename=blind_path.name
                ),
                encoding="utf-8",
            )

        print(f"=== TWIST TIMING SENSITIVITY (rates=3.2/3.4/3.6 tiếng/s, bounds={min_d:.1f}-{max_d:.1f}s) ===")
        print(
            f"P4.5 blocks ({len(rows)}): ROBUST={robust}/{len(rows)}, "
            f"VOICE_SENSITIVE={sensitive}/{len(rows)}, TIMING_REWORK={rework}/{len(rows)}, errors={len(all_errors)}"
        )
        for r in rows:
            print(
                f"  {r['hook_id']}: turns={r['turns_count']} | syl={r['total_syllables']:2d} | "
                f"3.2={r['status_32']} | 3.4={r['status_34']} | 3.6={r['status_36']} | "
                f"decl={r['declared_end']:.2f}s | class={r['sensitivity']}"
            )
        for e in all_errors:
            print(f"  [ERROR] {e}")
        return 0 if (not all_errors and rework == 0) else 1

    if args.mode in ("dialogue", "comedy"):
        is_comedy = args.mode == "comedy"
        src_path = args.root / (
            "17-reviews/P4.4/COMEDY-INTERNAL-EVALUATION.md" if is_comedy else "17-reviews/P4.3/DIALOGUE-INTERNAL-EVALUATION.md"
        )
        blind_path = args.blind_test or (
            args.root / ("17-reviews/P4.4/COMEDY-BLIND-TEST.md" if is_comedy else "17-reviews/P4.3/PING-PONG-BLIND-TEST.md")
        )
        audit_path = args.root / (
            "17-reviews/P4.4/COMEDY-TIMING-AUDIT.md" if is_comedy else "17-reviews/P4.3/DIALOGUE-TIMING-AUDIT.md"
        )
        min_d = 10.0 if args.min_duration is None else args.min_duration
        max_d = (20.0 if is_comedy else 18.0) if args.max_duration is None else args.max_duration
        exp_n = (14 if is_comedy else 10) if args.expected_count is None else args.expected_count
        prefix = args.prefix or ("CBT" if is_comedy else "PPB")
        phase_label = "P4.4" if is_comedy else "P4.3"
        title_prefix = "COMEDY TIMING AUDIT" if is_comedy else "DIALOGUE TIMING AUDIT"

        dialogues, errors = parse_timed_blocks(
            src_path,
            prefix=prefix,
            speech_rate=args.speech_rate,
            min_duration=min_d,
            max_duration=max_d,
            expected_count=exp_n,
        )
        parity_errors = verify_dialogue_blind_test_parity(dialogues, blind_path, prefix=prefix)
        all_errors = errors + parity_errors
        over = sum(1 for d in dialogues if d["overall_status"] == "TIMING_OVERFLOW")

        if args.write_audit and not all_errors:
            audit_path.parent.mkdir(parents=True, exist_ok=True)
            audit_path.write_text(
                render_dialogue_audit_markdown(
                    dialogues,
                    args.speech_rate,
                    min_d,
                    max_d,
                    phase_label=phase_label,
                    title_prefix=title_prefix,
                    blind_filename=blind_path.name,
                    prefix=prefix,
                    mode_name=args.mode,
                ),
                encoding="utf-8",
            )

        print(f"=== {title_prefix} (speech_rate={args.speech_rate} tiếng/s, bounds={min_d:.1f}-{max_d:.1f}s) ===")
        print(f"{phase_label} blocks ({len(dialogues)}): overflow={over}/{len(dialogues)}, errors={len(all_errors)}")
        for d in dialogues:
            print(
                f"  {d['hook_id']}: turns={len(d['turns'])} | syl={d['total_syllables']:2d} | "
                f"speech={d['total_speech_duration']:.2f}s | silent={d['total_silent_duration']:.2f}s | "
                f"pause={d['total_pause_duration']:.2f}s | req={d['total_required_duration']:.2f}s <= "
                f"decl={d['declared_end']:.2f}s | status={d['overall_status']}"
            )
        for e in all_errors:
            print(f"  [ERROR] {e}")
        return 0 if (not all_errors and over == 0) else 1

    # Default: --mode hooks (P4.2 lịch sử + P4.2.1 giới hạn 5.0s)
    old_path = args.root / "17-reviews/P4.2/HOOK-BLIND-TEST.md"
    new_path = args.root / "17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md"
    max_d = 5.0 if args.max_duration is None else args.max_duration
    exp_n = 7 if args.expected_count is None else args.expected_count

    old_hooks, old_errors = parse_timed_blocks(old_path, "HK", speech_rate=args.speech_rate, max_duration=None)
    new_hooks, new_errors = parse_timed_blocks(
        new_path, "H2", speech_rate=args.speech_rate, max_duration=max_d, expected_count=exp_n
    )

    if args.write_audit and not new_errors:
        audit_path = args.root / "17-reviews/P4.2.1/HOOK-TIMING-AUDIT.md"
        audit_path.parent.mkdir(parents=True, exist_ok=True)
        audit_path.write_text(render_audit_markdown(old_hooks, new_hooks, args.speech_rate), encoding="utf-8")

    old_n = len(old_hooks)
    new_n = len(new_hooks)
    old_total_over = sum(1 for h in old_hooks if h["exceeds_total_declared"])
    old_any_over = sum(1 for h in old_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_over = sum(1 for h in new_hooks if h["overall_status"] == "TIMING_OVERFLOW")

    print(f"=== HOOK TIMING CALCULATOR (speech_rate={args.speech_rate} tiếng/s, max_hook={max_d:.1f}s) ===")
    print(f"Old P4.2 hooks ({old_n}): exceeds_total={old_total_over}/{old_n}, any_turn_overflow={old_any_over}/{old_n}, parse_errors={len(old_errors)}")
    print(f"New P4.2.1 hooks ({new_n}): overflow={new_over}/{new_n}, errors={len(new_errors)}")
    for h in new_hooks:
        print(
            f"  {h['hook_id']}: syl={h['total_syllables']:2d} | speech={h['total_speech_duration']:.2f}s | "
            f"silent={h['total_silent_duration']:.2f}s | pause={h['total_pause_duration']:.2f}s | "
            f"req={h['total_required_duration']:.2f}s <= decl={h['declared_end']:.2f}s | status={h['overall_status']}"
        )
    for e in old_errors + new_errors:
        print(f"  [ERROR] {e}")
    return 0 if (not old_errors and not new_errors and new_over == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
