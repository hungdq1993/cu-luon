#!/usr/bin/env python3
"""
Bộ kiểm thử hồi quy bắt buộc (T01–T12) cho phase-aware validation, phase guard
và atomic manifest/package builder (tự thích ứng với current_phase hiện hành).

Tuyệt đối chạy trên bản sao tạm trong tempfile.TemporaryDirectory() —
KHÔNG BAO GIỜ thay đổi trạng thái hoặc file của dự án thật.

Chạy:
    python3 16-tools/test_validation_regression.py
    python3 16-tools/test_validation_regression.py --root /path/to/cu-luon-story-audio-studio
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("[ERROR] Thiếu PyYAML. Cài đặt bằng: pip3 install -r 16-tools/requirements.txt", file=sys.stderr)
    sys.exit(2)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copy_workspace(src: Path, dst_parent: Path) -> Path:
    dst = dst_parent / src.name
    shutil.copytree(
        src,
        dst,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store", "*.zip"),
    )
    return dst


def run_tool(root: Path, script_rel: str, extra_args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(root / script_rel), "--root", str(root), *extra_args],
        capture_output=True,
        text=True,
    )


def load_yaml(path: Path) -> dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def dump_yaml(path: Path, data: dict[str, Any]) -> None:
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


def load_builder_module(ws_root: Path):
    builder_path = ws_root / "16-tools/build_review_package.py"
    prev_dont_write = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("clsa_build_review_package", builder_path)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Không load được {builder_path}")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        sys.dont_write_bytecode = prev_dont_write


def run_regression_suite(src_root: Path) -> list[tuple[str, str, bool, str]]:
    results: list[tuple[str, str, bool, str]] = []
    status_orig = load_yaml(src_root / "PROJECT_STATUS.yaml")
    cur_phase = str(status_orig.get("current_phase") or "P1")
    cur_idx = int(cur_phase[1:])
    next_phase = f"P{cur_idx + 1}"
    cur_ver = str((status_orig.get("review_package") or {}).get("version") or "v1.0")
    cur_manifest_rel = f"17-reviews/{cur_phase}/FILE-MANIFEST.json"
    next_manifest_rel = f"17-reviews/{next_phase}/FILE-MANIFEST.json"

    # T01: Phase hiện hành hợp lệ phải PASS
    with tempfile.TemporaryDirectory(prefix="clsa-t01-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", cur_phase])
        ok = (
            p.returncode == 0
            and "GENERAL   : 12/12 checks PASSED -> PASS" in p.stdout
            and f"PHASE({cur_phase}) : PASS" in p.stdout
        )
        results.append(("T01", f"{cur_phase} hợp lệ phải PASS", ok, f"exit={p.returncode}; phase={cur_phase} PASS"))

    # T02: Manifest khai báo next_phase nằm trong cur_phase phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t02-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        m_path = ws / cur_manifest_rel
        m_data = json.loads(m_path.read_text(encoding="utf-8"))
        m_data["phase"] = next_phase
        m_path.write_text(json.dumps(m_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", cur_phase])
        ok = p.returncode != 0 and "[FAIL] 05_JSON_AND_MANIFEST" in p.stdout
        results.append(("T02", f"Manifest khai báo {next_phase} nằm trong {cur_phase} phải FAIL", ok, f"exit={p.returncode}; caught by 05_JSON_AND_MANIFEST"))

    # T03: Tạo manifest thử nghiệm độc lập next_phase không được sửa manifest các phase trước (và cấm dùng build ZIP)
    with tempfile.TemporaryDirectory(prefix="clsa-t03-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        cur_m = ws / cur_manifest_rel
        p0_m = ws / "17-reviews/P0/FILE-MANIFEST.json"
        sha_cur_before = sha256_file(cur_m)
        sha_p0_before = sha256_file(p0_m) if p0_m.is_file() else None

        p = run_tool(
            ws,
            "16-tools/build_review_package.py",
            ["--phase", next_phase, "--version", "v1.0", "--manifest-only", "--isolated-manifest-test"],
        )
        p_abuse = run_tool(
            ws,
            "16-tools/build_review_package.py",
            ["--phase", next_phase, "--version", "v1.0", "--isolated-manifest-test"],
        )
        next_m = ws / next_manifest_rel
        cur_unchanged = sha256_file(cur_m) == sha_cur_before
        p0_unchanged = (sha256_file(p0_m) == sha_p0_before) if sha_p0_before else True
        ok = (
            p.returncode == 0
            and p_abuse.returncode != 0
            and next_m.is_file()
            and cur_unchanged
            and p0_unchanged
            and json.loads(next_m.read_text(encoding="utf-8")).get("phase") == next_phase
        )
        results.append((
            "T03",
            f"Tạo manifest {next_phase} không được sửa manifest phase trước",
            ok,
            f"manifest_exit={p.returncode}; zip_abuse_exit={p_abuse.returncode}; prior_manifests_unchanged={cur_unchanged and p0_unchanged}",
        ))

    # T04: Chuyển next_phase khi cur_phase chưa APPROVED phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t04-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        st_path = ws / "PROJECT_STATUS.yaml"
        st = load_yaml(st_path)
        st["current_phase"] = next_phase
        st["phases"][next_phase]["status"] = "IN_PROGRESS"
        st["review_package"] = {
            "phase": next_phase,
            "version": "v1.0",
            "archive_name": f"CLSA-{next_phase}-REVIEW-v1.0.zip",
            "review_dir": f"17-reviews/{next_phase}",
        }
        dump_yaml(st_path, st)
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] 09_PROJECT_STATUS_GENERAL" in p.stdout
        results.append(("T04", f"Chuyển {next_phase} khi {cur_phase} chưa APPROVED phải FAIL", ok, f"exit={p.returncode}; caught by 09_PROJECT_STATUS_GENERAL"))

    # T05: Mô phỏng cur_phase APPROVED hợp lệ + next_phase IN_PROGRESS vượt qua kiểm tra chung & báo NOT_IMPLEMENTED cho next_phase
    with tempfile.TemporaryDirectory(prefix="clsa-t05-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        st_path = ws / "PROJECT_STATUS.yaml"
        st = load_yaml(st_path)
        st["phases"][cur_phase]["status"] = "APPROVED"
        st["phases"][cur_phase]["approval_evidence"] = "SIMULATED-EP-APPROVAL-TEST-ONLY"
        st["current_phase"] = next_phase
        st["phases"][next_phase]["status"] = "IN_PROGRESS"
        st["review_package"] = {
            "phase": next_phase,
            "version": "v1.0",
            "archive_name": f"CLSA-{next_phase}-REVIEW-v1.0.zip",
            "review_dir": f"17-reviews/{next_phase}",
        }
        dump_yaml(st_path, st)
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--skip-manifest"])
        ok = (
            p.returncode == 0
            and "[PASS] 09_PROJECT_STATUS_GENERAL" in p.stdout
            and f"[NOT_IMPLEMENTED] PHASE_{next_phase}_VALIDATOR" in p.stdout
            and f"PHASE({next_phase}) : NOT_IMPLEMENTED" in p.stdout
        )
        results.append(("T05", f"{cur_phase} APPROVED hợp lệ + {next_phase} IN_PROGRESS pass chung & báo NOT_IMPLEMENTED cho {next_phase}", ok, f"exit={p.returncode}; general PASS + PHASE({next_phase})=NOT_IMPLEMENTED"))

    # T06: APPROVED thiếu approval_evidence phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t06-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        st_path = ws / "PROJECT_STATUS.yaml"
        st = load_yaml(st_path)
        st["phases"][cur_phase]["status"] = "APPROVED"
        st["phases"][cur_phase]["approval_evidence"] = None
        dump_yaml(st_path, st)
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--skip-manifest"])
        ok = (
            p.returncode != 0
            and "[FAIL] 09_PROJECT_STATUS_GENERAL" in p.stdout
            and "[FAIL] 10_APPROVAL_STATES" in p.stdout
        )
        results.append(("T06", "APPROVED thiếu approval_evidence phải FAIL", ok, f"exit={p.returncode}; caught by 09_PROJECT_STATUS_GENERAL & 10_APPROVAL_STATES"))

    # T07: Package name không khớp phase phải FAIL (cả validator lẫn package builder)
    with tempfile.TemporaryDirectory(prefix="clsa-t07-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        st_path = ws / "PROJECT_STATUS.yaml"
        st = load_yaml(st_path)
        st["review_package"]["archive_name"] = f"CLSA-{next_phase}-REVIEW-v1.0.zip"
        dump_yaml(st_path, st)
        p_val = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", cur_phase, "--skip-manifest"])
        p_bld = run_tool(
            ws,
            "16-tools/build_review_package.py",
            ["--phase", cur_phase, "--version", cur_ver, "--package-name", f"CLSA-{next_phase}-REVIEW-{cur_ver}.zip", "--manifest-only"],
        )
        ok = (
            p_val.returncode != 0
            and "[FAIL] 09_PROJECT_STATUS_GENERAL" in p_val.stdout
            and p_bld.returncode != 0
        )
        results.append(("T07", "Package name không khớp phase phải FAIL", ok, f"validator_exit={p_val.returncode}; builder_exit={p_bld.returncode}"))

    # T08: cur_phase WAITING_APPROVAL, next_phase NOT_STARTED -> build ZIP chính thức next_phase phải FAIL (kể cả --force)
    with tempfile.TemporaryDirectory(prefix="clsa-t08-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        cur_m = ws / cur_manifest_rel
        sha_before = sha256_file(cur_m)
        next_zip = ws.parent / f"CLSA-{next_phase}-REVIEW-v1.0.zip"

        p_no_force = run_tool(ws, "16-tools/build_review_package.py", ["--phase", next_phase, "--version", "v1.0"])
        p_force = run_tool(ws, "16-tools/build_review_package.py", ["--phase", next_phase, "--version", "v1.0", "--force"])
        combined_out = p_no_force.stdout + p_no_force.stderr + p_force.stdout + p_force.stderr
        ok = (
            p_no_force.returncode != 0
            and p_force.returncode != 0
            and not next_zip.exists()
            and not (ws / next_manifest_rel).exists()
            and "REVIEW PACKAGE READY" not in combined_out
            and sha256_file(cur_m) == sha_before
        )
        results.append((
            "T08",
            f"{cur_phase} WAITING_APPROVAL, {next_phase} NOT_STARTED -> build ZIP {next_phase} phải FAIL (kể cả --force)",
            ok,
            f"exit={p_no_force.returncode}; force_exit={p_force.returncode}; next_zip_exists={next_zip.exists()}; manifest_unchanged={sha256_file(cur_m) == sha_before}",
        ))

    # T09: Build sai version phải FAIL và SHA-256 manifest gốc không thay đổi
    with tempfile.TemporaryDirectory(prefix="clsa-t09-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        cur_m = ws / cur_manifest_rel
        sha_before = sha256_file(cur_m)
        bad_zip = ws.parent / f"CLSA-{cur_phase}-REVIEW-v9.9.zip"

        p = run_tool(ws, "16-tools/build_review_package.py", ["--phase", cur_phase, "--version", "v9.9"])
        sha_after = sha256_file(cur_m)
        ok = (
            p.returncode != 0
            and not bad_zip.exists()
            and "REVIEW PACKAGE READY" not in (p.stdout + p.stderr)
            and sha_before == sha_after
        )
        results.append((
            "T09",
            "Build sai version phải FAIL và SHA-256 manifest gốc không thay đổi",
            ok,
            f"exit={p.returncode}; bad_zip_exists={bad_zip.exists()}; manifest_sha_unchanged={sha_before == sha_after}",
        ))

    # T10: Build trùng ZIP không có --force phải FAIL và không thay đổi manifest, ZIP hiện tại
    with tempfile.TemporaryDirectory(prefix="clsa-t10-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        cur_m = ws / cur_manifest_rel
        existing_zip = ws.parent / f"CLSA-{cur_phase}-REVIEW-{cur_ver}.zip"
        existing_zip.write_bytes(b"PREEXISTING-RELEASE-ARCHIVE-SENTINEL")

        manifest_sha_before = sha256_file(cur_m)
        zip_sha_before = sha256_file(existing_zip)

        p = run_tool(ws, "16-tools/build_review_package.py", ["--phase", cur_phase, "--version", cur_ver])
        ok = (
            p.returncode != 0
            and "REVIEW PACKAGE READY" not in (p.stdout + p.stderr)
            and sha256_file(cur_m) == manifest_sha_before
            and sha256_file(existing_zip) == zip_sha_before
        )
        results.append((
            "T10",
            "Build trùng ZIP không có --force phải FAIL và không thay đổi manifest, ZIP hiện tại",
            ok,
            f"exit={p.returncode}; manifest_unchanged={sha256_file(cur_m) == manifest_sha_before}; zip_unchanged={sha256_file(existing_zip) == zip_sha_before}",
        ))

    # T11: Mô phỏng lỗi validation trong staging -> workspace gốc phải giữ nguyên và vẫn PASS
    with tempfile.TemporaryDirectory(prefix="clsa-t11-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        cur_m = ws / cur_manifest_rel
        status_file = ws / "PROJECT_STATUS.yaml"
        target_zip = ws.parent / f"CLSA-{cur_phase}-REVIEW-{cur_ver}.zip"

        manifest_sha_before = sha256_file(cur_m)
        status_sha_before = sha256_file(status_file)

        builder_mod = load_builder_module(ws)

        def corrupt_staging(staging_root: Path) -> None:
            readme = staging_root / "README.md"
            readme.write_text(
                readme.read_text(encoding="utf-8") + "\n[Broken Staging Link](nonexistent-file-for-t11.md)\n",
                encoding="utf-8",
            )

        rc, out = builder_mod.run_atomic_package_build(
            root=ws,
            phase=cur_phase,
            version=cur_ver,
            staging_mutator=corrupt_staging,
        )
        p_after = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", cur_phase])
        ok = (
            rc != 0
            and "REVIEW PACKAGE READY" not in out
            and not target_zip.exists()
            and sha256_file(cur_m) == manifest_sha_before
            and sha256_file(status_file) == status_sha_before
            and p_after.returncode == 0
        )
        results.append((
            "T11",
            "Mô phỏng lỗi validation trong staging -> workspace gốc giữ nguyên và vẫn PASS",
            ok,
            f"build_rc={rc}; zip_leftover={target_zip.exists()}; orig_manifest_unchanged={sha256_file(cur_m) == manifest_sha_before}; orig_ws_val_exit={p_after.returncode}",
        ))

    # T12: Build đúng phase/version phải thành công, giải nén sạch và validation PASS
    with tempfile.TemporaryDirectory(prefix="clsa-t12-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        target_zip = ws.parent / f"CLSA-{cur_phase}-REVIEW-{cur_ver}.zip"
        p = run_tool(ws, "16-tools/build_review_package.py", ["--phase", cur_phase, "--version", cur_ver])

        ext_ok = False
        nested_count = -1
        if p.returncode == 0 and target_zip.is_file():
            with zipfile.ZipFile(target_zip, "r") as zf:
                nested_count = sum(1 for n in zf.namelist() if n.lower().endswith(".zip"))
            with tempfile.TemporaryDirectory(prefix="clsa-t12-ext-") as ext_tmp:
                with zipfile.ZipFile(target_zip, "r") as zf:
                    zf.extractall(ext_tmp)
                ext_ws = Path(ext_tmp) / ws.name
                p_ext = run_tool(ext_ws, "16-tools/validate_workspace.py", ["--phase", cur_phase])
                ext_ok = p_ext.returncode == 0 and "OVERALL   : EXIT 0 (PASS)" in p_ext.stdout

        ok = (
            p.returncode == 0
            and "=== REVIEW PACKAGE READY ===" in p.stdout
            and target_zip.is_file()
            and nested_count == 0
            and ext_ok
        )
        results.append((
            "T12",
            "Build đúng phase/version phải thành công, giải nén sạch và validation PASS",
            ok,
            f"build_exit={p.returncode}; nested_zips={nested_count}; extracted_val_pass={ext_ok}",
        ))

    # T13 (Negative — FIX 01): Sai mapping blind_id/title trong IDEA-SELECTION-REPORT.md phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t13-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        isr = ws / "17-reviews/P3/IDEA-SELECTION-REPORT.md"
        txt = isr.read_text(encoding="utf-8")
        isr.write_text(txt.replace("`IB2-05`", "`IB2-99`", 1), encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_10_SSOT_MAPPING_INTEGRITY" in p.stdout
        results.append((
            "T13",
            "[Negative] Sai mapping blind_id trong IDEA-SELECTION-REPORT.md phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_10={'[FAIL] P3_10_SSOT_MAPPING_INTEGRITY' in p.stdout}",
        ))

    # T14 (Negative — FIX 04): Báo cáo TARGETED_TESTS_RESULTS.md giả lặp T01 41 lần phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t14-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        tt = ws / "03-story-engine/originality/TARGETED_TESTS_RESULTS.md"
        fake_lines = ["# FAKE REPORT", "- **Tổng kết:** **`41/41` PASS**", "| Mã | A | B | C | D | Trạng thái | E |", "| :-: | :-: | :-: | :-: | :-: | :-: | :-: |"]
        fake_lines.extend(["| `T01` | fake | fake | fake | fake | **PASS** | fake |" for _ in range(41)])
        tt.write_text("\n".join(fake_lines) + "\n", encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS" in p.stdout
        results.append((
            "T14",
            "[Negative] Báo cáo Markdown lặp T01 41 lần (thiếu T02–T41) phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_05={'[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS' in p.stdout}",
        ))

    # T15 (Negative — FIX 04): Test thật trong story_engine_checks.py FAIL dù Markdown vẫn ghi PASS -> validator phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t15-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        sec_path = ws / "16-tools/story_engine_checks.py"
        sec_txt = sec_path.read_text(encoding="utf-8")
        sec_path.write_text(sec_txt.replace("st1 == \"ALLOW\" and", "False and", 1), encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS" in p.stdout
        results.append((
            "T15",
            "[Negative] Test thật FAIL dù Markdown cũ vẫn ghi PASS -> validator phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_05={'[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS' in p.stdout}",
        ))

    # T16 (Negative — FIX 02): Phá whitelist External Originality (trả low_risk=True cho SOURCE_ACCESS_LIMITED) -> story_engine_checks phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t16-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        sec_path = ws / "16-tools/story_engine_checks.py"
        sec_txt = sec_path.read_text(encoding="utf-8")
        inject = (
            '    if mode == "SOURCE_ACCESS_LIMITED":\n'
            '        return {"risk_level": "REVIEWED_DIFFERENT", "status": "CONTENT_REVIEWED", "can_claim_low_risk": True, "can_confirm_plot_different": True, "requires_human_review": False}\n'
            '    if mode in CONSERVATIVE_EVIDENCE_MODES or mode not in VALID_CONTENT_REVIEW_MODES:'
        )
        sec_path.write_text(
            sec_txt.replace("    if mode in CONSERVATIVE_EVIDENCE_MODES or mode not in VALID_CONTENT_REVIEW_MODES:", inject, 1),
            encoding="utf-8",
        )
        p = run_tool(ws, "16-tools/story_engine_checks.py", [])
        ok = p.returncode != 0 and "[FAIL] T25" in p.stdout
        results.append((
            "T16",
            "[Negative] Phá whitelist External Originality (SOURCE_ACCESS_LIMITED) phải FAIL",
            ok,
            f"exit={p.returncode}; caught_T25={'[FAIL] T25' in p.stdout}",
        ))

    # T17 (Negative — FIX 05): Tự đặt approved=true cho ứng viên Producer quan tâm thiếu approval_evidence phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t17-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        ssot_p = ws / "03-story-engine/ideas/P3_SELECTION_SSOT.yaml"
        ssot_d = load_yaml(ssot_p)
        ssot_d["producer_interested_candidates"]["approved"] = True
        dump_yaml(ssot_p, ssot_d)
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_10_SSOT_MAPPING_INTEGRITY" in p.stdout
        results.append((
            "T17",
            "[Negative] Tự phê duyệt producer_interested_candidates thiếu bằng chứng phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_10={'[FAIL] P3_10_SSOT_MAPPING_INTEGRITY' in p.stdout}",
        ))

    # T18 (Negative — P3.2.1 FIX 02): Sửa sai cột actual của T01 trong EXECUTABLE-TEST-RESULTS.md (vẫn đủ T01-T36 & PASS) phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t18-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        et = ws / "17-reviews/P3.2/EXECUTABLE-TEST-RESULTS.md"
        txt = et.read_text(encoding="utf-8")
        et.write_text(txt.replace("ALLOW ['LEVEL_1_SAME_TOPIC_ALLOWED']", "ALLOW ['TAMPERED_ACTUAL']", 1), encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS" in p.stdout
        results.append((
            "T18",
            "[Negative] Sửa sai cột actual trong EXECUTABLE-TEST-RESULTS.md (vẫn giữ PASS) phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_05={'[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS' in p.stdout}",
        ))

    # T19 (Negative — P3.2.1 FIX 02): Sửa sai số WATCH_NEAR_SIMILAR trong REAL-DATA-ORIGINALITY-REPORT.md phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t19-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        rd = ws / "17-reviews/P3.2/REAL-DATA-ORIGINALITY-REPORT.md"
        txt = rd.read_text(encoding="utf-8")
        rd.write_text(txt.replace("(`WATCH_NEAR_SIMILAR`) | `23`", "(`WATCH_NEAR_SIMILAR`) | `99`", 1), encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS" in p.stdout
        results.append((
            "T19",
            "[Negative] Sửa sai số liệu trong REAL-DATA-ORIGINALITY-REPORT.md phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_05={'[FAIL] P3_05_TARGETED_STORY_ENGINE_TESTS' in p.stdout}",
        ))

    # T20 (Negative — P3.2.1 FIX 02): Lặp dòng IB2-05 thay cho IB2-06 trong IDEA-SELECTION-REPORT.md (vẫn đủ 10 dòng hợp lệ riêng lẻ) phải FAIL
    with tempfile.TemporaryDirectory(prefix="clsa-t20-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        isr = ws / "17-reviews/P3/IDEA-SELECTION-REPORT.md"
        lines = isr.read_text(encoding="utf-8").splitlines()
        row_ib2_05 = next(ln for ln in lines if "| `IB2-05` |" in ln)
        new_lines = [row_ib2_05 if "| `IB2-06` |" in ln else ln for ln in lines]
        isr.write_text("\n".join(new_lines) + "\n", encoding="utf-8")
        p = run_tool(ws, "16-tools/validate_workspace.py", ["--phase", "P3", "--skip-manifest"])
        ok = p.returncode != 0 and "[FAIL] P3_10_SSOT_MAPPING_INTEGRITY" in p.stdout
        results.append((
            "T20",
            "[Negative] Lặp dòng IB2-05 thay cho IB2-06 trong IDEA-SELECTION-REPORT.md phải FAIL",
            ok,
            f"exit={p.returncode}; caught_by_P3_10={'[FAIL] P3_10_SSOT_MAPPING_INTEGRITY' in p.stdout}",
        ))

    # T21 (Negative — P3.2.1 FIX 01): Tiêm lại lỗ hổng cho phép hit R3 thiếu comparison_verdict trả REVIEWED_DIFFERENT -> story_engine_checks phải FAIL ở T33
    with tempfile.TemporaryDirectory(prefix="clsa-t21-") as tmp:
        ws = copy_workspace(src_root, Path(tmp))
        sec_path = ws / "16-tools/story_engine_checks.py"
        sec_txt = sec_path.read_text(encoding="utf-8")
        inject = (
            '    if hit.get("relevance") == "R3" and hit.get("content_reviewed") is True and "comparison_verdict" not in hit:\n'
            '        return "DIFFERENT", "INJECTED_FALSE_POSITIVE"\n'
            '    for field in REQUIRED_COMPARISON_FIELDS:'
        )
        sec_path.write_text(
            sec_txt.replace("    for field in REQUIRED_COMPARISON_FIELDS:", inject, 1),
            encoding="utf-8",
        )
        p = run_tool(ws, "16-tools/story_engine_checks.py", [])
        ok = p.returncode != 0 and "[FAIL] T33" in p.stdout
        results.append((
            "T21",
            "[Negative] Tiêm lỗ hổng thiếu comparison_verdict trả DIFFERENT phải FAIL ở T33",
            ok,
            f"exit={p.returncode}; caught_T33={'[FAIL] T33' in p.stdout}",
        ))

    return results


def main() -> int:
    parser = argparse.ArgumentParser(description="Chạy 21 regression & negative tests (T01–T21) trên bản sao tạm.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()

    src_root = args.root.resolve()
    results = run_regression_suite(src_root)

    print("=== CLSA REGRESSION TEST SUITE (ISOLATED TEMP COPIES) ===")
    print(f"Source Workspace: {src_root.name}")
    print("-" * 74)
    passed = 0
    for tid, desc, ok, detail in results:
        tag = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print(f"[{tag}] {tid}: {desc} | {detail}")
    print("-" * 74)
    print(f"SUMMARY: {passed}/{len(results)} regression tests PASSED -> {'EXIT 0 (PASS)' if passed == len(results) else 'EXIT 1 (FAIL)'}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
