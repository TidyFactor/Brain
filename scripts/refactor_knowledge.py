#!/usr/bin/env python3
"""
TidyFactor Brain — Knowledge Base Refactoring & Staleness Audit Tool
Audits, deduplicates, and validates the health of Knowledge Items (KIs).
"""
import os
import sys
import re
import argparse
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _utils import get_knowledge_root, log_info, log_success, log_warning, log_error

def audit_knowledge_base(root: Path) -> dict:
    results = {
        "total_kis": 0,
        "stale_kis": [],
        "missing_negative_constraints": [],
        "scopes": {"global": 0, "tech": 0, "project": 0, "marketing": 0}
    }
    
    if not root.exists():
        return results

    now = datetime.now()
    stale_cutoff = now - timedelta(days=180)

    for md_file in root.rglob("*.md"):
        if md_file.name in {"README.md", "SUMMARY.md"}:
            continue

        results["total_kis"] += 1
        content = md_file.read_text(encoding="utf-8", errors="ignore")

        # Check scope
        for sc in results["scopes"]:
            if f"/{sc}/" in md_file.as_posix() or f"\\{sc}\\" in md_file.as_posix():
                results["scopes"][sc] += 1

        # Check date / staleness
        date_match = re.search(r"last_verified:\s*([0-9]{4}-[0-9]{2}-[0-9]{2})", content)
        if date_match:
            try:
                verified_date = datetime.strptime(date_match.group(1), "%Y-%m-%d")
                if verified_date < stale_cutoff:
                    results["stale_kis"].append((md_file, (now - verified_date).days))
            except Exception:
                pass
        else:
            results["stale_kis"].append((md_file, 999))

        # Check negative constraint
        if "## Negative Constraint" not in content or "Do not apply" not in content:
            results["missing_negative_constraints"].append(md_file)

    return results

def main():
    parser = argparse.ArgumentParser(description="Knowledge Base Refactor & Staleness Auditor")
    parser.add_argument("--audit", action="store_true", help="Perform comprehensive audit")
    parser.add_argument("--path", help="Custom knowledge root path")
    args = parser.parse_args()

    root = Path(args.path) if args.path else get_knowledge_root()
    log_info(f"Auditing Knowledge Base at: {root}...")
    report = audit_knowledge_base(root)

    print("\n" + "=" * 65)
    print("🧠 KNOWLEDGE BASE GOVERNANCE AUDIT REPORT")
    print("=" * 65)
    print(f"Total Knowledge Items (KIs) : {report['total_kis']}")
    print(f"Stale KIs (>180 Days)       : {len(report['stale_kis'])}")
    print(f"Missing Negative Constraints : {len(report['missing_negative_constraints'])}")
    print("-" * 65)
    print("Scope Distribution:")
    for sc, count in report["scopes"].items():
        print(f"  - {sc.capitalize():<12}: {count} KIs")
    print("=" * 65)

    if report["stale_kis"]:
        log_warning("Stale KIs detected requiring re-verification:")
        for ki, days in report["stale_kis"][:5]:
            print(f"  • {ki.name} ({days} days since last verification)")

    if report["missing_negative_constraints"]:
        log_warning("KIs missing strict negative constraints:")
        for ki in report["missing_negative_constraints"][:5]:
            print(f"  • {ki.name}")

    if not report["stale_kis"] and not report["missing_negative_constraints"]:
        log_success("All Knowledge Items satisfy 100% architectural compliance!")

if __name__ == "__main__":
    main()
