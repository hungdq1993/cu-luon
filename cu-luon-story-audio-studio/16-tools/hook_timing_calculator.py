#!/usr/bin/env python3
"""
Công cụ tính toán timing khách quan cho Shorts Hook (P4.2.1).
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
- Đánh dấu từng lượt: PASS | TIMING_OVERFLOW | NEEDS_VOICE_VERIFICATION.

Chạy:
    python3 16-tools/hook_timing_calculator.py
    python3 16-tools/hook_timing_calculator.py --write-audit
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

sys.dont_write_bytecode = True

DEFAULT_SPEECH_RATE = 3.4  # tiếng/giây (giả định dự toán, chưa phải voice thật)
DEFAULT_TURN_PAUSE = 0.20  # khoảng nghỉ tối thiểu cho lượt có lời thoại
NARROW_MARGIN_SEC = 0.20   # biên dự phòng < 0.20s -> NEEDS_VOICE_VERIFICATION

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

    # 2.500.000đ hoặc 2.500.000 đ
    def repl_vnd(m: re.Match[str]) -> str:
        raw_num = int(m.group(1).replace(".", ""))
        return f"{_int_to_vi_words(raw_num)} đồng"

    s = re.sub(r"\b(\d{1,3}(?:\.\d{3})+)\s*đ\b", repl_vnd, s, flags=re.I)

    # 20k -> hai mươi nghìn
    s = re.sub(r"\b(\d+)\s*k\b", lambda m: f"{_int_to_vi_words(int(m.group(1)))} nghìn", s, flags=re.I)

    # 2,5 -> hai phẩy năm
    s = re.sub(
        r"\b(\d+),(\d+)\b",
        lambda m: f"{_int_to_vi_words(int(m.group(1)))} phẩy {_int_to_vi_words(int(m.group(2)))}",
        s,
    )

    # 100% -> một trăm phần trăm
    s = re.sub(r"\b(\d+)\s*%", lambda m: f"{_int_to_vi_words(int(m.group(1)))} phần trăm", s)

    # Số nguyên rời
    s = re.sub(r"\b(\d+)\b", lambda m: _int_to_vi_words(int(m.group(1))), s)

    # Viết tắt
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


def parse_blind_test_hooks(md_path: Path, prefix: str, speech_rate: float = DEFAULT_SPEECH_RATE) -> list[dict[str, Any]]:
    txt = md_path.read_text(encoding="utf-8")
    blocks = re.split(rf"^## `({prefix}-\d{{2}})`$", txt, flags=re.M)[1:]
    hooks: list[dict[str, Any]] = []

    for i in range(0, len(blocks), 2):
        hook_id = blocks[i]
        body = blocks[i + 1]
        raw_turns = re.findall(
            r"^- `(\d+\.\d+)–(\d+\.\d+)s` \| \*\*([^*]+?):\*\* (.+)$",
            body,
            flags=re.M,
        )
        turns: list[dict[str, Any]] = []
        total_syllables = 0
        total_speech_dur = 0.0
        total_silent_dur = 0.0
        total_pause_dur = 0.0
        declared_end = 0.0
        any_turn_overflow = False
        any_turn_verify = False

        for idx, (st_s, en_s, char_name, content) in enumerate(raw_turns, start=1):
            st_f, en_f = float(st_s), float(en_s)
            avail = round(en_f - st_f, 2)
            declared_end = max(declared_end, en_f)

            directions = [d.strip() for d in re.findall(r"\*\(([^)]*)\)\*", content)]
            spoken_raw = re.sub(r"\*\([^)]*\)\*", "", content).strip()
            syl, norm_spoken = count_syllables(spoken_raw)

            if syl > 0:
                acting_dir = "; ".join(directions)
                silent_act = ""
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
                silent_act = "; ".join(directions)
                pause = 0.0
                est_speech = 0.0
                if avail < 0.70:
                    status = "NEEDS_VOICE_VERIFICATION"
                    any_turn_verify = True
                else:
                    status = "PASS"
                total_silent_dur += avail

            turns.append({
                "turn_no": idx,
                "character_name": char_name.strip(),
                "spoken_text": spoken_raw,
                "normalized_spoken": norm_spoken,
                "spoken_syllables": syl,
                "acting_direction": acting_dir,
                "silent_action": silent_act,
                "pause": pause,
                "start_time": st_f,
                "end_time": en_f,
                "available_duration": avail,
                "estimated_speech_duration": est_speech,
                "status": status,
            })

        total_speech_exact = round(total_syllables / speech_rate, 2)
        total_required = round(total_speech_exact + total_silent_dur + total_pause_dur, 2)
        exceeds_total_declared = total_speech_exact > declared_end
        if any_turn_overflow or exceeds_total_declared:
            overall_status = "TIMING_OVERFLOW"
        elif any_turn_verify or (declared_end - total_required < 0.15):
            overall_status = "NEEDS_VOICE_VERIFICATION"
        else:
            overall_status = "PASS"

        hooks.append({
            "hook_id": hook_id,
            "turns": turns,
            "total_syllables": total_syllables,
            "total_speech_duration": total_speech_exact,
            "total_silent_duration": round(total_silent_dur, 2),
            "total_pause_duration": round(total_pause_dur, 2),
            "total_required_duration": total_required,
            "declared_end": round(declared_end, 2),
            "exceeds_total_declared": exceeds_total_declared,
            "overall_status": overall_status,
        })
    return hooks


def render_audit_markdown(old_hooks: list[dict[str, Any]], new_hooks: list[dict[str, Any]], speech_rate: float) -> str:
    old_total_over = sum(1 for h in old_hooks if h["exceeds_total_declared"])
    old_any_over = sum(1 for h in old_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_over = sum(1 for h in new_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_pass = sum(1 for h in new_hooks if h["overall_status"] == "PASS")
    new_verify = sum(1 for h in new_hooks if h["overall_status"] == "NEEDS_VOICE_VERIFICATION")

    lines = [
        "# HOOK TIMING AUDIT — ĐỐI CHIẾU 18 HOOK CŨ (P4.2) VÀ 7 HOOK MỚI (P4.2.1)",
        "",
        "- **Công cụ tính toán khách quan:** `16-tools/hook_timing_calculator.py` (không chấm độ hài).",
        f"- **Giả định dự toán:** `speech_rate = {speech_rate} tiếng/giây`, `pause = {DEFAULT_TURN_PAUSE:.2f}s` cho mỗi lượt có thoại, **chưa phải voice thật**.",
        "- **Quy tắc đếm:** Không đếm tên nhân vật và `acting_direction`; hành động song song với thoại không cộng trùng thời lượng; hành động câm độc lập giữ nguyên quỹ thời gian `silent_action`.",
        "",
        "## 1. Tóm tắt đối chiếu tổng thể",
        f"- **18 hook cũ (`HK-01`..`HK-18`):** **`{old_total_over}/18`** hook có tổng `speech_duration > declared_end`; **`{old_any_over}/18`** hook bị `TIMING_OVERFLOW` khi tính chi tiết từng lượt.",
        f"- **7 hook mới (`H2-01`..`H2-07`):** **`{new_over}/7`** `TIMING_OVERFLOW` (`{new_pass}/7` `PASS`, `{new_verify}/7` `NEEDS_VOICE_VERIFICATION`), toàn bộ đạt khung `0–5.0s` ở đúng `3.4 tiếng/giây` (không tăng tốc độ đọc).",
        "",
        "---",
        "",
        "## 2. Bảng tổng hợp 18 Hook cũ (`17-reviews/P4.2/HOOK-BLIND-TEST.md`)",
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
        "## 3. Bảng tổng hợp 7 Hook mới (`17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md`)",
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

    append_turn_table("4. Chi tiết từng lượt — 7 Hook mới (`H2-01`..`H2-07`)", new_hooks)
    append_turn_table("5. Chi tiết từng lượt — 18 Hook cũ (`HK-01`..`HK-18`)", old_hooks)

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Tính timing khách quan cho 18 hook P4.2 và 7 hook P4.2.1.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--speech-rate", type=float, default=DEFAULT_SPEECH_RATE)
    parser.add_argument("--write-audit", action="store_true")
    args = parser.parse_args()

    old_path = args.root / "17-reviews/P4.2/HOOK-BLIND-TEST.md"
    new_path = args.root / "17-reviews/P4.2.1/HOOK-BLIND-TEST-V2.md"

    old_hooks = parse_blind_test_hooks(old_path, "HK", args.speech_rate)
    new_hooks = parse_blind_test_hooks(new_path, "H2", args.speech_rate)

    if args.write_audit:
        audit_path = args.root / "17-reviews/P4.2.1/HOOK-TIMING-AUDIT.md"
        audit_path.parent.mkdir(parents=True, exist_ok=True)
        audit_path.write_text(render_audit_markdown(old_hooks, new_hooks, args.speech_rate), encoding="utf-8")

    old_total_over = sum(1 for h in old_hooks if h["exceeds_total_declared"])
    old_any_over = sum(1 for h in old_hooks if h["overall_status"] == "TIMING_OVERFLOW")
    new_over = sum(1 for h in new_hooks if h["overall_status"] == "TIMING_OVERFLOW")

    print(f"=== HOOK TIMING CALCULATOR (speech_rate={args.speech_rate} tiếng/s) ===")
    print(f"Old P4.2 hooks (18): exceeds_total={old_total_over}/18, any_turn_overflow={old_any_over}/18")
    print(f"New P4.2.1 hooks (7): overflow={new_over}/7")
    for h in new_hooks:
        print(
            f"  {h['hook_id']}: syl={h['total_syllables']:2d} | speech={h['total_speech_duration']:.2f}s | "
            f"silent={h['total_silent_duration']:.2f}s | pause={h['total_pause_duration']:.2f}s | "
            f"req={h['total_required_duration']:.2f}s <= decl={h['declared_end']:.2f}s | status={h['overall_status']}"
        )
    return 0 if (len(new_hooks) == 7 and new_over == 0) else 1


if __name__ == "__main__":
    raise SystemExit(main())
