#!/usr/bin/env python3
"""
Công cụ kiểm tra kỹ thuật phase-aware cho workspace CU LUON — STORY & AUDIO STUDIO (CLSA).

Phân tách rõ:
  A. Kiểm định chung (GENERAL — áp dụng cho mọi Phase P0..P12).
  B. Kiểm định riêng từng Phase (PHASE:<phase> — P0 đã triển khai; P1..P12 báo rõ NOT_IMPLEMENTED,
     tuyệt đối không báo PASS giả cho nghiệp vụ chưa được kiểm định).

Chạy:
    python3 16-tools/validate_workspace.py
    python3 16-tools/validate_workspace.py --root /path/to/cu-luon-story-audio-studio --phase P0
    python3 16-tools/validate_workspace.py --skip-manifest
    python3 16-tools/validate_workspace.py --require-phase-validator
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print(
        "[ERROR] Thiếu thư viện PyYAML. Cài đặt bằng: pip3 install -r 16-tools/requirements.txt",
        file=sys.stderr,
    )
    sys.exit(2)

ALL_PHASES = [f"P{i}" for i in range(13)]
APPROVED_LIKE_STATUSES = {"APPROVED", "LOCKED"}
VALID_STATUSES = {
    "NOT_STARTED",
    "IN_PROGRESS",
    "INTERNAL_REVIEW",
    "WAITING_APPROVAL",
    "REWORK",
    "BLOCKED",
    "APPROVED",
    "LOCKED",
    "DEPRECATED",
    "ARCHIVED",
}

# Ma trận điều kiện tiên quyết theo 00-governance/ROADMAP.md
PHASE_PREREQUISITES: dict[str, list[str]] = {
    "P0": [],
    "P1": ["P0"],
    "P2": ["P1"],
    "P3": ["P1", "P2"],
    "P4": ["P2", "P3"],
    "P5": ["P4"],
    "P6": ["P2", "P4"],
    "P7": ["P1"],
    "P8": ["P1"],
    "P9": ["P6", "P7", "P8"],
    "P10": ["P5", "P9"],
    "P11": ["P10"],
    "P12": ["P10"],
}

EXPECTED_CHARACTER_ROLES = {
    "CL-CHR-001": "cu_luon",
    "CL-CHR-002": "bo_lun",
    "CL-CHR-003": "me_le",
    "CL-CHR-004": "bac_tam",
    "CL-CHR-005": "ong_noi",
    "CL-CHR-006": "hang_xom",
    "CL-CHR-007": "teller",
}

ID_REGEX = re.compile(r"^CL-(CHR|SER|ARC|IDEA|EP|VO|BGM|SFX|SCRIPT|MIX|REV)-\d{3,4}$")
MD_LINK_REGEX = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
TEXT_EXTENSIONS = {".md", ".yaml", ".yml", ".json", ".py", ".txt"}
TEXT_FILENAMES = {".gitignore", ".env.example"}

CORE_REQUIRED_DIRS = [
    "00-governance",
    "01-creative-dna",
    "02-universe/characters",
    "02-universe/relationships",
    "02-universe/locations",
    "02-universe/continuity",
    "03-story-engine/research",
    "03-story-engine/trends",
    "03-story-engine/ideas",
    "03-story-engine/originality",
    "03-story-engine/archive",
    "04-script-studio/rules",
    "04-script-studio/structures",
    "04-script-studio/dialogue",
    "04-script-studio/hooks",
    "04-script-studio/twists",
    "04-script-studio/verification",
    "05-voice-studio/casting",
    "05-voice-studio/profiles",
    "05-voice-studio/pronunciation",
    "05-voice-studio/emotions",
    "05-voice-studio/references",
    "06-music-studio/identity",
    "06-music-studio/themes",
    "06-music-studio/library",
    "06-music-studio/licenses",
    "07-sfx-studio/comedy",
    "07-sfx-studio/foley",
    "07-sfx-studio/ambience",
    "07-sfx-studio/reactions",
    "07-sfx-studio/transitions",
    "07-sfx-studio/licenses",
    "08-audio-production/timing",
    "08-audio-production/mixing",
    "08-audio-production/mastering",
    "08-audio-production/presets",
    "09-episodes/development",
    "09-episodes/production",
    "09-episodes/completed",
    "09-episodes/archived",
    "10-quality-assurance/standards",
    "10-quality-assurance/checklists",
    "10-quality-assurance/reports",
    "10-quality-assurance/regression",
    "11-handoff/contracts",
    "11-handoff/manifests",
    "11-handoff/packages",
    "12-analytics/experiments",
    "12-analytics/performance",
    "12-analytics/insights",
    "12-analytics/historical-baseline",
    "13-registry",
    "14-schemas",
    "15-templates",
    "16-tools",
    "17-reviews",
    "99-archive",
]

CORE_REQUIRED_FILES = [
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
    "PROJECT_STATUS.yaml",
    ".gitignore",
    ".env.example",
    "00-governance/README.md",
    "00-governance/PROJECT_CHARTER.md",
    "00-governance/ARCHITECTURE.md",
    "00-governance/ROADMAP.md",
    "00-governance/APPROVAL_POLICY.md",
    "00-governance/SOURCE_OF_TRUTH.md",
    "00-governance/NAMING_VERSIONING.md",
    "00-governance/CHANGE_POLICY.md",
    "00-governance/DECISION_LOG.md",
    "00-governance/RISK_REGISTER.md",
    "00-governance/SOURCE_AUDIT.md",
    "00-governance/CREATIVE_FEEDBACK_LOOP.md",
    "01-creative-dna/README.md",
    "01-creative-dna/CREATIVE_BASELINE.md",
    "02-universe/README.md",
    "03-story-engine/README.md",
    "04-script-studio/README.md",
    "05-voice-studio/README.md",
    "06-music-studio/README.md",
    "07-sfx-studio/README.md",
    "08-audio-production/README.md",
    "09-episodes/README.md",
    "10-quality-assurance/README.md",
    "11-handoff/README.md",
    "12-analytics/README.md",
    "12-analytics/historical-baseline/BUA-BANK-50K.md",
    "12-analytics/historical-baseline/THAY-LANG-BAC-TAM.md",
    "12-analytics/historical-baseline/BASELINE-COMPARISON.md",
    "13-registry/README.md",
    "13-registry/characters.yaml",
    "13-registry/series.yaml",
    "13-registry/episodes.yaml",
    "13-registry/voices.yaml",
    "13-registry/music.yaml",
    "13-registry/sfx.yaml",
    "14-schemas/README.md",
    "15-templates/README.md",
    "16-tools/README.md",
    "16-tools/requirements.txt",
    "16-tools/validate_workspace.py",
    "16-tools/build_review_package.py",
    "16-tools/test_validation_regression.py",
    "17-reviews/README.md",
    "99-archive/README.md",
]

P0_REVIEW_FILES = [
    "17-reviews/P0/REVIEW-INDEX.md",
    "17-reviews/P0/EXECUTIVE-SUMMARY.md",
    "17-reviews/P0/P0-QA-REPORT.md",
    "17-reviews/P0/P0.1-REWORK-REPORT.md",
    "17-reviews/P0/P0.2-PATCH-REPORT.md",
    "17-reviews/P0/REGRESSION-TEST-RESULTS.md",
    "17-reviews/P0/REQUIREMENTS-TRACEABILITY.md",
    "17-reviews/P0/VALIDATION-RESULTS.txt",
    "17-reviews/P0/OPEN-QUESTIONS.md",
    "17-reviews/P0/KNOWN-ISSUES.md",
    "17-reviews/P0/FILE-MANIFEST.json",
]

P1_CREATIVE_BIBLE_FILES = [
    "01-creative-dna/CREATIVE_BASELINE.md",
    "01-creative-dna/BRAND_IDENTITY.md",
    "01-creative-dna/AUDIENCE_PROFILE.md",
    "01-creative-dna/COMEDY_DNA.md",
    "01-creative-dna/DIALOGUE_STYLE_GUIDE.md",
    "01-creative-dna/STORYTELLING_PRINCIPLES.md",
    "01-creative-dna/CONTENT_PILLARS.md",
    "01-creative-dna/ANTI_AI_SLOP.md",
    "01-creative-dna/HISTORICAL_LESSONS.md",
    "01-creative-dna/calibration/README.md",
    "01-creative-dna/calibration/A_HOOK_PAIRS.md",
    "01-creative-dna/calibration/B_PINGPONG_PAIRS.md",
    "01-creative-dna/calibration/C_PUNCHLINE_PAIRS.md",
    "01-creative-dna/calibration/D_SITUATION_VARIATIONS.md",
    "01-creative-dna/calibration/E_CHARACTER_VOICE_CONTRAST.md",
    "01-creative-dna/calibration/F_MICRO_STORIES.md",
]

P1_REVIEW_FILES = [
    "17-reviews/P1/PRODUCER-READ-FIRST.md",
    "17-reviews/P1/CREATIVE-BLIND-TEST.md",
    "17-reviews/P1/CREATIVE-BLIND-TEST-V2.md",
    "17-reviews/P1/CREATIVE-STRESS-TEST-REPORT.md",
    "17-reviews/P1/COMMON-SENSE-EVIDENCE.md",
    "17-reviews/P1/P1.1-REWORK-REPORT.md",
    "17-reviews/P1/P1.2-REWORK-REPORT.md",
    "17-reviews/P1/DIALOGUE-BEFORE-AFTER.md",
    "17-reviews/P1/TIMING-ESTIMATES.md",
    "17-reviews/P1/REVIEW-INDEX.md",
    "17-reviews/P1/EXECUTIVE-SUMMARY.md",
    "17-reviews/P1/P1-QA-REPORT.md",
    "17-reviews/P1/CREATIVE-CALIBRATION-REVIEW.md",
    "17-reviews/P1/REQUIREMENTS-TRACEABILITY.md",
    "17-reviews/P1/KNOWN-ISSUES.md",
    "17-reviews/P1/OPEN-QUESTIONS.md",
    "17-reviews/P1/VALIDATION-RESULTS.txt",
    "17-reviews/P1/FILE-MANIFEST.json",
]

P2_UNIVERSE_FILES = [
    "02-universe/characters/CHARACTER_OVERVIEW.md",
    "02-universe/characters/CL-CHR-001_cu_luon.md",
    "02-universe/characters/CL-CHR-002_bo_le.md",
    "02-universe/characters/CL-CHR-003_me_le.md",
    "02-universe/characters/CL-CHR-004_bac_tam.md",
    "02-universe/characters/CL-CHR-005_ong_noi.md",
    "02-universe/characters/CL-CHR-006_ba_hang_xom.md",
    "02-universe/characters/CL-CHR-007_nhan_vien.md",
    "02-universe/relationships/RELATIONSHIP_MATRIX.md",
    "02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md",
    "02-universe/locations/LOCATIONS_BIBLE.md",
    "02-universe/continuity/CONTINUITY_RULES.md",
    "02-universe/continuity/CHILD_CHARACTER_PROTECTION.md",
]

P2_REVIEW_FILES = [
    "17-reviews/P2/REVIEW-INDEX.md",
    "17-reviews/P2/PRODUCER-READ-FIRST.md",
    "17-reviews/P2/EXECUTIVE-SUMMARY.md",
    "17-reviews/P2/CHARACTER-BLIND-TEST.md",
    "17-reviews/P2/CHARACTER-BLIND-ANSWER-KEY.md",
    "17-reviews/P2/CHARACTER-CONTRAST-TEST.md",
    "17-reviews/P2/RELATIONSHIP-REVIEW.md",
    "17-reviews/P2/P2-QA-REPORT.md",
    "17-reviews/P2/REQUIREMENTS-TRACEABILITY.md",
    "17-reviews/P2/OPEN-QUESTIONS.md",
    "17-reviews/P2/KNOWN-ISSUES.md",
    "17-reviews/P2/VALIDATION-RESULTS.txt",
    "17-reviews/P2/FILE-MANIFEST.json",
]

P3_STORY_ENGINE_FILES = [
    "03-story-engine/research/MARKET_RESEARCH_SOP.md",
    "03-story-engine/research/MARKET_AND_COMPETITOR_DATA.md",
    "03-story-engine/research/KEYWORD_LIBRARY.md",
    "03-story-engine/research/VIETNAMESE_HUMOR_REFERENCE.md",
    "03-story-engine/research/VIETNAMESE_LIFE_OBSERVATIONS.md",
    "03-story-engine/trends/TREND_MANAGEMENT_SYSTEM.md",
    "03-story-engine/ideas/IDEA_GENERATION_METHOD.md",
    "03-story-engine/ideas/RAW_PREMISES_60.md",
    "03-story-engine/ideas/IDEA_CARDS_30.yaml",
    "03-story-engine/ideas/IDEA_CARDS_30.md",
    "03-story-engine/ideas/P3.1-NEW-PREMISES.md",
    "03-story-engine/ideas/IDEA_CARDS_P3_1.yaml",
    "03-story-engine/ideas/P3_SELECTION_SSOT.yaml",
    "03-story-engine/originality/ORIGINALITY_ENGINE.md",
    "03-story-engine/originality/SERIES_VARIETY_ENGINE.md",
    "03-story-engine/originality/TARGETED_TESTS_RESULTS.md",
    "03-story-engine/archive/REJECTED_PREMISES.md",
    "13-registry/ideas.yaml",
    "16-tools/story_engine_checks.py",
    "16-tools/generate_p3_reports.py",
]

P3_REVIEW_FILES = [
    "17-reviews/P3/REVIEW-INDEX.md",
    "17-reviews/P3/PRODUCER-READ-FIRST.md",
    "17-reviews/P3/EXECUTIVE-SUMMARY.md",
    "17-reviews/P3/P3.1-REWORK-REPORT.md",
    "17-reviews/P3/MARKET-RESEARCH-REPORT.md",
    "17-reviews/P3/COMPETITOR-EVIDENCE.md",
    "17-reviews/P3/KEYWORD-LIBRARY.md",
    "17-reviews/P3/IDEA-BLIND-TEST.md",
    "17-reviews/P3/IDEA-BLIND-TEST-V2.md",
    "17-reviews/P3/CREATIVE-QUALITY-REVIEW.md",
    "17-reviews/P3/IDEA-SELECTION-REPORT.md",
    "17-reviews/P3/ORIGINALITY-REPORT.md",
    "17-reviews/P3/ORIGINALITY-EVIDENCE-RECHECK.md",
    "17-reviews/P3/SERIES-VARIETY-REPORT.md",
    "17-reviews/P3/STORY-ENGINE-REGRESSION-REPORT.md",
    "17-reviews/P3/PRODUCTION-FEASIBILITY.md",
    "17-reviews/P3/CHARACTER-BLIND-TEST-V2.md",
    "17-reviews/P3/CHARACTER-BLIND-ANSWER-KEY-V2.md",
    "17-reviews/P3/P3-QA-REPORT.md",
    "17-reviews/P3/REQUIREMENTS-TRACEABILITY.md",
    "17-reviews/P3/KNOWN-ISSUES.md",
    "17-reviews/P3/OPEN-QUESTIONS.md",
    "17-reviews/P3/VALIDATION-RESULTS.txt",
    "17-reviews/P3/FILE-MANIFEST.json",
    "17-reviews/P3.2/PRODUCER-READ-FIRST.md",
    "17-reviews/P3.2/FIX-REPORT.md",
    "17-reviews/P3.2/MAPPING-AUDIT.md",
    "17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md",
    "17-reviews/P3.2/EXECUTABLE-TEST-RESULTS.md",
]

REQUIRED_GITIGNORE_TOKENS = [
    ".env",
    "__pycache__/",
    "*.zip",
    "CLSA-*-REVIEW-*.zip",
    ".DS_Store",
    "*.log",
    ".venv/",
]

SECRET_PATTERNS = [
    re.compile(r"\bsk_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    re.compile(r"ELEVENLABS_API_KEY[ \t]*=[ \t]*\S+"),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_workspace_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for fn in sorted(filenames):
            files.append(Path(dirpath) / fn)
    return files


def package_name_matches_phase(package_name: str, phase: str) -> bool:
    return bool(re.match(rf"^CLSA-{re.escape(phase)}-REVIEW-v\d+\.\d+\.zip$", package_name or ""))


class Validator:
    def __init__(self, root: Path, phase_override: str | None = None, skip_manifest: bool = False) -> None:
        self.root = root.resolve()
        self.phase_override = phase_override
        self.skip_manifest = skip_manifest
        self.general_results: list[tuple[str, str, str]] = []
        self.phase_results: list[tuple[str, str, str]] = []
        self.yaml_cache: dict[Path, Any] = {}
        self.active_phase: str = phase_override or "P0"

    def record_general(self, name: str, status: str, detail: str) -> None:
        self.general_results.append((name, status, detail))

    def record_phase(self, name: str, status: str, detail: str) -> None:
        self.phase_results.append((name, status, detail))

    def preload_phase(self) -> None:
        status_path = self.root / "PROJECT_STATUS.yaml"
        if self.phase_override:
            self.active_phase = self.phase_override
            return
        if not status_path.is_file():
            self.active_phase = "P0"
            return
        try:
            data = yaml.safe_load(status_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("current_phase"), str):
                self.active_phase = data["current_phase"]
        except Exception:
            self.active_phase = "P0"

    # ------------------------------------------------------------------
    # A. KIỂM ĐỊNH CHUNG (ÁP DỤNG CHO MỌI PHASE P0..P12)
    # ------------------------------------------------------------------

    def check_required_directories(self) -> None:
        required = list(CORE_REQUIRED_DIRS)
        if self.active_phase == "P0":
            required.append("17-reviews/P0")
        missing = [d for d in required if not (self.root / d).is_dir()]
        if missing:
            self.record_general("01_REQUIRED_DIRECTORIES", "FAIL", f"Thiếu {len(missing)} thư mục: {missing}")
            return
        self.record_general("01_REQUIRED_DIRECTORIES", "PASS", f"Đủ {len(required)}/{len(required)} thư mục cốt lõi.")

    def check_required_files(self) -> None:
        missing = [f for f in CORE_REQUIRED_FILES if not (self.root / f).is_file()]
        if missing:
            self.record_general("02_REQUIRED_FILES", "FAIL", f"Thiếu {len(missing)} file cốt lõi: {missing}")
            return
        self.record_general("02_REQUIRED_FILES", "PASS", f"Đủ {len(CORE_REQUIRED_FILES)}/{len(CORE_REQUIRED_FILES)} file cốt lõi.")

    def check_utf8(self) -> None:
        checked = 0
        bad: list[str] = []
        for path in iter_workspace_files(self.root):
            if path.suffix in TEXT_EXTENSIONS or path.name in TEXT_FILENAMES:
                checked += 1
                try:
                    path.read_text(encoding="utf-8")
                except UnicodeDecodeError as exc:
                    bad.append(f"{path.relative_to(self.root)} ({exc})")
        if bad:
            self.record_general("03_UTF8_ENCODING", "FAIL", f"Lỗi UTF-8 tại: {bad}")
            return
        self.record_general("03_UTF8_ENCODING", "PASS", f"Tất cả {checked} file văn bản hợp lệ UTF-8.")

    def check_yaml(self) -> None:
        yaml_files = [p for p in iter_workspace_files(self.root) if p.suffix in {".yaml", ".yml"}]
        errors: list[str] = []
        for path in yaml_files:
            try:
                data = yaml.safe_load(path.read_text(encoding="utf-8"))
                if not isinstance(data, dict):
                    errors.append(f"{path.relative_to(self.root)}: root không phải mapping")
                else:
                    self.yaml_cache[path] = data
            except Exception as exc:
                errors.append(f"{path.relative_to(self.root)}: {exc}")
        if errors:
            self.record_general("04_YAML_PARSE", "FAIL", f"Lỗi YAML: {errors}")
            return
        self.record_general("04_YAML_PARSE", "PASS", f"Parse thành công {len(yaml_files)}/{len(yaml_files)} file YAML.")

    def check_json_and_manifest(self) -> None:
        json_files = [p for p in iter_workspace_files(self.root) if p.suffix == ".json"]
        errors: list[str] = []
        parsed: dict[Path, Any] = {}
        for path in json_files:
            try:
                parsed[path] = json.loads(path.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"{path.relative_to(self.root)}: {exc}")

        phase = self.active_phase
        manifest_rel = f"17-reviews/{phase}/FILE-MANIFEST.json"
        manifest_path = self.root / manifest_rel
        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        rp = status_data.get("review_package", {}) if isinstance(status_data, dict) else {}

        manifest_checked = False
        if not self.skip_manifest and manifest_path in parsed:
            manifest_checked = True
            manifest = parsed[manifest_path]
            m_phase = manifest.get("phase")
            m_pkg = manifest.get("package_name", "")
            m_self = manifest.get("excluded_self", "")

            if m_phase != phase:
                errors.append(f"{manifest_rel}: khai báo phase={m_phase!r} không khớp đường dẫn phase={phase!r}")
            if m_self != manifest_rel:
                errors.append(f"{manifest_rel}: excluded_self={m_self!r} phải bằng {manifest_rel!r}")
            if not package_name_matches_phase(m_pkg, phase):
                errors.append(f"{manifest_rel}: package_name={m_pkg!r} không khớp định dạng CLSA-{phase}-REVIEW-vX.Y.zip")
            if isinstance(rp, dict) and rp.get("phase") == phase:
                expected_archive = rp.get("archive_name")
                if expected_archive and m_pkg != expected_archive:
                    errors.append(
                        f"{manifest_rel}: package_name={m_pkg!r} lệch với PROJECT_STATUS.yaml archive_name={expected_archive!r}"
                    )

            entries = manifest.get("files", [])
            listed_paths: set[str] = set()
            for entry in entries:
                rel = entry.get("relative_path", "")
                if rel == manifest_rel:
                    errors.append(f"{manifest_rel}: tự chứa chính nó trong danh sách checksum")
                    continue
                listed_paths.add(rel)
                target = self.root / rel
                if not target.is_file():
                    errors.append(f"Manifest trỏ tới file không tồn tại: {rel}")
                    continue
                actual_size = target.stat().st_size
                actual_sha = sha256_file(target)
                if actual_size != entry.get("size_bytes"):
                    errors.append(f"Sai kích thước {rel}: expected={entry.get('size_bytes')} actual={actual_size}")
                if actual_sha != entry.get("sha256"):
                    errors.append(f"Sai SHA-256 {rel}")

            actual_workspace_files = {
                p.relative_to(self.root).as_posix()
                for p in iter_workspace_files(self.root)
                if p.relative_to(self.root).as_posix() != manifest_rel
                and "__pycache__" not in p.parts
                and p.name != ".DS_Store"
            }
            unlisted = sorted(actual_workspace_files - listed_paths)
            if unlisted:
                errors.append(f"Có {len(unlisted)} file trong workspace chưa có trong {manifest_rel}: {unlisted[:5]}")

        if errors:
            self.record_general("05_JSON_AND_MANIFEST", "FAIL", f"Lỗi JSON/Manifest: {errors}")
            return
        if manifest_checked:
            detail = f"Parse thành công {len(json_files)} file JSON + khớp 100% phase/package/SHA-256 trong {manifest_rel}."
        elif self.skip_manifest:
            detail = f"Parse thành công {len(json_files)} file JSON (bỏ qua manifest theo --skip-manifest)."
        else:
            detail = f"Parse thành công {len(json_files)} file JSON (chưa có {manifest_rel} cho Phase {phase})."
        self.record_general("05_JSON_AND_MANIFEST", "PASS", detail)

    def check_registry_ids(self) -> None:
        reg_dir = self.root / "13-registry"
        seen: dict[str, str] = {}
        errors: list[str] = []

        def visit_items(items: Any, source_name: str) -> None:
            if not isinstance(items, list):
                return
            for item in items:
                if not isinstance(item, dict):
                    continue
                item_id = item.get("id")
                if item_id:
                    if not ID_REGEX.match(str(item_id)):
                        errors.append(f"ID sai định dạng '{item_id}' trong {source_name}")
                    elif item_id in seen:
                        errors.append(f"Trùng ID '{item_id}' giữa {seen[item_id]} và {source_name}")
                    else:
                        seen[item_id] = source_name
                if "arcs" in item:
                    visit_items(item["arcs"], source_name)

        for path in sorted(reg_dir.glob("*.yaml")):
            data = self.yaml_cache.get(path)
            if not isinstance(data, dict):
                errors.append(f"Không đọc được {path.name}")
                continue
            for key in ("characters", "series", "ideas", "episodes", "voices", "music", "sfx"):
                if key in data:
                    visit_items(data[key], path.name)

        if errors:
            self.record_general("06_UNIQUE_REGISTRY_IDS", "FAIL", f"Lỗi Registry ID: {errors}")
            return
        self.record_general(
            "06_UNIQUE_REGISTRY_IDS",
            "PASS",
            f"Tất cả {len(seen)} ID trong 13-registry/ đều duy nhất và đúng định dạng CL-*.",
        )

    def check_character_identity_and_mapping(self) -> None:
        char_path = self.root / "13-registry/characters.yaml"
        data = self.yaml_cache.get(char_path, {})
        chars = data.get("characters", [])
        errors: list[str] = []

        actual_map: dict[str, str] = {}
        chr_by_id: dict[str, dict[str, Any]] = {}
        for ch in chars:
            cid = ch.get("id")
            actual_map[cid] = ch.get("animation_role")
            chr_by_id[cid] = ch

        for expected_id, expected_role in EXPECTED_CHARACTER_ROLES.items():
            if actual_map.get(expected_id) != expected_role:
                errors.append(
                    f"Thiếu hoặc lệch ánh xạ {expected_id}: expected={expected_role!r}, actual={actual_map.get(expected_id)!r}"
                )

        # Kiểm tra chuẩn hóa 4 lớp định danh cho CL-CHR-002 (Bố Lé)
        bo_le = chr_by_id.get("CL-CHR-002", {})
        if bo_le:
            if bo_le.get("display_name") != "Bố Lé":
                errors.append(f"CL-CHR-002 display_name phải là 'Bố Lé', hiện là {bo_le.get('display_name')!r}")
            if "Bố Lùn" not in (bo_le.get("aliases") or []):
                errors.append("CL-CHR-002 aliases phải chứa 'Bố Lùn'")
            if bo_le.get("animation_role") != "bo_lun":
                errors.append(f"CL-CHR-002 animation_role phải là 'bo_lun', hiện là {bo_le.get('animation_role')!r}")
            if "bo_le" not in (bo_le.get("legacy_downstream_role_aliases") or []):
                errors.append("CL-CHR-002 legacy_downstream_role_aliases phải chứa 'bo_le'")

        if errors:
            self.record_general("07_CHARACTER_IDENTITY_AND_MAPPING", "FAIL", f"Lỗi định danh nhân vật: {errors}")
            return
        self.record_general(
            "07_CHARACTER_IDENTITY_AND_MAPPING",
            "PASS",
            "Khớp 7/7 nhân vật lõi với cast.js; tách bạch 4 lớp định danh cho CL-CHR-002 (Bố Lé / bo_lun / bo_le).",
        )

    def check_internal_links(self) -> None:
        md_files = [p for p in iter_workspace_files(self.root) if p.suffix == ".md"]
        broken: list[str] = []
        total_links = 0

        for md in md_files:
            text = md.read_text(encoding="utf-8")
            cleaned = re.sub(r"```.*?```", "", text, flags=re.S)
            for match in MD_LINK_REGEX.finditer(cleaned):
                raw_target = match.group(1).strip()
                if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target_no_anchor = raw_target.split("#", 1)[0]
                if not target_no_anchor:
                    continue
                total_links += 1
                resolved = (md.parent / target_no_anchor).resolve()
                try:
                    resolved.relative_to(self.root)
                except ValueError:
                    broken.append(f"{md.relative_to(self.root)} -> {raw_target} (ngoài workspace)")
                    continue
                if not resolved.exists():
                    broken.append(f"{md.relative_to(self.root)} -> {raw_target}")

        if broken:
            self.record_general("08_INTERNAL_LINKS", "FAIL", f"Có {len(broken)} liên kết hỏng: {broken[:10]}")
            return
        self.record_general(
            "08_INTERNAL_LINKS",
            "PASS",
            f"Toàn bộ {total_links} liên kết tương đối trong {len(md_files)} file Markdown đều hợp lệ.",
        )

    def check_project_status_general(self) -> None:
        status_path = self.root / "PROJECT_STATUS.yaml"
        data = self.yaml_cache.get(status_path, {})
        errors: list[str] = []

        cur_phase = data.get("current_phase")
        if cur_phase not in ALL_PHASES:
            errors.append(f"current_phase không hợp lệ: {cur_phase!r}")

        phases = data.get("phases", {})
        if not isinstance(phases, dict):
            errors.append("Thiếu mục phases trong PROJECT_STATUS.yaml")
            phases = {}

        for p in ALL_PHASES:
            if p not in phases or not isinstance(phases[p], dict):
                errors.append(f"Thiếu Phase {p} trong PROJECT_STATUS.yaml")
                continue
            st = phases[p].get("status")
            if st not in VALID_STATUSES:
                errors.append(f"Phase {p} có trạng thái không hợp lệ: {st!r}")
            if st in APPROVED_LIKE_STATUSES and not phases[p].get("approval_evidence"):
                errors.append(f"Phase {p} ở trạng thái {st} nhưng thiếu approval_evidence của Executive Producer")

        # Kiểm tra điều kiện tiên quyết giữa các Phase (phase-aware)
        for p in ALL_PHASES:
            p_obj = phases.get(p)
            if not isinstance(p_obj, dict):
                continue
            st = p_obj.get("status")
            is_active = (p == cur_phase) or (st != "NOT_STARTED")
            if not is_active:
                continue
            for prereq in PHASE_PREREQUISITES.get(p, []):
                pr_obj = phases.get(prereq, {})
                pr_st = pr_obj.get("status") if isinstance(pr_obj, dict) else None
                pr_ev = pr_obj.get("approval_evidence") if isinstance(pr_obj, dict) else None
                if pr_st not in APPROVED_LIKE_STATUSES or not pr_ev:
                    errors.append(
                        f"Không được phép kích hoạt Phase {p} (status={st!r}) khi tiền đề {prereq} chưa APPROVED/LOCKED có bằng chứng (hiện: {pr_st!r})"
                    )

        # Kiểm tra đồng nhất review_package với current_phase và version
        rp = data.get("review_package", {})
        if not isinstance(rp, dict):
            errors.append("Thiếu khối review_package trong PROJECT_STATUS.yaml")
        else:
            rp_phase = rp.get("phase")
            rp_ver = rp.get("version")
            rp_archive = rp.get("archive_name")
            rp_dir = rp.get("review_dir")
            if rp_phase != cur_phase:
                errors.append(f"review_package.phase ({rp_phase!r}) không khớp current_phase ({cur_phase!r})")
            expected_dir = f"17-reviews/{rp_phase}"
            if rp_dir != expected_dir:
                errors.append(f"review_package.review_dir ({rp_dir!r}) phải là {expected_dir!r}")
            expected_archive = f"CLSA-{rp_phase}-REVIEW-{rp_ver}.zip"
            if not package_name_matches_phase(str(rp_archive or ""), str(rp_phase or "")) or rp_archive != expected_archive:
                errors.append(
                    f"review_package.archive_name ({rp_archive!r}) không khớp phase/version (kỳ vọng {expected_archive!r})"
                )

        if errors:
            self.record_general("09_PROJECT_STATUS_GENERAL", "FAIL", f"Lỗi PROJECT_STATUS.yaml: {errors}")
            return
        cur_st = phases.get(cur_phase, {}).get("status")
        self.record_general(
            "09_PROJECT_STATUS_GENERAL",
            "PASS",
            f"Trạng thái chung hợp lệ: current_phase={cur_phase} ({cur_st}), thỏa mãn tiên quyết và đồng nhất review_package.",
        )

    def check_invalid_approval_states(self) -> None:
        errors: list[str] = []

        def inspect_entry(entry: dict[str, Any], loc: str) -> None:
            st = entry.get("status")
            if st == "INTERNAL_QA_PASS":
                errors.append(f"{loc}: dùng sai trạng thái quản trị INTERNAL_QA_PASS")
            elif st is not None and st not in VALID_STATUSES:
                errors.append(f"{loc}: trạng thái không hợp lệ '{st}'")
            if st in APPROVED_LIKE_STATUSES and not entry.get("approval_evidence"):
                errors.append(f"{loc}: trạng thái {st} nhưng thiếu approval_evidence")

        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        for phase_id, phase_obj in (status_data.get("phases") or {}).items():
            if isinstance(phase_obj, dict):
                inspect_entry(phase_obj, f"PROJECT_STATUS.yaml:{phase_id}")

        for path in sorted((self.root / "13-registry").glob("*.yaml")):
            data = self.yaml_cache.get(path, {})
            for key in ("characters", "series", "ideas", "episodes", "voices", "music", "sfx"):
                items = data.get(key, [])
                if not isinstance(items, list):
                    continue
                for item in items:
                    if not isinstance(item, dict):
                        continue
                    inspect_entry(item, f"{path.name}:{item.get('id')}")
                    for arc in item.get("arcs", []) or []:
                        if isinstance(arc, dict):
                            inspect_entry(arc, f"{path.name}:{arc.get('id')}")

        if errors:
            self.record_general("10_APPROVAL_STATES", "FAIL", f"Lỗi trạng thái phê duyệt: {errors}")
            return
        self.record_general("10_APPROVAL_STATES", "PASS", "Không có trạng thái phê duyệt bất hợp lệ hoặc tự ý APPROVED/LOCKED.")

    def check_references_and_security(self) -> None:
        errors: list[str] = []

        env_ex = self.root / ".env.example"
        if env_ex.is_file():
            for lineno, line in enumerate(env_ex.read_text(encoding="utf-8").splitlines(), 1):
                stripped = line.strip()
                if not stripped or stripped.startswith("#"):
                    continue
                if "=" not in stripped:
                    errors.append(f".env.example dòng {lineno}: thiếu dấu '='")
                    continue
                _, val = stripped.split("=", 1)
                if val.strip() != "":
                    errors.append(f".env.example dòng {lineno}: phải để giá trị rỗng")

        for path in sorted((self.root / "13-registry").glob("*.yaml")):
            data = self.yaml_cache.get(path, {})
            for key in ("characters", "series", "ideas", "episodes", "voices", "music", "sfx"):
                for item in data.get(key, []) or []:
                    if not isinstance(item, dict):
                        continue
                    floc = item.get("file_location")
                    if floc and not (self.root / floc).exists():
                        errors.append(f"{path.name}:{item.get('id')} trỏ file_location không tồn tại: {floc}")

        for path in iter_workspace_files(self.root):
            if path.name in {"validate_workspace.py", "test_validation_regression.py"}:
                continue
            if path.suffix in TEXT_EXTENSIONS or path.name in TEXT_FILENAMES:
                content = path.read_text(encoding="utf-8", errors="ignore")
                for pat in SECRET_PATTERNS:
                    if pat.search(content):
                        errors.append(f"Phát hiện chuỗi nghi ngờ secret trong {path.relative_to(self.root)}")

        if errors:
            self.record_general("11_REFERENCES_AND_SECURITY", "FAIL", f"Lỗi tham chiếu/bảo mật: {errors}")
            return
        self.record_general("11_REFERENCES_AND_SECURITY", "PASS", "Không có tham chiếu hỏng, .env.example sạch và không phát hiện secret.")

    def check_exclusions(self) -> None:
        errors: list[str] = []
        gitignore = self.root / ".gitignore"
        if not gitignore.is_file():
            errors.append("Thiếu .gitignore")
        else:
            gi_text = gitignore.read_text(encoding="utf-8")
            missing_tokens = [tok for tok in REQUIRED_GITIGNORE_TOKENS if tok not in gi_text]
            if missing_tokens:
                errors.append(f".gitignore thiếu quy tắc loại trừ: {missing_tokens}")

        forbidden_found: list[str] = []
        for path in iter_workspace_files(self.root):
            rel = path.relative_to(self.root).as_posix()
            if path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
                forbidden_found.append(rel)
            elif path.suffix == ".zip":
                forbidden_found.append(rel)
            elif path.name == ".DS_Store" or "__pycache__" in path.parts:
                forbidden_found.append(rel)

        if forbidden_found:
            errors.append(f"Phát hiện file bị cấm đóng gói trong workspace: {forbidden_found}")

        if errors:
            self.record_general("12_PACKAGE_EXCLUSIONS", "FAIL", f"Lỗi loại trừ đóng gói: {errors}")
            return
        self.record_general("12_PACKAGE_EXCLUSIONS", "PASS", ".gitignore đủ quy tắc và workspace sạch (0 .env, 0 nested .zip, 0 cache).")

    # ------------------------------------------------------------------
    # B. KIỂM ĐỊNH RIÊNG THEO PHASE (PHASE-SPECIFIC VALIDATORS)
    # ------------------------------------------------------------------

    def validate_phase_p0(self) -> None:
        # P0_01: Không khóa sớm Character Bible / Voice và giữ rỗng 4 registry chưa triển khai
        errors_lock: list[str] = []
        char_data = self.yaml_cache.get(self.root / "13-registry/characters.yaml", {})
        for ch in char_data.get("characters", []) or []:
            cid = ch.get("id")
            if ch.get("bible_locked") is True:
                errors_lock.append(f"{cid}: bible_locked không được true tại P0")
            if ch.get("voice_locked") is True:
                errors_lock.append(f"{cid}: voice_locked không được true tại P0")

        for reg_name, key in (
            ("voices.yaml", "voices"),
            ("music.yaml", "music"),
            ("sfx.yaml", "sfx"),
            ("episodes.yaml", "episodes"),
        ):
            reg_data = self.yaml_cache.get(self.root / "13-registry" / reg_name, {})
            if reg_data.get(key) != []:
                errors_lock.append(f"13-registry/{reg_name} phải rỗng hợp lệ tại P0")

        if errors_lock:
            self.record_phase("P0_01_NO_PREMATURE_LOCK", "FAIL", f"Vi phạm ràng buộc riêng P0: {errors_lock}")
        else:
            self.record_phase("P0_01_NO_PREMATURE_LOCK", "PASS", "Chưa khóa Bible/Voice và 4 registry audio/episode rỗng hợp lệ tại P0.")

        # P0_02: Khi đang ở P0, mọi Phase P1..P12 phải là NOT_STARTED
        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        phases = status_data.get("phases", {}) if isinstance(status_data, dict) else {}
        non_idle = [p for p in ALL_PHASES[1:] if (phases.get(p) or {}).get("status") != "NOT_STARTED"]
        if non_idle:
            self.record_phase("P0_02_SUBSEQUENT_PHASES_IDLE", "FAIL", f"Các Phase sau chưa ở NOT_STARTED khi đang ở P0: {non_idle}")
        else:
            self.record_phase("P0_02_SUBSEQUENT_PHASES_IDLE", "PASS", "Toàn bộ P1..P12 đang ở trạng thái NOT_STARTED.")

        # P0_03: Hồ sơ review P0 đầy đủ
        expected_p0_files = [
            f for f in P0_REVIEW_FILES
            if not (self.skip_manifest and f in {"17-reviews/P0/FILE-MANIFEST.json", "17-reviews/P0/VALIDATION-RESULTS.txt"})
        ]
        missing_rev = [f for f in expected_p0_files if not (self.root / f).is_file()]
        if missing_rev:
            self.record_phase("P0_03_P0_REVIEW_DELIVERABLES", "FAIL", f"Thiếu hồ sơ review P0: {missing_rev}")
        else:
            self.record_phase("P0_03_P0_REVIEW_DELIVERABLES", "PASS", f"Đủ {len(expected_p0_files)}/{len(expected_p0_files)} tài liệu hồ sơ 17-reviews/P0/.")

    def validate_phase_p1(self) -> None:
        # Chỉ kiểm tra các tiêu chí khách quan có thể xác minh bằng công cụ (không chấm độ hài/tự nhiên thay con người)
        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        phases = status_data.get("phases", {}) if isinstance(status_data, dict) else {}

        # P1_01: Tiền đề P0 đã APPROVED và P2..P12 đang NOT_STARTED
        p0_obj = phases.get("P0") or {}
        p1_obj = phases.get("P1") or {}
        err_st: list[str] = []
        if p0_obj.get("status") not in APPROVED_LIKE_STATUSES or not p0_obj.get("approval_evidence"):
            err_st.append("P0 phải ở trạng thái APPROVED/LOCKED có approval_evidence trước khi triển khai P1")
        if p1_obj.get("status") in APPROVED_LIKE_STATUSES and not p1_obj.get("approval_evidence"):
            err_st.append("P1 không được tự APPROVED/LOCKED khi thiếu approval_evidence")
        non_idle = [p for p in ALL_PHASES[2:] if (phases.get(p) or {}).get("status") != "NOT_STARTED"]
        if non_idle:
            err_st.append(f"Các Phase sau P1 chưa ở NOT_STARTED: {non_idle}")
        if err_st:
            self.record_phase("P1_01_PREREQUISITES_AND_STATUS", "FAIL", f"Lỗi trạng thái P1: {err_st}")
        else:
            self.record_phase("P1_01_PREREQUISITES_AND_STATUS", "PASS", "P0=APPROVED có bằng chứng, P2..P12=NOT_STARTED, P1 không tự phê duyệt.")

        # P1_02: Đủ 16 file Creative Bible & Calibration Suite
        missing_dna = [f for f in P1_CREATIVE_BIBLE_FILES if not (self.root / f).is_file()]
        if missing_dna:
            self.record_phase("P1_02_CREATIVE_BIBLE_FILES", "FAIL", f"Thiếu {len(missing_dna)} file Creative DNA: {missing_dna}")
        else:
            self.record_phase("P1_02_CREATIVE_BIBLE_FILES", "PASS", f"Đủ {len(P1_CREATIVE_BIBLE_FILES)}/{len(P1_CREATIVE_BIBLE_FILES)} file Creative Bible & Calibration.")

        # P1_03: Kiểm tra định lượng khách quan tối thiểu theo yêu cầu P1
        err_qty: list[str] = []
        def count_matches(rel_path: str, pattern: str) -> int:
            p = self.root / rel_path
            if not p.is_file():
                return 0
            return len(set(re.findall(pattern, p.read_text(encoding="utf-8"))))

        cm_count = count_matches("01-creative-dna/COMEDY_DNA.md", r"### `CM-\d{2}`")
        dlg_count = count_matches("01-creative-dna/DIALOGUE_STYLE_GUIDE.md", r"\| `D\d{2}` \|")
        slop_count = count_matches("01-creative-dna/ANTI_AI_SLOP.md", r"### `AS-\d{2}`")
        hk_count = count_matches("01-creative-dna/calibration/A_HOOK_PAIRS.md", r"### `CAL-HK-\d{2}`")
        pp_count = count_matches("01-creative-dna/calibration/B_PINGPONG_PAIRS.md", r"### `CAL-PP-\d{2}`")
        pl_count = count_matches("01-creative-dna/calibration/C_PUNCHLINE_PAIRS.md", r"### `CAL-PL-\d{2}`")
        sv_count = count_matches("01-creative-dna/calibration/D_SITUATION_VARIATIONS.md", r"## `CAL-SV-\d{2}`")
        cv_count = count_matches("01-creative-dna/calibration/E_CHARACTER_VOICE_CONTRAST.md", r"### `CAL-CV-\d{2}`")
        ms_count = count_matches("01-creative-dna/calibration/F_MICRO_STORIES.md", r"## `CAL-MS-\d{2}`")

        thresholds = [
            ("COMEDY_DNA mechanisms", cm_count, 12),
            ("DIALOGUE BEFORE/AFTER pairs", dlg_count, 40),
            ("ANTI_AI_SLOP defects", slop_count, 20),
            ("Calibration A Hooks", hk_count, 10),
            ("Calibration B Ping-Pong", pp_count, 10),
            ("Calibration C Punchlines", pl_count, 10),
            ("Calibration D Situations", sv_count, 5),
            ("Calibration E Voice Contrasts", cv_count, 5),
            ("Calibration F Micro-Stories", ms_count, 11),
        ]
        for label, actual, minimum in thresholds:
            if actual < minimum:
                err_qty.append(f"{label}: {actual} < {minimum}")

        dlg_guide = self.root / "01-creative-dna/DIALOGUE_STYLE_GUIDE.md"
        if dlg_guide.is_file():
            dlg_text = dlg_guide.read_text(encoding="utf-8")
            for required_marker in ("CHẤT VĂN DÂN DÃ", "GOLD-01", "GOLD-02", "GOLD-03", "30%"):
                if required_marker not in dlg_text:
                    err_qty.append(f"DIALOGUE_STYLE_GUIDE.md thiếu mục bắt buộc: {required_marker}")

        for cal_file in P1_CREATIVE_BIBLE_FILES[10:]:
            p = self.root / cal_file
            if p.is_file() and "CALIBRATION_SAMPLE" not in p.read_text(encoding="utf-8"):
                err_qty.append(f"{cal_file}: thiếu nhãn CALIBRATION_SAMPLE")

        if err_qty:
            self.record_phase("P1_03_QUANTITATIVE_STRUCTURE", "FAIL", f"Chưa đạt định lượng P1: {err_qty}")
        else:
            self.record_phase(
                "P1_03_QUANTITATIVE_STRUCTURE",
                "PASS",
                f"Đạt đủ định lượng: {cm_count} cơ chế hài, {dlg_count} cặp thoại, {slop_count} lỗi slop, Calibration {hk_count}/{pp_count}/{pl_count}/{sv_count}/{cv_count}/{ms_count} có nhãn CALIBRATION_SAMPLE.",
            )

        # P1_04: Kiểm tra biên phạm vi P1 (không khóa Character Bible, không tạo tài sản P2–P10)
        err_scope: list[str] = []
        char_data = self.yaml_cache.get(self.root / "13-registry/characters.yaml", {})
        for ch in char_data.get("characters", []) or []:
            if ch.get("bible_locked") is True or ch.get("voice_locked") is True:
                err_scope.append(f"{ch.get('id')}: không được khóa Bible/Voice tại P1")
        for reg_name, key in (("voices.yaml", "voices"), ("music.yaml", "music"), ("sfx.yaml", "sfx"), ("episodes.yaml", "episodes")):
            if (self.yaml_cache.get(self.root / "13-registry" / reg_name, {}) or {}).get(key) != []:
                err_scope.append(f"13-registry/{reg_name} phải rỗng tại P1")
        p2_chars = [p.name for p in (self.root / "02-universe/characters").iterdir() if p.name != ".gitkeep"]
        if p2_chars:
            err_scope.append(f"Không được tạo file Character Bible P2 trong 02-universe/characters/: {p2_chars}")
        if err_scope:
            self.record_phase("P1_04_SCOPE_AND_NO_PREMATURE_LOCK", "FAIL", f"Vi phạm phạm vi P1: {err_scope}")
        else:
            self.record_phase("P1_04_SCOPE_AND_NO_PREMATURE_LOCK", "PASS", "Đúng phạm vi P1: chưa khóa Bible/Voice, 0 tài sản P2–P10.")

        # P1_05: Đủ 10 tài liệu hồ sơ 17-reviews/P1/
        expected_p1_rev = [
            f for f in P1_REVIEW_FILES
            if not (self.skip_manifest and f in {"17-reviews/P1/FILE-MANIFEST.json", "17-reviews/P1/VALIDATION-RESULTS.txt"})
        ]
        missing_rev = [f for f in expected_p1_rev if not (self.root / f).is_file()]
        if missing_rev:
            self.record_phase("P1_05_P1_REVIEW_DELIVERABLES", "FAIL", f"Thiếu hồ sơ review P1: {missing_rev}")
        else:
            self.record_phase("P1_05_P1_REVIEW_DELIVERABLES", "PASS", f"Đủ {len(expected_p1_rev)}/{len(expected_p1_rev)} tài liệu hồ sơ 17-reviews/P1/ (gồm PRODUCER-READ-FIRST.md).")

        # P1_06: Ghi nhận rõ giới hạn validator kỹ thuật (độ hài/tự nhiên/duyên cần Human Review)
        self.record_phase(
            "P1_06_HUMAN_REVIEW_BOUNDARY",
            "PASS",
            "Validator kỹ thuật chỉ xác nhận cấu trúc/định lượng/quản trị; độ hài, độ tự nhiên tiếng Việt và độ duyên bắt buộc qua Human Review.",
        )

        # P1_07: Chống khẳng định quá mức / tự khen và kiểm tra độ sạch của CREATIVE-BLIND-TEST-V2.md
        err_clean: list[str] = []
        overclaim_phrases = (
            "100% nguyên bản",
            "chắc chắn giữ chân tốt",
            "chắc chắn gây cười",
            "chắc chắn không trùng",
            "đảm bảo viral",
            "tự nhiên 100%",
            "hợp lý tuyệt đối",
            "logic 100%",
            "cực đời",
            "cực duyên",
        )
        scan_dirs = [self.root / "01-creative-dna", self.root / "17-reviews/P1"]
        for sdir in scan_dirs:
            if not sdir.is_dir():
                continue
            for md in sorted(sdir.rglob("*.md")):
                if md.name in {"P1.1-REWORK-REPORT.md", "P1.2-REWORK-REPORT.md", "REQUIREMENTS-TRACEABILITY.md"}:
                    continue
                low = md.read_text(encoding="utf-8").lower()
                for phrase in overclaim_phrases:
                    if phrase in low:
                        err_clean.append(f"{md.relative_to(self.root)} còn chứa cụm bị cấm: '{phrase}'")

        blind_path = self.root / "17-reviews/P1/CREATIVE-BLIND-TEST-V2.md"
        if blind_path.is_file():
            btext = blind_path.read_text(encoding="utf-8")
            found_codes = re.findall(r"^## `(CAL-MS-(?:0[1-9]|1[01]))` — ", btext, flags=re.M)
            if len(set(found_codes)) < 11:
                err_clean.append(f"CREATIVE-BLIND-TEST-V2.md chỉ có {len(set(found_codes))}/11 mẫu")
            elif found_codes[:5] != ["CAL-MS-07", "CAL-MS-08", "CAL-MS-09", "CAL-MS-10", "CAL-MS-11"]:
                err_clean.append(f"CREATIVE-BLIND-TEST-V2.md phải đặt 5 mẫu mới (07..11) lên đầu, hiện là {found_codes[:5]}")
            for bad_marker in ("Miếng hài chính", "Lý do chọn", "Điểm:", "PHÂN TÍCH", "Cơ chế hài", "Ứng viên Pilot", "hay nhất"):
                if bad_marker.lower() in btext.lower():
                    err_clean.append(f"CREATIVE-BLIND-TEST-V2.md chứa bình luận/giải thích bị cấm: '{bad_marker}'")

        if err_clean:
            self.record_phase("P1_07_NO_OVERCLAIMS_AND_CLEAN_BLIND_TEST", "FAIL", f"Lỗi sạch khẳng định/Blind Test V2: {err_clean}")
        else:
            self.record_phase("P1_07_NO_OVERCLAIMS_AND_CLEAN_BLIND_TEST", "PASS", "0 khẳng định quá mức/tự khen và CREATIVE-BLIND-TEST-V2.md sạch đủ 11/11 mẫu (5 mẫu mới lên đầu, 0 bình luận AI).")

    def validate_phase_p2(self) -> None:
        # Chỉ kiểm tra các tiêu chí khách quan cấu trúc/định lượng/quản trị/chống rò rỉ tên (không chấm hài hay tỷ lệ nhận diện người thật)
        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        phases = status_data.get("phases", {}) if isinstance(status_data, dict) else {}

        # P2_01: Tiền đề P0 & P1 đã APPROVED có approval_evidence; P3..P12 đang NOT_STARTED; P2 không tự APPROVED/LOCKED
        err_st: list[str] = []
        for req_p in ("P0", "P1"):
            p_obj = phases.get(req_p) or {}
            if p_obj.get("status") not in APPROVED_LIKE_STATUSES or not p_obj.get("approval_evidence"):
                err_st.append(f"{req_p} phải APPROVED/LOCKED có approval_evidence trước khi triển khai P2")
        p2_obj = phases.get("P2") or {}
        if p2_obj.get("status") in APPROVED_LIKE_STATUSES and not p2_obj.get("approval_evidence"):
            err_st.append("P2 không được tự APPROVED/LOCKED khi thiếu approval_evidence")
        non_idle = [p for p in ALL_PHASES[3:] if (phases.get(p) or {}).get("status") != "NOT_STARTED"]
        if non_idle:
            err_st.append(f"Các Phase sau P2 chưa ở NOT_STARTED: {non_idle}")
        if err_st:
            self.record_phase("P2_01_PREREQUISITES_AND_STATUS", "FAIL", f"Lỗi trạng thái P2: {err_st}")
        else:
            self.record_phase("P2_01_PREREQUISITES_AND_STATUS", "PASS", "P0 & P1=APPROVED có bằng chứng, P3..P12=NOT_STARTED, P2 không tự phê duyệt.")

        # P2_02: Đủ 13 file Character Bible trong 02-universe/
        missing_uni = [f for f in P2_UNIVERSE_FILES if not (self.root / f).is_file()]
        if missing_uni:
            self.record_phase("P2_02_UNIVERSE_DELIVERABLES", "FAIL", f"Thiếu {len(missing_uni)} file trong 02-universe/: {missing_uni}")
        else:
            self.record_phase("P2_02_UNIVERSE_DELIVERABLES", "PASS", f"Đủ {len(P2_UNIVERSE_FILES)}/{len(P2_UNIVERSE_FILES)} tài liệu trong 02-universe/.")

        # P2_03: Mỗi trong 7 hồ sơ nhân vật đủ 25 mục + 10 ví dụ đúng vai (DV-01..10) + 5 sai vai (SV-01..05); CL-CHR-007 có Mô hình A & B
        err_prof: list[str] = []
        char_profiles = P2_UNIVERSE_FILES[1:8]
        for rel in char_profiles:
            p = self.root / rel
            if not p.is_file():
                continue
            txt = p.read_text(encoding="utf-8")
            sec_nums = set(re.findall(r"^(\d{1,2})\.\s+\*\*", txt, flags=re.M))
            if len(sec_nums) < 25:
                err_prof.append(f"{rel}: chỉ có {len(sec_nums)}/25 mục hồ sơ")
            dv_cnt = len(set(re.findall(r"`DV-\d{2}`", txt)))
            sv_cnt = len(set(re.findall(r"`SV-\d{2}`", txt)))
            if dv_cnt < 10:
                err_prof.append(f"{rel}: chỉ có {dv_cnt}/10 ví dụ thoại đúng vai")
            if sv_cnt < 5:
                err_prof.append(f"{rel}: chỉ có {sv_cnt}/5 ví dụ thoại sai vai")
            if rel.endswith("CL-CHR-007_nhan_vien.md"):
                if "Mô hình A" not in txt or "Mô hình B" not in txt:
                    err_prof.append(f"{rel}: thiếu phân tích Mô hình A vs Mô hình B")
        if err_prof:
            self.record_phase("P2_03_CHARACTER_PROFILES_AND_DIALOGUE_DNA", "FAIL", f"Lỗi hồ sơ nhân vật: {err_prof}")
        else:
            self.record_phase("P2_03_CHARACTER_PROFILES_AND_DIALOGUE_DNA", "PASS", "7/7 hồ sơ nhân vật đủ 25 mục + 10 đúng vai + 5 sai vai (70 đúng / 35 sai) + phân tích Mô hình A/B cho CL-CHR-007.")

        # P2_04: Contrast Test (8x7=56), Relationship Matrix (21), Priority Dialogues (16), Locations (10), Continuity (6 nhãn)
        err_rel: list[str] = []
        ct_path = self.root / "17-reviews/P2/CHARACTER-CONTRAST-TEST.md"
        if ct_path.is_file():
            ct_txt = ct_path.read_text(encoding="utf-8")
            ct_cnt = len(set(re.findall(r"^## `CT-0[1-8]`", ct_txt, flags=re.M)))
            react_cnt = len(re.findall(r"^[1-7]\.\s+\*\*[^*]+\(`CL-CHR-00[1-7]`\):\*\*", ct_txt, flags=re.M))
            if ct_cnt < 8 or react_cnt < 56:
                err_rel.append(f"CHARACTER-CONTRAST-TEST.md: {ct_cnt}/8 tình huống, {react_cnt}/56 phản ứng")
        rm_path = self.root / "02-universe/relationships/RELATIONSHIP_MATRIX.md"
        if rm_path.is_file():
            rm_cnt = len(set(re.findall(r"^### `REL-\d{2}`", rm_path.read_text(encoding="utf-8"), flags=re.M)))
            if rm_cnt < 21:
                err_rel.append(f"RELATIONSHIP_MATRIX.md chỉ có {rm_cnt}/21 cặp")
        pd_path = self.root / "02-universe/relationships/PRIORITY_PAIRS_DIALOGUES.md"
        if pd_path.is_file():
            pd_cnt = len(set(re.findall(r"^### `PPD-0[1-8][AB]`", pd_path.read_text(encoding="utf-8"), flags=re.M)))
            if pd_cnt < 16:
                err_rel.append(f"PRIORITY_PAIRS_DIALOGUES.md chỉ có {pd_cnt}/16 đoạn hội thoại")
        loc_path = self.root / "02-universe/locations/LOCATIONS_BIBLE.md"
        if loc_path.is_file():
            loc_cnt = len(set(re.findall(r"^### `LOC-\d{2}`", loc_path.read_text(encoding="utf-8"), flags=re.M)))
            if loc_cnt < 10:
                err_rel.append(f"LOCATIONS_BIBLE.md chỉ có {loc_cnt}/10 bối cảnh")
        con_path = self.root / "02-universe/continuity/CONTINUITY_RULES.md"
        if con_path.is_file():
            con_txt = con_path.read_text(encoding="utf-8")
            for lbl in ("CHARACTER CANON", "PROPOSED", "UNKNOWN", "EPISODE-ONLY", "RECURRING GAG", "TEMPORARY ROLE"):
                if lbl not in con_txt:
                    err_rel.append(f"CONTINUITY_RULES.md thiếu nhãn bắt buộc: {lbl}")
        if err_rel:
            self.record_phase("P2_04_CONTRAST_RELATIONS_LOCATIONS_CONTINUITY", "FAIL", f"Thiếu định lượng P2: {err_rel}")
        else:
            self.record_phase("P2_04_CONTRAST_RELATIONS_LOCATIONS_CONTINUITY", "PASS", "Đủ 8 tình huống/56 phản ứng, 21 cặp quan hệ, 16 đoạn thoại ưu tiên, 10 bối cảnh và 6 nhãn continuity.")

        # P2_05: Biên phạm vi P2 (đúng 7 nhân vật, chưa khóa bible/voice/family, 4 registry rỗng, chưa triển khai P3)
        err_scope: list[str] = []
        char_data = self.yaml_cache.get(self.root / "13-registry/characters.yaml", {})
        chars_list = char_data.get("characters", []) or []
        if len(chars_list) != 7:
            err_scope.append(f"Không được tự tạo nhân vật mới tại P2 (hiện có {len(chars_list)}/7)")
        for ch in chars_list:
            if ch.get("bible_locked") is True or ch.get("voice_locked") is True or ch.get("family_relations_locked") is True:
                err_scope.append(f"{ch.get('id')}: không được khóa bible/voice/family tại P2")
        for reg_name, key in (("voices.yaml", "voices"), ("music.yaml", "music"), ("sfx.yaml", "sfx"), ("episodes.yaml", "episodes")):
            if (self.yaml_cache.get(self.root / "13-registry" / reg_name, {}) or {}).get(key) != []:
                err_scope.append(f"13-registry/{reg_name} phải rỗng tại P2")
        p3_ideas = [p.name for p in (self.root / "03-story-engine/ideas").iterdir() if p.name != ".gitkeep"]
        if p3_ideas:
            err_scope.append(f"Không được tạo kho ý tưởng P3 tại P2: {p3_ideas}")
        if err_scope:
            self.record_phase("P2_05_SCOPE_AND_NO_PREMATURE_LOCK", "FAIL", f"Vi phạm phạm vi P2: {err_scope}")
        else:
            self.record_phase("P2_05_SCOPE_AND_NO_PREMATURE_LOCK", "PASS", "Đúng phạm vi P2: đúng 7 nhân vật, chưa khóa Bible/Voice/Family, 0 tài sản P3–P10.")

        # P2_06: Đủ 13 file hồ sơ 17-reviews/P2/
        expected_p2_rev = [
            f for f in P2_REVIEW_FILES
            if not (self.skip_manifest and f in {"17-reviews/P2/FILE-MANIFEST.json", "17-reviews/P2/VALIDATION-RESULTS.txt"})
        ]
        missing_rev = [f for f in expected_p2_rev if not (self.root / f).is_file()]
        if missing_rev:
            self.record_phase("P2_06_P2_REVIEW_DELIVERABLES", "FAIL", f"Thiếu hồ sơ review P2: {missing_rev}")
        else:
            self.record_phase("P2_06_P2_REVIEW_DELIVERABLES", "PASS", f"Đủ {len(expected_p2_rev)}/{len(expected_p2_rev)} tài liệu hồ sơ 17-reviews/P2/ (gồm PRODUCER-READ-FIRST.md).")

        # P2_07: Blind Character Test sạch 0 rò rỉ tên nhân vật + chống tự khen trên 02-universe/ và 17-reviews/P2/
        err_clean: list[str] = []
        blind_path = self.root / "17-reviews/P2/CHARACTER-BLIND-TEST.md"
        if blind_path.is_file():
            btext = blind_path.read_text(encoding="utf-8")
            q_cnt = len(set(re.findall(r"`BT-Q\d{2}`", btext)))
            r_cnt = len(set(re.findall(r"`BT-R0[1-7]`", btext)))
            d_cnt = len(set(re.findall(r"^### `BT-D0[1-5]`", btext, flags=re.M)))
            if q_cnt < 21 or r_cnt < 7 or d_cnt < 5:
                err_clean.append(f"CHARACTER-BLIND-TEST.md thiếu mục: {q_cnt}/21 câu, {r_cnt}/7 phản ứng, {d_cnt}/5 đoạn thoại")
            leak_tokens = ("cu lươn", "bố lé", "bố lùn", "mẹ lé", "bác tám", "ông nội", "bà hàng xóm", "nhân viên", "cl-chr-", "đáp án")
            low_b = btext.lower()
            for tok in leak_tokens:
                if tok in low_b:
                    err_clean.append(f"CHARACTER-BLIND-TEST.md rò rỉ danh tính/đáp án: '{tok}'")

        overclaim_phrases = (
            "100% nguyên bản",
            "chắc chắn giữ chân tốt",
            "chắc chắn gây cười",
            "chắc chắn không trùng",
            "đảm bảo viral",
            "tự nhiên 100%",
            "hợp lý tuyệt đối",
            "logic 100%",
            "cực đời",
            "cực duyên",
        )
        for sdir in (self.root / "02-universe", self.root / "17-reviews/P2"):
            if not sdir.is_dir():
                continue
            for md in sorted(sdir.rglob("*.md")):
                low = md.read_text(encoding="utf-8").lower()
                for phrase in overclaim_phrases:
                    if phrase in low:
                        err_clean.append(f"{md.relative_to(self.root)} chứa cụm tự khen/khẳng định bị cấm: '{phrase}'")

        if err_clean:
            self.record_phase("P2_07_CLEAN_BLIND_TEST_AND_NO_OVERCLAIMS", "FAIL", f"Lỗi Blind Test / Tự khen P2: {err_clean}")
        else:
            self.record_phase("P2_07_CLEAN_BLIND_TEST_AND_NO_OVERCLAIMS", "PASS", "CHARACTER-BLIND-TEST.md sạch đủ 21/7/5 với 0 rò rỉ tên nhân vật; 0 cụm tự khen trên toàn 02-universe/ và 17-reviews/P2/.")

        # P2_08: Ghi nhận rõ giới hạn validator kỹ thuật (không chấm hài hay tỷ lệ nhận diện thay người thật)
        self.record_phase(
            "P2_08_HUMAN_REVIEW_BOUNDARY",
            "PASS",
            "Validator kỹ thuật chỉ xác nhận cấu trúc/định lượng/quản trị/chống rò rỉ; độ hài và tỷ lệ nhận diện nhân vật bắt buộc qua Human Review.",
        )

    def validate_phase_p3(self) -> None:
        # Chỉ kiểm tra tiêu chí khách quan cấu trúc/bằng chứng/định lượng/quản trị/chống rò rỉ Blind Test
        status_data = self.yaml_cache.get(self.root / "PROJECT_STATUS.yaml", {})
        phases = status_data.get("phases", {}) if isinstance(status_data, dict) else {}

        # P3_01: Tiền đề P0, P1, P2 đã APPROVED có approval_evidence; P4..P12 đang NOT_STARTED; P3 không tự APPROVED/LOCKED
        err_st: list[str] = []
        for req_p in ("P0", "P1", "P2"):
            p_obj = phases.get(req_p) or {}
            if p_obj.get("status") not in APPROVED_LIKE_STATUSES or not p_obj.get("approval_evidence"):
                err_st.append(f"{req_p} phải APPROVED/LOCKED có approval_evidence trước khi triển khai P3")
        p3_obj = phases.get("P3") or {}
        if p3_obj.get("status") in APPROVED_LIKE_STATUSES and not p3_obj.get("approval_evidence"):
            err_st.append("P3 không được tự APPROVED/LOCKED khi thiếu approval_evidence")
        non_idle = [p for p in ALL_PHASES[4:] if (phases.get(p) or {}).get("status") != "NOT_STARTED"]
        if non_idle:
            err_st.append(f"Các Phase sau P3 chưa ở NOT_STARTED: {non_idle}")
        if err_st:
            self.record_phase("P3_01_PREREQUISITES_AND_STATUS", "FAIL", f"Lỗi trạng thái P3: {err_st}")
        else:
            self.record_phase("P3_01_PREREQUISITES_AND_STATUS", "PASS", "P0/P1/P2=APPROVED có bằng chứng, P4..P12=NOT_STARTED, P3 không tự phê duyệt.")

        # P3_02: Đủ 14 file Story Engine cốt lõi + registry ideas + tool checks
        missing_se = [f for f in P3_STORY_ENGINE_FILES if not (self.root / f).is_file()]
        if missing_se:
            self.record_phase("P3_02_STORY_ENGINE_DELIVERABLES", "FAIL", f"Thiếu {len(missing_se)} file P3: {missing_se}")
        else:
            self.record_phase("P3_02_STORY_ENGINE_DELIVERABLES", "PASS", f"Đủ {len(P3_STORY_ENGINE_FILES)}/{len(P3_STORY_ENGINE_FILES)} tài liệu Story Engine, registry ideas và tool kiểm thử.")

        # P3_03: Keyword (>=100 / >=15 nhóm), Competitor (>=8 kênh / >=30 URL thật), Trend (6 trạng thái)
        err_res: list[str] = []
        kw_groups = kw_items = ch_rows = 0
        yt_urls: set[str] = set()
        kw_path = self.root / "03-story-engine/research/KEYWORD_LIBRARY.md"
        if kw_path.is_file():
            kw_txt = kw_path.read_text(encoding="utf-8")
            kw_groups = len(set(re.findall(r"^## Nhóm \d{2}", kw_txt, flags=re.M)))
            kw_items = len(re.findall(r"^\d+\.\s+`[^`]+`", kw_txt, flags=re.M))
            if kw_groups < 15 or kw_items < 100:
                err_res.append(f"KEYWORD_LIBRARY.md: {kw_items}/100 từ khóa, {kw_groups}/15 nhóm")
        comp_path = self.root / "17-reviews/P3/COMPETITOR-EVIDENCE.md"
        if comp_path.is_file():
            comp_txt = comp_path.read_text(encoding="utf-8")
            yt_urls = set(re.findall(r"https://www\.youtube\.com/(?:watch\?v=|shorts/)[A-Za-z0-9_-]+", comp_txt))
            ch_rows = len(re.findall(r"^\|\s*\d+\s*\|\s*\*\*[^*]+\*\*", comp_txt, flags=re.M))
            if ch_rows < 8 or len(yt_urls) < 30:
                err_res.append(f"COMPETITOR-EVIDENCE.md: {ch_rows}/8 kênh, {len(yt_urls)}/30 video URL")
        tr_path = self.root / "03-story-engine/trends/TREND_MANAGEMENT_SYSTEM.md"
        if tr_path.is_file():
            tr_txt = tr_path.read_text(encoding="utf-8")
            for st_tok in ("NEW", "OBSERVING", "USABLE", "SATURATED", "EXPIRED", "REJECTED"):
                if st_tok not in tr_txt:
                    err_res.append(f"TREND_MANAGEMENT_SYSTEM.md thiếu trạng thái: {st_tok}")
        obs_cnt = obs_groups = 0
        obs_path = self.root / "03-story-engine/research/VIETNAMESE_LIFE_OBSERVATIONS.md"
        if obs_path.is_file():
            obs_txt = obs_path.read_text(encoding="utf-8")
            obs_cnt = len(set(re.findall(r"`OBS-\d{2}`", obs_txt)))
            obs_groups = len(set(re.findall(r"^## Nhóm \d{2}", obs_txt, flags=re.M)))
            if obs_cnt < 40 or obs_groups < 10:
                err_res.append(f"VIETNAMESE_LIFE_OBSERVATIONS.md: {obs_cnt}/40 quan sát, {obs_groups}/10 nhóm")
        if err_res:
            self.record_phase("P3_03_RESEARCH_KEYWORDS_TRENDS_COMPETITORS", "FAIL", f"Thiếu định lượng nghiên cứu: {err_res}")
        else:
            self.record_phase("P3_03_RESEARCH_KEYWORDS_TRENDS_COMPETITORS", "PASS", f"Đạt chuẩn nghiên cứu: {kw_items} từ khóa/{kw_groups} nhóm, {ch_rows} kênh/{len(yt_urls)} URL công khai thật, {obs_cnt} quan sát/{obs_groups} nhóm, đủ 6 trạng thái trend.")

        # P3_04: Phễu 60 -> 30 loại -> 60 Idea Cards duy nhất (CL-IDEA-0001..0060) đủ 22+10 trường
        err_fun: list[str] = []
        raw_path = self.root / "03-story-engine/ideas/RAW_PREMISES_60.md"
        if raw_path.is_file():
            raw_cnt = len(set(re.findall(r"`RAW-\d{2}`", raw_path.read_text(encoding="utf-8"))))
            if raw_cnt < 60:
                err_fun.append(f"RAW_PREMISES_60.md chỉ có {raw_cnt}/60 premise")
        rej_path = self.root / "03-story-engine/archive/REJECTED_PREMISES.md"
        if rej_path.is_file():
            rej_cnt = len(set(re.findall(r"`RAW-\d{2}`", rej_path.read_text(encoding="utf-8"))))
            if rej_cnt < 30:
                err_fun.append(f"REJECTED_PREMISES.md chỉ có {rej_cnt}/30 premise loại")
        ic_data_1 = self.yaml_cache.get(self.root / "03-story-engine/ideas/IDEA_CARDS_30.yaml", {})
        ic_data_2 = self.yaml_cache.get(self.root / "03-story-engine/ideas/IDEA_CARDS_P3_1.yaml", {})
        ideas_list = list(ic_data_1.get("ideas", []) if isinstance(ic_data_1, dict) else [])
        ideas_list.extend(ic_data_2.get("ideas", []) if isinstance(ic_data_2, dict) else [])
        req_32 = {
            "inspiration_source", "keywords", "topic", "conflict", "character_ids", "motivations", "hook",
            "comedy_mechanism", "twist", "punchline", "similar_episodes", "referenced_competitors",
            "research_date", "research_evidence", "story_pattern", "conflict_type", "winner_character",
            "loser_character", "twist_type", "ending_type", "character_dynamic", "punchline_owner",
            "idea_id", "title", "version", "status", "target_duration", "location", "required_props",
            "production_complexity", "evergreen_or_trend", "evidence_level",
        }
        seen_idea_ids: set[str] = set()
        if len(ideas_list) < 60:
            err_fun.append(f"Tổng Idea Cards chỉ có {len(ideas_list)}/60")
        else:
            for c in ideas_list:
                cid = str(c.get("idea_id", ""))
                if cid in seen_idea_ids:
                    err_fun.append(f"Trùng Permanent Idea ID: {cid}")
                    break
                seen_idea_ids.add(cid)
                missing_k = req_32 - set(c.keys())
                if missing_k:
                    err_fun.append(f"{cid} thiếu trường: {sorted(missing_k)}")
                    break
        if err_fun:
            self.record_phase("P3_04_IDEA_FUNNEL_AND_22_FIELDS", "FAIL", f"Lỗi phễu ý tưởng/schema: {err_fun}")
        else:
            self.record_phase("P3_04_IDEA_FUNNEL_AND_22_FIELDS", "PASS", f"Đủ phễu P3+P3.1 với {len(seen_idea_ids)} Permanent Idea ID duy nhất hợp lệ 32/32 trường (22 ARCHITECTURE + 10 quản trị).")

        # P3_05 (FIX 04 + P3.2.1 FIX 02 — EXECUTABLE QA & REPORT CONTENT INTEGRITY):
        # Thực thi thật story_engine_checks.py --json-summary và so sánh từng dòng kết quả + số liệu với báo cáo
        err_exec: list[str] = []
        se_script = self.root / "16-tools/story_engine_checks.py"
        req_ids = [f"T{i:02d}" for i in range(1, 37)]
        req_base_24 = [f"T{i:02d}" for i in range(1, 25)]
        exec_summary: dict[str, Any] = {}
        exec_by_id: dict[str, dict[str, Any]] = {}
        if not se_script.is_file():
            err_exec.append("Thiếu 16-tools/story_engine_checks.py")
        else:
            proc = subprocess.run(
                [sys.executable, str(se_script), "--root", str(self.root), "--json-summary"],
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                err_exec.append(f"story_engine_checks.py trả về exit_code={proc.returncode} (FAIL thực thi thật)")
            try:
                exec_summary = json.loads(proc.stdout)
            except Exception as exc:
                err_exec.append(f"Không parse được JSON output của story_engine_checks.py: {exc}")
            if exec_summary:
                if exec_summary.get("exit_code") != 0 or exec_summary.get("failed_tests", 1) != 0:
                    err_exec.append(f"Thực thi thật có test thất bại: failed_tests={exec_summary.get('failed_tests')}")
                if exec_summary.get("duplicate_test_ids"):
                    err_exec.append(f"Trùng test ID trong thực thi: {exec_summary.get('duplicate_test_ids')}")
                got_ids = set(exec_summary.get("test_ids") or [])
                miss_24 = [x for x in req_base_24 if x not in got_ids]
                miss_36 = [x for x in req_ids if x not in got_ids]
                if miss_24 or miss_36:
                    err_exec.append(f"Thiếu test ID bắt buộc khi thực thi thật: {miss_36}")
                if exec_summary.get("idea_cards_count") != 60 or exec_summary.get("real_pairs_checked") != 1770:
                    err_exec.append(
                        f"Dữ liệu thật không đủ: cards={exec_summary.get('idea_cards_count')}/60, pairs={exec_summary.get('real_pairs_checked')}/1770"
                    )
                for row in exec_summary.get("test_results") or []:
                    if isinstance(row, dict) and row.get("id"):
                        exec_by_id[str(row["id"])] = row

        # So sánh nội dung thực tế (actual + status + ID duy nhất) của cả 3 báo cáo test với kết quả thực thi thật
        report_specs = [
            ("03-story-engine/originality/TARGETED_TESTS_RESULTS.md", 3, 5),
            ("17-reviews/P3/STORY-ENGINE-REGRESSION-REPORT.md", 3, 5),
            ("17-reviews/P3.2/EXECUTABLE-TEST-RESULTS.md", 3, 4),
        ]
        exp_summary_tok = f"{exec_summary.get('passed_tests', 36)}/{exec_summary.get('total_tests', 36)}` PASS"
        for rep_rel, actual_col, status_col in report_specs:
            rp = self.root / rep_rel
            if not rp.is_file():
                err_exec.append(f"Thiếu báo cáo {rep_rel}")
                continue
            rtxt = rp.read_text(encoding="utf-8")
            if exp_summary_tok not in rtxt:
                err_exec.append(f"{rep_rel} lệch header tổng kết (kỳ vọng chứa '{exp_summary_tok}')")
            seen_md_ids: list[str] = []
            for line in rtxt.splitlines():
                if not line.startswith("| `T"):
                    continue
                cols = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cols) <= max(actual_col, status_col):
                    continue
                tid = cols[0].strip("`")
                seen_md_ids.append(tid)
                md_actual = cols[actual_col].strip("`")
                md_status = cols[status_col].replace("*", "").strip()
                exp_row = exec_by_id.get(tid)
                if not exp_row:
                    err_exec.append(f"{rep_rel} chứa test ID ngoài thực thi: {tid}")
                    continue
                exp_status = "PASS" if exp_row["pass"] else "FAIL"
                if md_status != exp_status:
                    err_exec.append(f"{rep_rel} lệch trạng thái {tid}: report={md_status} != exec={exp_status}")
                if md_actual != exp_row["actual"]:
                    err_exec.append(f"{rep_rel} lệch kết quả thực tế (actual) của {tid} so với thực thi thật")
            id_counts = Counter(seen_md_ids)
            dups_md = sorted(k for k, v in id_counts.items() if v != 1)
            miss_md = [x for x in req_ids if id_counts.get(x, 0) != 1]
            if dups_md or miss_md:
                err_exec.append(f"{rep_rel} lệch/thiếu/lặp ID (dups={dups_md}, missing={miss_md[:5]})")

        # So sánh số liệu dữ liệu thật trong 17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md với real_data_metrics
        rd_path = self.root / "17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md"
        rd_metrics = exec_summary.get("real_data_metrics") or {}
        if not rd_path.is_file():
            err_exec.append("Thiếu 17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md")
        elif rd_metrics:
            rd_txt = rd_path.read_text(encoding="utf-8")
            metric_patterns = [
                ("total_cards", r"\|\s*Tổng số Idea Cards thật\s*\|\s*`(\d+)`\s*\|"),
                ("published_count", r"\|\s*Ý tưởng đã xuất bản \(`PUBLISHED`\)\s*\|\s*`(\d+)`\s*\|"),
                ("unproduced_count", r"\|\s*Ý tưởng chưa sản xuất \(`UNPRODUCED`\)\s*\|\s*`(\d+)`\s*\|"),
                ("total_pairs_checked", r"\|\s*Tổng số cặp đã quét \(`C\(60, 2\)`\)\s*\|\s*`(\d+)`\s*\|"),
                ("warn_or_reject", r"\|\s*Cặp bị chặn / cảnh báo nặng \(`WARN_OR_REJECT`\)\s*\|\s*`(\d+)`\s*\|"),
                ("editorial_review_required", r"\|\s*Cặp cần biên tập kiểm paraphrase \(`EDITORIAL_REVIEW_REQUIRED`\)\s*\|\s*`(\d+)`\s*\|"),
                ("suspected_pairs_count", r"\|\s*Cặp nghi trùng / gần nhau cần lưu ý \(`WATCH_NEAR_SIMILAR`\)\s*\|\s*`(\d+)`\s*\|"),
                ("same_topic_only_allowed_pairs", r"\|\s*Cặp chỉ trùng chủ đề \(`LEVEL_1_SAME_TOPIC_ALLOWED`\)\s*\|\s*`(\d+)`\s*\|"),
                ("same_mechanism_pairs", r"\|\s*Cặp cùng mã cơ chế \(`LEVEL_3_SAME_MECHANISM`\)\s*\|\s*`(\d+)`\s*\|"),
            ]
            for m_key, m_pat in metric_patterns:
                mm = re.search(m_pat, rd_txt)
                if not mm or int(mm.group(1)) != int(rd_metrics.get(m_key, -1)):
                    err_exec.append(
                        f"REAL-DATA-ORIGINALITY-REPORT.md lệch chỉ số {m_key}: report={mm.group(1) if mm else None} != exec={rd_metrics.get(m_key)}"
                    )
            pair_table_rows = re.findall(r"^\|\s*`\d+`\s*\|\s*`CL-IDEA-\d{4}`", rd_txt, flags=re.M)
            if len(pair_table_rows) != int(rd_metrics.get("suspected_pairs_count", -1)):
                err_exec.append(
                    f"REAL-DATA-ORIGINALITY-REPORT.md số dòng bảng cặp nghi trùng={len(pair_table_rows)} != exec={rd_metrics.get('suspected_pairs_count')}"
                )

        if err_exec:
            self.record_phase("P3_05_TARGETED_STORY_ENGINE_TESTS", "FAIL", f"Lỗi Executable QA & Report Integrity P3: {err_exec[:6]}")
        else:
            self.record_phase(
                "P3_05_TARGETED_STORY_ENGINE_TESTS",
                "PASS",
                f"Thực thi thật story_engine_checks.py PASS {exec_summary.get('passed_tests')}/{exec_summary.get('total_tests')} (ID duy nhất T01–T36), 60 cards / 1.770 cặp thật, khớp 100% nội dung từng dòng với 4 báo cáo.",
            )

        # P3_06: Biên phạm vi P3 (không khóa bible/voice/family, 4 registry audio/episode rỗng, 0 kịch bản P4)
        err_scope: list[str] = []
        char_data = self.yaml_cache.get(self.root / "13-registry/characters.yaml", {})
        for ch in char_data.get("characters", []) or []:
            if ch.get("bible_locked") is True or ch.get("voice_locked") is True or ch.get("family_relations_locked") is True:
                err_scope.append(f"{ch.get('id')}: không được khóa bible/voice/family tại P3")
        for reg_name, key in (("voices.yaml", "voices"), ("music.yaml", "music"), ("sfx.yaml", "sfx"), ("episodes.yaml", "episodes")):
            if (self.yaml_cache.get(self.root / "13-registry" / reg_name, {}) or {}).get(key) != []:
                err_scope.append(f"13-registry/{reg_name} phải rỗng tại P3")
        for sub in ("rules", "structures", "dialogue", "hooks", "twists", "verification"):
            p4_items = [p.name for p in (self.root / "04-script-studio" / sub).iterdir() if p.name != ".gitkeep"]
            if p4_items:
                err_scope.append(f"Không được tạo tài liệu P4 trong 04-script-studio/{sub}/: {p4_items}")
        if err_scope:
            self.record_phase("P3_06_SCOPE_AND_NO_PREMATURE_LOCK", "FAIL", f"Vi phạm phạm vi P3: {err_scope}")
        else:
            self.record_phase("P3_06_SCOPE_AND_NO_PREMATURE_LOCK", "PASS", "Đúng phạm vi P3: chưa khóa Bible/Voice/Family, 0 tài sản P4–P10.")

        # P3_07: Đủ 19 file hồ sơ 17-reviews/P3/
        expected_p3_rev = [
            f for f in P3_REVIEW_FILES
            if not (self.skip_manifest and f in {"17-reviews/P3/FILE-MANIFEST.json", "17-reviews/P3/VALIDATION-RESULTS.txt"})
        ]
        missing_rev = [f for f in expected_p3_rev if not (self.root / f).is_file()]
        if missing_rev:
            self.record_phase("P3_07_P3_REVIEW_DELIVERABLES", "FAIL", f"Thiếu hồ sơ review P3: {missing_rev}")
        else:
            self.record_phase("P3_07_P3_REVIEW_DELIVERABLES", "PASS", f"Đủ {len(expected_p3_rev)}/{len(expected_p3_rev)} tài liệu hồ sơ 17-reviews/P3/.")

        # P3_08: Sạch IDEA-BLIND-TEST.md, IDEA-BLIND-TEST-V2.md, CHARACTER-BLIND-TEST-V2.md, và 0 cụm tự khen bị cấm
        err_clean: list[str] = []
        ibt_path = self.root / "17-reviews/P3/IDEA-BLIND-TEST.md"
        if ibt_path.is_file():
            itext = ibt_path.read_text(encoding="utf-8")
            ibt_cnt = len(set(re.findall(r"^## `IBT-(?:0[1-9]|10)`", itext, flags=re.M)))
            if ibt_cnt < 10:
                err_clean.append(f"IDEA-BLIND-TEST.md chỉ có {ibt_cnt}/10 ý tưởng")
            for bad_m in ("Top 5", "điểm:", "88/100", "CL-IDEA-", "ưu tiên nhất"):
                if bad_m.lower() in itext.lower():
                    err_clean.append(f"IDEA-BLIND-TEST.md làm lộ thông tin chọn lọc: '{bad_m}'")
        ibt2_path = self.root / "17-reviews/P3/IDEA-BLIND-TEST-V2.md"
        if ibt2_path.is_file():
            i2text = ibt2_path.read_text(encoding="utf-8")
            ibt2_cnt = len(set(re.findall(r"^## `IB2-(?:0[1-9]|10)`", i2text, flags=re.M)))
            if ibt2_cnt < 10:
                err_clean.append(f"IDEA-BLIND-TEST-V2.md chỉ có {ibt2_cnt}/10 ý tưởng")
            for bad_m in ("Top 5", "điểm:", "/100", "CL-IDEA-", "ưu tiên nhất", "pilot"):
                if bad_m.lower() in i2text.lower():
                    err_clean.append(f"IDEA-BLIND-TEST-V2.md làm lộ thông tin chọn lọc: '{bad_m}'")
        cb2_path = self.root / "17-reviews/P3/CHARACTER-BLIND-TEST-V2.md"
        if cb2_path.is_file():
            ctext = cb2_path.read_text(encoding="utf-8")
            q2 = len(set(re.findall(r"`CB2-Q\d{2}`", ctext)))
            r2 = len(set(re.findall(r"`CB2-R0[1-7]`", ctext)))
            if q2 < 21 or r2 < 7:
                err_clean.append(f"CHARACTER-BLIND-TEST-V2.md thiếu mục: {q2}/21 câu, {r2}/7 phản ứng")
            for tok in ("cu lươn", "bố lé", "bố lùn", "mẹ lé", "bác tám", "ông nội", "bà hàng xóm", "nhân viên", "cl-chr-"):
                if tok in ctext.lower():
                    err_clean.append(f"CHARACTER-BLIND-TEST-V2.md rò rỉ tên nhân vật: '{tok}'")

        overclaim_phrases = (
            "100% nguyên bản",
            "chắc chắn giữ chân tốt",
            "chắc chắn gây cười",
            "chắc chắn không trùng",
            "chắc chắn viral",
            "đảm bảo viral",
            "tự nhiên 100%",
            "hợp lý tuyệt đối",
            "logic 100%",
            "rất đời",
            "cực đời",
            "cực duyên",
            "cực hài",
            "rất việt nam",
        )
        for sdir in (self.root / "03-story-engine", self.root / "17-reviews/P3"):
            if not sdir.is_dir():
                continue
            for md in sorted(sdir.rglob("*.md")):
                if md.name in {"ORIGINALITY_ENGINE.md", "ORIGINALITY-REPORT.md", "REQUIREMENTS-TRACEABILITY.md"}:
                    continue
                low = md.read_text(encoding="utf-8").lower()
                for phrase in overclaim_phrases:
                    if phrase in low:
                        err_clean.append(f"{md.relative_to(self.root)} chứa cụm tự khen/khẳng định bị cấm: '{phrase}'")

        if err_clean:
            self.record_phase("P3_08_CLEAN_BLIND_TESTS_AND_NO_OVERCLAIMS", "FAIL", f"Lỗi Blind Tests / Tự khen P3: {err_clean}")
        else:
            self.record_phase("P3_08_CLEAN_BLIND_TESTS_AND_NO_OVERCLAIMS", "PASS", "IDEA-BLIND-TEST.md (10/10), IDEA-BLIND-TEST-V2.md (10/10) và CHARACTER-BLIND-TEST-V2.md (21/7) đều sạch 0 rò rỉ; 0 cụm tự khen.")

        # P3_09: Ghi nhận ranh giới Human Review
        self.record_phase(
            "P3_09_HUMAN_REVIEW_BOUNDARY",
            "PASS",
            "Validator kỹ thuật chỉ xác nhận cấu trúc/bằng chứng/schema/độ sạch Blind Test; đánh giá độ hài Top 10 và tỷ lệ nhận diện nhân vật bắt buộc qua Human Review.",
        )

        # P3_10 (FIX 01 & FIX 05): Kiểm toán SSOT Mapping (blind_id -> idea_id -> title -> character -> score -> ranking) & Producer Watchlist
        err_map: list[str] = []
        ssot_path = self.root / "03-story-engine/ideas/P3_SELECTION_SSOT.yaml"
        ssot = self.yaml_cache.get(ssot_path) if ssot_path.is_file() else None
        if not isinstance(ssot, dict):
            err_map.append("Thiếu hoặc không đọc được 03-story-engine/ideas/P3_SELECTION_SSOT.yaml")
        else:
            cards_by_id = {c["idea_id"]: c for c in ideas_list if isinstance(c, dict) and c.get("idea_id")}
            char_map = {
                ch["id"]: ch["display_name"]
                for ch in (char_data.get("characters") or [])
                if isinstance(ch, dict) and ch.get("id")
            }
            reg_ideas = (self.yaml_cache.get(self.root / "13-registry/ideas.yaml", {}) or {}).get("ideas") or []
            reg_by_id = {x["id"]: x for x in reg_ideas if isinstance(x, dict) and x.get("id")}

            # 1) 60/60 registry display_name == YAML title
            for cid, card in cards_by_id.items():
                ritem = reg_by_id.get(cid)
                if not ritem:
                    err_map.append(f"13-registry/ideas.yaml thiếu {cid}")
                elif ritem.get("display_name") != card.get("title"):
                    err_map.append(f"13-registry/ideas.yaml lệch title {cid}: {ritem.get('display_name')!r} != {card.get('title')!r}")

            # 2) Tính kỳ vọng chuẩn từ SSOT
            blind_rows = ssot.get("blind_test_v2") or []
            if len(blind_rows) != 10:
                err_map.append(f"P3_SELECTION_SSOT.yaml phải có đủ 10 blind_test_v2 entries (thực tế {len(blind_rows)})")
            blind_to_idea = {r["blind_id"]: r["idea_id"] for r in blind_rows if isinstance(r, dict)}
            idea_to_blind = {r["idea_id"]: r["blind_id"] for r in blind_rows if isinstance(r, dict)}
            if len(blind_to_idea) != 10 or len(idea_to_blind) != 10:
                err_map.append("blind_test_v2 có mã blind_id hoặc idea_id trùng lặp")

            score_by_idea: dict[str, int] = {}
            for r in ssot.get("rubric_v2_scores") or []:
                if isinstance(r, dict) and r.get("idea_id") and isinstance(r.get("scores"), dict):
                    score_by_idea[r["idea_id"]] = sum(int(v) for v in r["scores"].values())

            top10_sorted = sorted(
                [(cid, score_by_idea.get(cid, -1)) for cid in idea_to_blind],
                key=lambda x: (-x[1], x[0]),
            )
            rank_by_idea = {cid: idx for idx, (cid, _) in enumerate(top10_sorted, start=1)}

            expected_blinds = set(blind_to_idea.keys())
            expected_ideas = set(idea_to_blind.keys())
            expected_ranks = set(range(1, 11))

            def check_unique_10(doc_name: str, b_list: list[str], i_list: list[str] | None = None, r_list: list[int] | None = None) -> None:
                if len(b_list) != 10 or set(b_list) != expected_blinds:
                    err_map.append(f"{doc_name} thiếu hoặc lặp blind_id (count={len(b_list)}, unique={len(set(b_list))})")
                if i_list is not None and (len(i_list) != 10 or set(i_list) != expected_ideas):
                    err_map.append(f"{doc_name} thiếu hoặc lặp idea_id (count={len(i_list)}, unique={len(set(i_list))})")
                if r_list is not None and (len(r_list) != 10 or set(r_list) != expected_ranks):
                    err_map.append(f"{doc_name} thiếu hoặc lặp ranking 1..10 (ranks={r_list})")

            # 3) Kiểm tra 17-reviews/P3/IDEA-BLIND-TEST-V2.md (10/10 duy nhất blind_id -> title -> characters)
            if ibt2_path.is_file():
                i2_txt = ibt2_path.read_text(encoding="utf-8")
                blocks = re.findall(r"^## `(IB2-\d{2})` — (.+?)\n- \*\*Nhân vật:\*\* (.+?)\n", i2_txt, flags=re.M)
                check_unique_10("IDEA-BLIND-TEST-V2.md", [b[0] for b in blocks])
                for bid, b_title, b_chars in blocks:
                    exp_id = blind_to_idea.get(bid)
                    if not exp_id or exp_id not in cards_by_id:
                        err_map.append(f"IDEA-BLIND-TEST-V2.md: {bid} không có trong SSOT")
                        continue
                    exp_card = cards_by_id[exp_id]
                    exp_chars = ", ".join(char_map.get(x, x) for x in exp_card["character_ids"])
                    if b_title.strip() != exp_card["title"]:
                        err_map.append(f"IDEA-BLIND-TEST-V2.md sai title {bid}: {b_title.strip()!r} != {exp_card['title']!r}")
                    if b_chars.strip() != exp_chars:
                        err_map.append(f"IDEA-BLIND-TEST-V2.md sai nhân vật {bid}: {b_chars.strip()!r} != {exp_chars!r}")

            # 4) Kiểm tra 17-reviews/P3/IDEA-SELECTION-REPORT.md (đủ & duy nhất 10/10 rank, blind_id, idea_id, title, characters, score)
            isr_path = self.root / "17-reviews/P3/IDEA-SELECTION-REPORT.md"
            if isr_path.is_file():
                isr_txt = isr_path.read_text(encoding="utf-8")
                isr_rows = re.findall(
                    r"^\|\s*`(\d+)`\s*\|\s*`(IB2-\d{2})`\s*\|\s*`(CL-IDEA-\d{4})`\s*\|\s*\*\*(.+?)\*\*\s*\|\s*([^|]+?)\s*\|[^|]+\|[^|]+\|\s*`(\d+)`\s*\|",
                    isr_txt,
                    flags=re.M,
                )
                check_unique_10(
                    "IDEA-SELECTION-REPORT.md",
                    [r[1] for r in isr_rows],
                    [r[2] for r in isr_rows],
                    [int(r[0]) for r in isr_rows],
                )
                for r_rank, bid, cid, r_title, r_chars, r_score in isr_rows:
                    if blind_to_idea.get(bid) != cid:
                        err_map.append(f"IDEA-SELECTION-REPORT.md sai mapping {bid}->{cid} (SSOT={blind_to_idea.get(bid)})")
                        continue
                    exp_card = cards_by_id[cid]
                    exp_chars = ", ".join(char_map.get(x, x) for x in exp_card["character_ids"])
                    if r_title.strip() != exp_card["title"]:
                        err_map.append(f"IDEA-SELECTION-REPORT.md sai title {cid}: {r_title.strip()!r} != {exp_card['title']!r}")
                    if r_chars.strip() != exp_chars:
                        err_map.append(f"IDEA-SELECTION-REPORT.md sai nhân vật {cid}: {r_chars.strip()!r} != {exp_chars!r}")
                    if int(r_score) != score_by_idea.get(cid):
                        err_map.append(f"IDEA-SELECTION-REPORT.md sai điểm {cid}: {r_score} != {score_by_idea.get(cid)}")
                    if int(r_rank) != rank_by_idea.get(cid):
                        err_map.append(f"IDEA-SELECTION-REPORT.md sai ranking {cid}: {r_rank} != {rank_by_idea.get(cid)}")

            # 5) Kiểm tra 17-reviews/P3/CREATIVE-QUALITY-REVIEW.md (đủ & duy nhất 10/10 blind_id -> idea_id -> title -> score)
            cqr_path = self.root / "17-reviews/P3/CREATIVE-QUALITY-REVIEW.md"
            if cqr_path.is_file():
                cqr_txt = cqr_path.read_text(encoding="utf-8")
                cqr_rows = re.findall(
                    r"^\|\s*`(IB2-\d{2})`\s*\|\s*`(CL-IDEA-\d{4})`\s*\|\s*([^|]+?)\s*\|(?:[^|]+\|){10}\s*(?:\*\*)?`(\d+)`(?:\*\*)?\s*\|",
                    cqr_txt,
                    flags=re.M,
                )
                check_unique_10("CREATIVE-QUALITY-REVIEW.md", [r[0] for r in cqr_rows], [r[1] for r in cqr_rows])
                for bid, cid, raw_title, r_score in cqr_rows:
                    clean_title = re.sub(r"\s*\(`v[\d.]+`\)", "", raw_title.replace("**", "")).strip()
                    if blind_to_idea.get(bid) != cid:
                        err_map.append(f"CREATIVE-QUALITY-REVIEW.md sai mapping {bid}->{cid}")
                        continue
                    if clean_title != cards_by_id[cid]["title"]:
                        err_map.append(f"CREATIVE-QUALITY-REVIEW.md sai title {cid}: {clean_title!r} != {cards_by_id[cid]['title']!r}")
                    if int(r_score) != score_by_idea.get(cid):
                        err_map.append(f"CREATIVE-QUALITY-REVIEW.md sai điểm {cid}: {r_score} != {score_by_idea.get(cid)}")

            # 6) Kiểm tra 17-reviews/P3/PRODUCTION-FEASIBILITY.md (đủ & duy nhất 10/10 rank, blind_id, idea_id, title, chars)
            pf_path = self.root / "17-reviews/P3/PRODUCTION-FEASIBILITY.md"
            if pf_path.is_file():
                pf_txt = pf_path.read_text(encoding="utf-8")
                pf_rows = re.findall(
                    r"^\|\s*`(\d+)`\s*\|\s*`(IB2-\d{2})`\s*\|\s*`(CL-IDEA-\d{4})`\s*\|\s*\*\*(.+?)\*\*\s*\|\s*([^|]+?)\s*\|",
                    pf_txt,
                    flags=re.M,
                )
                check_unique_10(
                    "PRODUCTION-FEASIBILITY.md",
                    [r[1] for r in pf_rows],
                    [r[2] for r in pf_rows],
                    [int(r[0]) for r in pf_rows],
                )
                for p_rank, bid, cid, p_title, p_chars in pf_rows:
                    if blind_to_idea.get(bid) != cid:
                        err_map.append(f"PRODUCTION-FEASIBILITY.md sai mapping {bid}->{cid}")
                        continue
                    exp_card = cards_by_id[cid]
                    exp_chars = ", ".join(char_map.get(x, x) for x in exp_card["character_ids"])
                    if p_title.strip() != exp_card["title"] or p_chars.strip() != exp_chars or int(p_rank) != rank_by_idea.get(cid):
                        err_map.append(f"PRODUCTION-FEASIBILITY.md sai title/chars/rank cho {cid}")

            # 7) Kiểm tra 17-reviews/P3.2/MAPPING-AUDIT.md (đủ & duy nhất 10/10 blind_id -> idea_id -> title -> chars -> score -> rank)
            ma_path = self.root / "17-reviews/P3.2/MAPPING-AUDIT.md"
            if ma_path.is_file():
                ma_txt = ma_path.read_text(encoding="utf-8")
                ma_rows = re.findall(
                    r"^\|\s*`(IB2-\d{2})`\s*\|\s*`(CL-IDEA-\d{4})`\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|[^|]+\|[^|]+\|\s*`(\d+)`\s*\|\s*`(\d+)`\s*\|",
                    ma_txt,
                    flags=re.M,
                )
                check_unique_10(
                    "MAPPING-AUDIT.md",
                    [r[0] for r in ma_rows],
                    [r[1] for r in ma_rows],
                    [int(r[5]) for r in ma_rows],
                )
                for bid, cid, m_title, m_chars, m_score, m_rank in ma_rows:
                    if blind_to_idea.get(bid) != cid:
                        err_map.append(f"MAPPING-AUDIT.md sai mapping {bid}->{cid}")
                        continue
                    exp_card = cards_by_id[cid]
                    exp_chars = ", ".join(char_map.get(x, x) for x in exp_card["character_ids"])
                    if m_title.strip() != exp_card["title"] or m_chars.strip() != exp_chars:
                        err_map.append(f"MAPPING-AUDIT.md sai title/chars cho {cid}")
                    if int(m_score) != score_by_idea.get(cid) or int(m_rank) != rank_by_idea.get(cid):
                        err_map.append(f"MAPPING-AUDIT.md sai score/rank cho {cid}")

            # 8) Kiểm tra FIX 05: 5 ứng viên Producer quan tâm đủ và KHÔNG tự phê duyệt
            prod_cfg = ssot.get("producer_interested_candidates") or {}
            exp_prod = ["CL-IDEA-0033", "CL-IDEA-0039", "CL-IDEA-0031", "CL-IDEA-0037", "CL-IDEA-0041"]
            if prod_cfg.get("idea_ids") != exp_prod:
                err_map.append(f"producer_interested_candidates sai danh sách: {prod_cfg.get('idea_ids')} != {exp_prod}")
            if prod_cfg.get("approved") is True and not prod_cfg.get("approval_evidence"):
                err_map.append("Không được tự đặt approved=true cho producer_interested_candidates khi thiếu approval_evidence")
            if str(prod_cfg.get("approval_status") or "").upper() in APPROVED_LIKE_STATUSES and not prod_cfg.get("approval_evidence"):
                err_map.append("Không được tự đặt approval_status=APPROVED/LOCKED cho producer_interested_candidates")
            for cid in exp_prod:
                ritem = reg_by_id.get(cid) or {}
                if ritem.get("producer_interest") is not True:
                    err_map.append(f"13-registry/ideas.yaml chưa gắn producer_interest=true cho {cid}")
                if str(ritem.get("status") or "").upper() in APPROVED_LIKE_STATUSES and not ritem.get("approval_evidence"):
                    err_map.append(f"13-registry/ideas.yaml tự duyệt {cid} khi thiếu approval_evidence")

        if err_map:
            self.record_phase("P3_10_SSOT_MAPPING_INTEGRITY", "FAIL", f"Lỗi SSOT Mapping / Producer Review: {err_map[:6]}")
        else:
            self.record_phase(
                "P3_10_SSOT_MAPPING_INTEGRITY",
                "PASS",
                "Khớp 100% SSOT trên 10/10 Blind Test V2 (blind_id/idea_id/title/characters/score/ranking), 60/60 registry và 5 ứng viên Producer quan tâm (chưa tự duyệt).",
            )

    def run_phase_validator(self) -> str:
        if self.active_phase == "P0":
            self.validate_phase_p0()
            return "PASS" if all(st == "PASS" for _, st, _ in self.phase_results) else "FAIL"
        if self.active_phase == "P1":
            self.validate_phase_p1()
            return "PASS" if all(st == "PASS" for _, st, _ in self.phase_results) else "FAIL"
        if self.active_phase == "P2":
            self.validate_phase_p2()
            return "PASS" if all(st == "PASS" for _, st, _ in self.phase_results) else "FAIL"
        if self.active_phase == "P3":
            self.validate_phase_p3()
            return "PASS" if all(st == "PASS" for _, st, _ in self.phase_results) else "FAIL"

        # Các Phase P2..P12 chưa có validator chuyên môn -> PHẢI báo rõ NOT_IMPLEMENTED, cấm báo PASS giả
        self.record_phase(
            f"PHASE_{self.active_phase}_VALIDATOR",
            "NOT_IMPLEMENTED",
            f"Validator chuyên môn cho Phase {self.active_phase} chưa được triển khai — không báo PASS giả cho nghiệp vụ chưa kiểm định.",
        )
        return "NOT_IMPLEMENTED"

    def run_all(self) -> tuple[bool, str]:
        self.preload_phase()
        self.check_required_directories()
        self.check_required_files()
        self.check_utf8()
        self.check_yaml()
        self.check_json_and_manifest()
        self.check_registry_ids()
        self.check_character_identity_and_mapping()
        self.check_internal_links()
        self.check_project_status_general()
        self.check_invalid_approval_states()
        self.check_references_and_security()
        self.check_exclusions()

        general_ok = all(st == "PASS" for _, st, _ in self.general_results)
        phase_status = self.run_phase_validator()
        return general_ok, phase_status


def main() -> int:
    parser = argparse.ArgumentParser(description="Kiểm tra toàn vẹn phase-aware cho workspace CLSA.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Đường dẫn thư mục gốc cu-luon-story-audio-studio/",
    )
    parser.add_argument(
        "--phase",
        choices=ALL_PHASES,
        default=None,
        help="Chỉ định Phase kiểm tra (mặc định đọc current_phase từ PROJECT_STATUS.yaml).",
    )
    parser.add_argument(
        "--skip-manifest",
        action="store_true",
        help="Bỏ qua kiểm tra FILE-MANIFEST.json của Phase hiện tại (dùng trước khi sinh manifest).",
    )
    parser.add_argument(
        "--require-phase-validator",
        action="store_true",
        help="Trả về exit code 3 nếu Phase mục tiêu chưa có validator chuyên môn (NOT_IMPLEMENTED).",
    )
    args = parser.parse_args()

    validator = Validator(args.root, phase_override=args.phase, skip_manifest=args.skip_manifest)
    general_ok, phase_status = validator.run_all()

    print("=== CLSA WORKSPACE VALIDATION REPORT (PHASE-AWARE) ===")
    print(f"Workspace : {validator.root.name}")
    print(f"Phase     : {validator.active_phase}")
    print(f"Mode      : {'PRE-MANIFEST' if args.skip_manifest else 'FULL'}")
    print("--- [A] GENERAL CHECKS ---")
    gen_pass = sum(1 for _, st, _ in validator.general_results if st == "PASS")
    for name, st, detail in validator.general_results:
        print(f"[{st}] {name}: {detail}")

    print(f"--- [B] PHASE-SPECIFIC CHECKS ({validator.active_phase}) ---")
    for name, st, detail in validator.phase_results:
        print(f"[{st}] {name}: {detail}")

    print("-" * 60)
    print(f"GENERAL   : {gen_pass}/{len(validator.general_results)} checks PASSED -> {'PASS' if general_ok else 'FAIL'}")
    print(f"PHASE({validator.active_phase}) : {phase_status}")

    if not general_ok or phase_status == "FAIL":
        print("OVERALL   : EXIT 1 (FAIL)")
        return 1
    if phase_status == "NOT_IMPLEMENTED" and args.require_phase_validator:
        print("OVERALL   : EXIT 3 (PHASE_VALIDATOR_NOT_IMPLEMENTED)")
        return 3
    if phase_status == "NOT_IMPLEMENTED":
        print("OVERALL   : EXIT 0 (GENERAL_PASS / PHASE_VALIDATOR_NOT_IMPLEMENTED)")
        return 0
    print("OVERALL   : EXIT 0 (PASS)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
