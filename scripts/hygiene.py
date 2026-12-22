#!/usr/bin/env python3
"""
TidyFactor Brain — Storage Hygiene & Safe Pruning Tool
Audits and safely cleans browser recordings, old conversation states, and temporary brain folders.
"""
import os
import sys
import shutil
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# Ensure UTF-8 output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

# Add script dir to sys.path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _utils import get_antigravity_root, format_bytes, log_info, log_success, log_warning, log_error

PROTECTED_DIRS = {"bin", "builtin", "mcp", "knowledge"}

def audit_storage(root_path: Path, days: int = 7) -> dict:
    cutoff_time = datetime.now() - timedelta(days=days)
    report = {
        "browser_recordings": {"count": 0, "size": 0, "candidates": []},
        "conversations": {"count": 0, "size": 0, "candidates": []},
        "brain": {"count": 0, "size": 0, "candidates": []},
        "implicit": {"count": 0, "size": 0, "candidates": []},
        "total_size": 0,
        "reclaimable_size": 0,
    }

    if not root_path.exists():
        return report

    # 1. Audit browser_recordings
    rec_path = root_path / "browser_recordings"
    if rec_path.exists():
        for item in rec_path.iterdir():
            if item.is_dir():
                folder_size = sum(f.stat().st_size for f in item.rglob('*') if f.is_file())
                report["browser_recordings"]["count"] += 1
                report["browser_recordings"]["size"] += folder_size
                report["browser_recordings"]["candidates"].append((item, folder_size))

    # 2. Audit conversations
    convs_path = root_path / "conversations"
    if convs_path.exists():
        for item in convs_path.iterdir():
            if item.is_file():
                size = item.stat().st_size
                report["conversations"]["count"] += 1
                report["conversations"]["size"] += size
                mtime = datetime.fromtimestamp(item.stat().st_mtime)
                if mtime < cutoff_time:
                    report["conversations"]["candidates"].append((item, size))

    # 3. Audit brain
    brain_path = root_path / "brain"
    if brain_path.exists():
        for item in brain_path.iterdir():
            if item.is_dir() and item.name not in PROTECTED_DIRS:
                folder_size = sum(f.stat().st_size for f in item.rglob('*') if f.is_file())
                report["brain"]["count"] += 1
                report["brain"]["size"] += folder_size
                mtime = datetime.fromtimestamp(item.stat().st_mtime)
                if mtime < cutoff_time or item.name == "tempmediaStorage":
                    report["brain"]["candidates"].append((item, folder_size))

    report["total_size"] = (
        report["browser_recordings"]["size"] +
        report["conversations"]["size"] +
        report["brain"]["size"]
    )
    report["reclaimable_size"] = (
        sum(s for _, s in report["browser_recordings"]["candidates"]) +
        sum(s for _, s in report["conversations"]["candidates"]) +
        sum(s for _, s in report["brain"]["candidates"])
    )
    return report

def prune_storage(root_path: Path, days: int = 7, force: bool = False) -> None:
    report = audit_storage(root_path, days)
    
    print("=" * 60)
    print(f"ANTIGRAVITY STORAGE HYGIENE AUDIT (Retention: {days} Days)")
    print("=" * 60)
    print(f"Total Storage Scanned : {format_bytes(report['total_size'])}")
    print(f"Reclaimable Space     : {format_bytes(report['reclaimable_size'])}")
    print("-" * 60)
    print(f"Browser Recordings   : {len(report['browser_recordings']['candidates'])} dirs ({format_bytes(sum(s for _, s in report['browser_recordings']['candidates']))})")
    print(f"Old Conversations    : {len(report['conversations']['candidates'])} files ({format_bytes(sum(s for _, s in report['conversations']['candidates']))})")
    print(f"Old Brain Sessions   : {len(report['brain']['candidates'])} folders ({format_bytes(sum(s for _, s in report['brain']['candidates']))})")
    print("=" * 60)

    if not force:
        log_info("DRY-RUN MODE: No files were deleted. Run with --force to execute cleanup.")
        return

    log_info("Executing safe pruning...")
    deleted_bytes = 0
    
    for item, size in report["browser_recordings"]["candidates"]:
        try:
            shutil.rmtree(item)
            deleted_bytes += size
        except Exception as e:
            log_warning(f"Could not delete {item.name}: {e}")

    for item, size in report["conversations"]["candidates"]:
        try:
            item.unlink()
            deleted_bytes += size
        except Exception as e:
            log_warning(f"Could not delete {item.name}: {e}")

    for item, size in report["brain"]["candidates"]:
        try:
            shutil.rmtree(item)
            deleted_bytes += size
        except Exception as e:
            log_warning(f"Could not delete {item.name}: {e}")

    log_success(f"Storage hygiene completed! Successfully freed {format_bytes(deleted_bytes)}.")

def main():
    parser = argparse.ArgumentParser(description="Antigravity IDE Storage Hygiene & Pruning Tool")
    parser.add_argument("--days", type=int, default=7, help="Retention period in days (default: 7)")
    parser.add_argument("--dry-run", action="store_true", help="Simulate audit without deleting files")
    parser.add_argument("--force", action="store_true", help="Execute actual deletion")
    args = parser.parse_args()

    root_path = get_antigravity_root()
    force_mode = args.force and not args.dry_run
    prune_storage(root_path, days=args.days, force=force_mode)

if __name__ == "__main__":
    main()
