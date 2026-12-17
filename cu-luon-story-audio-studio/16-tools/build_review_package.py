#!/usr/bin/env python3
"""
Công cụ phase-aware & atomic (9 bước) tạo 17-reviews/<phase>/FILE-MANIFEST.json,
đóng gói CLSA-<PHASE>-REVIEW-<VERSION>.zip và kiểm chứng giải nén sạch.

Luồng Atomic 9 bước (FIX 01 & FIX 02 — P0.2):
  1. Preflight validation (đọc PROJECT_STATUS.yaml, kiểm tra cú pháp phase/version/package_name).
  2. Kiểm tra nghiêm ngặt phase/version/approval prerequisites (--force KHÔNG BAO GIỜ bỏ qua bước này).
  3. Kiểm tra file đích trước khi tạo staging (từ chối ghi đè ZIP đã phát hành nếu thiếu --force).
  4. Tạo staging workspace tạm (không sửa workspace gốc).
  5. Sinh FILE-MANIFEST.json trong staging.
  6. Validate staging bằng 16-tools/validate_workspace.py.
  7. Build ZIP tạm trong thư mục tạm (kiểm tra 0 ZIP lồng nhau).
  8. Giải nén ZIP tạm sang thư mục độc lập và validate lại bằng validate_workspace.py.
  9. Chỉ commit nguyên tử (atomic replace) manifest & ZIP sau khi toàn bộ bước 1–8 thành công.

Chạy:
    python3 16-tools/build_review_package.py --manifest-only
    python3 16-tools/build_review_package.py
    python3 16-tools/build_review_package.py --phase P1 --version v1.0 --manifest-only --isolated-manifest-test
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any, Callable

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

EXCLUDED_NAMES = {".DS_Store", "Thumbs.db", ".env"}
EXCLUDED_DIR_PARTS = {"__pycache__", ".venv", "venv", ".git", ".pytest_cache", "logs", "tmp"}
EXCLUDED_SUFFIXES = {".zip", ".pyc", ".pyo", ".tmp", ".bak", ".log"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def should_include(rel_path: Path) -> bool:
    if any(part in EXCLUDED_DIR_PARTS for part in rel_path.parts):
        return False
    if rel_path.name in EXCLUDED_NAMES:
        return False
    if rel_path.name.startswith(".env.") and rel_path.name != ".env.example":
        return False
    if rel_path.suffix in EXCLUDED_SUFFIXES:
        return False
    return True


def collect_files(root: Path, exclude_rel: str | None = None) -> list[Path]:
    collected: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDED_DIR_PARTS)
        for fn in sorted(filenames):
            full = Path(dirpath) / fn
            rel = full.relative_to(root)
            if not should_include(rel):
                continue
            if exclude_rel and rel.as_posix() == exclude_rel:
                continue
            collected.append(full)
    return collected


def atomic_copy_file(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_dst = dst.parent / f".{dst.name}.commit.{os.getpid()}.tmp"
    try:
        shutil.copy2(src, tmp_dst)
        os.replace(tmp_dst, dst)
    except Exception:
        if tmp_dst.exists():
            tmp_dst.unlink(missing_ok=True)
        raise


def load_project_status(root: Path) -> tuple[dict[str, Any] | None, str | None]:
    status_path = root / "PROJECT_STATUS.yaml"
    if not status_path.is_file():
        return None, "Thiếu PROJECT_STATUS.yaml trong workspace."
    try:
        data = yaml.safe_load(status_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return None, f"Không thể parse PROJECT_STATUS.yaml: {exc}"
    if not isinstance(data, dict):
        return None, "PROJECT_STATUS.yaml phải có root dạng mapping."
    return data, None


def validate_package_naming(phase: str, version: str, package_name: str) -> str | None:
    if phase not in ALL_PHASES:
        return f"Phase không hợp lệ: {phase!r}"
    if not re.match(r"^v\d+\.\d+$", version):
        return f"Version không hợp lệ (kỳ vọng vX.Y): {version!r}"
    expected = f"CLSA-{phase}-REVIEW-{version}.zip"
    if package_name != expected:
        return f"Tên gói {package_name!r} không khớp phase/version (kỳ vọng {expected!r})"
    return None


def check_official_package_guards(
    status_data: dict[str, Any],
    requested_phase: str,
    requested_version: str,
    package_name: str,
) -> list[str]:
    """Bước 2: Kiểm tra nghiêm ngặt phase/version/approval; --force KHÔNG BAO GIỜ bỏ qua."""
    errors: list[str] = []
    cur_phase = status_data.get("current_phase")
    if cur_phase != requested_phase:
        errors.append(
            f"requested_phase ({requested_phase!r}) phải khớp current_phase ({cur_phase!r}) trong PROJECT_STATUS.yaml."
        )

    rp = status_data.get("review_package")
    if not isinstance(rp, dict):
        errors.append("Thiếu khối review_package trong PROJECT_STATUS.yaml.")
    else:
        if rp.get("phase") != requested_phase:
            errors.append(f"review_package.phase ({rp.get('phase')!r}) không khớp requested_phase ({requested_phase!r}).")
        if rp.get("version") != requested_version:
            errors.append(f"review_package.version ({rp.get('version')!r}) không khớp requested_version ({requested_version!r}).")
        if rp.get("archive_name") != package_name:
            errors.append(f"review_package.archive_name ({rp.get('archive_name')!r}) không khớp package_name ({package_name!r}).")
        expected_dir = f"17-reviews/{requested_phase}"
        if rp.get("review_dir") != expected_dir:
            errors.append(f"review_package.review_dir ({rp.get('review_dir')!r}) phải là {expected_dir!r}.")

    phases = status_data.get("phases")
    if not isinstance(phases, dict):
        errors.append("Thiếu khối phases trong PROJECT_STATUS.yaml.")
        return errors

    req_obj = phases.get(requested_phase)
    if not isinstance(req_obj, dict):
        errors.append(f"Thiếu khai báo Phase {requested_phase} trong PROJECT_STATUS.yaml.")
    else:
        req_status = req_obj.get("status")
        if req_status == "NOT_STARTED":
            errors.append(f"Không được đóng gói chính thức cho Phase {requested_phase} đang ở trạng thái NOT_STARTED.")
        elif req_status not in VALID_STATUSES:
            errors.append(f"Phase {requested_phase} có trạng thái không hợp lệ: {req_status!r}.")

    for prereq in PHASE_PREREQUISITES.get(requested_phase, []):
        pr_obj = phases.get(prereq)
        pr_st = pr_obj.get("status") if isinstance(pr_obj, dict) else None
        pr_ev = pr_obj.get("approval_evidence") if isinstance(pr_obj, dict) else None
        if pr_st not in APPROVED_LIKE_STATUSES or not pr_ev:
            errors.append(
                f"Không thỏa điều kiện phê duyệt tiên quyết: Phase {prereq} chưa APPROVED/LOCKED có approval_evidence (hiện: {pr_st!r})."
            )

    for pid, p_obj in phases.items():
        if isinstance(p_obj, dict):
            st = p_obj.get("status")
            if st in APPROVED_LIKE_STATUSES and not p_obj.get("approval_evidence"):
                errors.append(f"Phase {pid} ở trạng thái {st} nhưng thiếu approval_evidence.")

    return errors


def write_manifest_to_dir(target_root: Path, phase: str, package_name: str) -> Path:
    manifest_rel = f"17-reviews/{phase}/FILE-MANIFEST.json"
    files = collect_files(target_root, exclude_rel=manifest_rel)
    entries = [
        {
            "relative_path": f.relative_to(target_root).as_posix(),
            "size_bytes": f.stat().st_size,
            "sha256": sha256_file(f),
        }
        for f in files
    ]
    manifest = {
        "schema_version": "1.0",
        "package_name": package_name,
        "phase": phase,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "excluded_self": manifest_rel,
        "total_files": len(entries),
        "files": entries,
    }
    manifest_path = target_root / manifest_rel
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest_path


def run_atomic_package_build(
    root: Path,
    phase: str | None = None,
    version: str | None = None,
    package_name: str | None = None,
    manifest_only: bool = False,
    isolated_manifest_test: bool = False,
    force: bool = False,
    staging_mutator: Callable[[Path], None] | None = None,
) -> tuple[int, str]:
    """Thực thi trọn vẹn luồng atomic 9 bước. Trả về (exit_code, output_log)."""
    logs: list[str] = []
    root = root.resolve()

    # [Bước 1] Preflight validation (chỉ đọc)
    if isolated_manifest_test and not manifest_only:
        return 1, "[FAIL] --isolated-manifest-test chỉ được dùng kèm --manifest-only cho kiểm thử độc lập, cấm dùng để build ZIP chính thức."

    status_data, status_err = load_project_status(root)
    if status_err or status_data is None:
        return 1, f"[FAIL] Preflight thất bại: {status_err}"

    rp_defaults = status_data.get("review_package") if isinstance(status_data.get("review_package"), dict) else {}
    def_phase = str(status_data.get("current_phase") or "P0")
    def_ver = str(rp_defaults.get("version") or "v1.2")
    def_archive = str(rp_defaults.get("archive_name") or f"CLSA-{def_phase}-REVIEW-{def_ver}.zip")

    req_phase = phase or def_phase
    req_version = version or def_ver
    req_package = package_name or (f"CLSA-{req_phase}-REVIEW-{req_version}.zip" if (phase or version) else def_archive)

    naming_err = validate_package_naming(req_phase, req_version, req_package)
    if naming_err:
        return 1, f"[FAIL] Preflight naming thất bại: {naming_err}"

    # [Bước 2] Kiểm tra phase / version / approval prerequisites
    # (--force KHÔNG BAO GIỜ bỏ qua bước này; chỉ bỏ qua khi chạy --manifest-only --isolated-manifest-test cho T03)
    if not (manifest_only and isolated_manifest_test):
        guard_errors = check_official_package_guards(status_data, req_phase, req_version, req_package)
        if guard_errors:
            msg = "\n".join(f"[FAIL] Phase/Approval Guard: {e}" for e in guard_errors)
            return 1, msg

    # [Bước 3] Kiểm tra file đích trước khi tạo staging
    zip_path = root.parent / req_package
    if not manifest_only and zip_path.exists() and not force:
        return (
            1,
            f"[FAIL] File {zip_path.name} đã tồn tại — từ chối ghi đè phiên bản đã phát hành (không thay đổi manifest hay ZIP hiện tại).",
        )

    manifest_rel = f"17-reviews/{req_phase}/FILE-MANIFEST.json"

    # [Bước 4] Tạo staging workspace tạm (workspace gốc giữ nguyên chỉ đọc tới bước 9)
    with tempfile.TemporaryDirectory(prefix=f"clsa-{req_phase.lower()}-staging-") as staging_parent_str:
        staging_parent = Path(staging_parent_str)
        staging_root = staging_parent / root.name
        shutil.copytree(root, staging_root)

        # [Bước 5] Sinh manifest trong staging
        staging_manifest = write_manifest_to_dir(staging_root, req_phase, req_package)

        # Chế độ tạo manifest thử nghiệm độc lập (chỉ dùng cho T03 trong môi trường tạm)
        if manifest_only and isolated_manifest_test:
            atomic_copy_file(staging_manifest, root / manifest_rel)
            return 0, f"[OK] Đã tạo manifest thử nghiệm độc lập {manifest_rel} (phase={req_phase}, package={req_package})"

        if staging_mutator is not None:
            staging_mutator(staging_root)

        # [Bước 6] Validate staging
        staging_validator = staging_root / "16-tools/validate_workspace.py"
        val_proc = subprocess.run(
            [sys.executable, str(staging_validator), "--root", str(staging_root), "--phase", req_phase],
            capture_output=True,
            text=True,
        )
        if val_proc.returncode != 0:
            logs.append("[FAIL] Bước 6 (Validate staging) thất bại — hủy đóng gói, giữ nguyên workspace gốc.")
            if val_proc.stdout.strip():
                logs.append(val_proc.stdout.strip())
            if val_proc.stderr.strip():
                logs.append(val_proc.stderr.strip())
            return 1, "\n".join(logs)

        if manifest_only:
            atomic_copy_file(staging_manifest, root / manifest_rel)
            logs.append(f"[OK] Đã kiểm chứng staging và commit nguyên tử {manifest_rel} (phase={req_phase}, package={req_package})")
            return 0, "\n".join(logs)

        # [Bước 7] Build ZIP tạm trong thư mục tạm
        tmp_zip = staging_parent / f".{req_package}.tmp"
        files_to_zip = collect_files(staging_root, exclude_rel=None)
        with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
            for f in files_to_zip:
                arcname = f"{root.name}/{f.relative_to(staging_root).as_posix()}"
                zf.write(f, arcname=arcname)

        with zipfile.ZipFile(tmp_zip, "r") as zf:
            nested_zips = [n for n in zf.namelist() if n.lower().endswith(".zip")]
            if nested_zips:
                return 1, f"[FAIL] Bước 7 thất bại: phát hiện ZIP lồng nhau {nested_zips} — hủy đóng gói."

        # [Bước 8] Giải nén ZIP tạm và validate độc lập
        extract_dir = staging_parent / "extracted"
        extract_dir.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(tmp_zip, "r") as zf:
            zf.extractall(extract_dir)

        extracted_root = extract_dir / root.name
        ext_proc = subprocess.run(
            [sys.executable, str(extracted_root / "16-tools/validate_workspace.py"), "--root", str(extracted_root), "--phase", req_phase],
            capture_output=True,
            text=True,
        )
        if ext_proc.returncode != 0:
            logs.append("[FAIL] Bước 8 (Validate bản giải nén độc lập) thất bại — hủy đóng gói, không để lại ZIP lỗi.")
            if ext_proc.stdout.strip():
                logs.append(ext_proc.stdout.strip())
            if ext_proc.stderr.strip():
                logs.append(ext_proc.stderr.strip())
            return 1, "\n".join(logs)

        # [Bước 9] Chỉ commit kết quả sau khi toàn bộ Bước 1–8 thành công
        atomic_copy_file(staging_manifest, root / manifest_rel)
        atomic_copy_file(tmp_zip, zip_path)

        zip_sha = sha256_file(zip_path)
        logs.append("=== VERIFICATION ON EXTRACTED ZIP ===")
        logs.append(ext_proc.stdout.strip())
        logs.append("=== REVIEW PACKAGE READY ===")
        logs.append(f"Archive : {zip_path}")
        logs.append(f"Phase   : {req_phase}")
        logs.append(f"Version : {req_version}")
        logs.append(f"Files   : {len(files_to_zip)}")
        logs.append(f"Size    : {zip_path.stat().st_size} bytes")
        logs.append(f"SHA-256 : {zip_sha}")
        return 0, "\n".join(logs)


def main() -> int:
    parser = argparse.ArgumentParser(description="Tạo FILE-MANIFEST.json phase-aware và đóng gói review ZIP nguyên tử cho CLSA.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--phase", choices=ALL_PHASES, default=None, help="Phase mục tiêu (mặc định đọc current_phase).")
    parser.add_argument("--version", default=None, help="Phiên bản gói review vX.Y (mặc định đọc PROJECT_STATUS.yaml).")
    parser.add_argument("--package-name", default=None, help="Tên file ZIP (phải khớp CLSA-<PHASE>-REVIEW-<VERSION>.zip).")
    parser.add_argument("--manifest-only", action="store_true", help="Chỉ sinh và commit 17-reviews/<phase>/FILE-MANIFEST.json.")
    parser.add_argument(
        "--isolated-manifest-test",
        action="store_true",
        help="Chế độ tạo manifest thử nghiệm độc lập cho regression test (chỉ hợp lệ khi đi cùng --manifest-only).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Chỉ cho phép ghi đè file ZIP đích đã tồn tại; KHÔNG BAO GIỜ bỏ qua điều kiện phase/version/approval/validation.",
    )
    args = parser.parse_args()

    rc, output = run_atomic_package_build(
        root=args.root,
        phase=args.phase,
        version=args.version,
        package_name=args.package_name,
        manifest_only=args.manifest_only,
        isolated_manifest_test=args.isolated_manifest_test,
        force=args.force,
    )
    stream = sys.stdout if rc == 0 else sys.stderr
    print(output, file=stream)
    return rc


if __name__ == "__main__":
    sys.exit(main())
