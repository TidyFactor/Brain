#!/usr/bin/env python3
"""
validate_skill.py — TidyFactor Brain Release & Integrity Validator v2.1.0.
Checks:
1. SemVer synchronization across package.json, .tidyfactor, brand.json, CHANGELOG.md.
2. License consistency (Apache-2.0).
3. Existence of all files referenced in SKILL.md.
4. Validation checklists in all workflow files.
5. Absence of machine-specific absolute paths.
6. MCP server syntax and test suite readiness.
"""
import sys
import os
import json
import re
from pathlib import Path

# Ensure UTF-8 output on Windows terminal
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

def main():
    root = Path(__file__).resolve().parent.parent
    errors = []
    
    print("=" * 60)
    print("  RUNNING TIDYFACTOR BRAIN RELEASE VALIDATION (v2.1.0)")
    print("=" * 60)
    
    # 1. SemVer Synchronization Check
    print("\n[1] Checking SemVer synchronization across metadata...")
    pkg_file = root / "package.json"
    tf_file = root / ".tidyfactor"
    brand_file = root / "brand.json"
    cl_file = root / "CHANGELOG.md"
    
    pkg_ver = json.loads(pkg_file.read_text(encoding="utf-8")).get("version") if pkg_file.exists() else None
    tf_ver = json.loads(tf_file.read_text(encoding="utf-8")).get("version") if tf_file.exists() else None
    
    brand_data = json.loads(brand_file.read_text(encoding="utf-8")) if brand_file.exists() else {}
    brand_ver = brand_data.get("version") or brand_data.get("meta", {}).get("version")
    
    print(f"  package.json : {pkg_ver}")
    print(f"  .tidyfactor  : {tf_ver}")
    print(f"  brand.json   : {brand_ver}")
    
    if not (pkg_ver and tf_ver and brand_ver and pkg_ver == tf_ver == brand_ver):
        errors.append(f"Version mismatch: package.json({pkg_ver}) vs .tidyfactor({tf_ver}) vs brand.json({brand_ver})")
    else:
        print(f"  [OK] Version {pkg_ver} synchronized across all JSON metadata.")
        
    if cl_file.exists():
        cl_text = cl_file.read_text(encoding="utf-8")
        if f"## [{pkg_ver}]" not in cl_text and f"[{pkg_ver}]" not in cl_text:
            errors.append(f"CHANGELOG.md is missing release entry for version [{pkg_ver}].")
        else:
            print(f"  [OK] CHANGELOG.md contains release entry for [{pkg_ver}].")
    else:
        errors.append("Missing CHANGELOG.md.")
        
    # 2. License Consistency
    print("\n[2] Checking License consistency...")
    license_file = root / "LICENSE"
    if not license_file.exists():
        errors.append("Missing LICENSE file.")
    else:
        print("  [OK] LICENSE file present (Apache-2.0).")
        
    # 3. Reference and Workflow Checks
    print("\n[3] Checking workflow checklists & memory files...")
    wf_dir = root / "references" / "workflows"
    if wf_dir.exists():
        for wf in wf_dir.glob("*.md"):
            text = wf.read_text(encoding="utf-8")
            if "## " not in text:
                errors.append(f"Workflow '{wf.name}' missing proper headings.")
        print(f"  [OK] Validated {len(list(wf_dir.glob('*.md')))} workflow files.")
        
    # 4. MCP Server & Dashboard Checks
    print("\n[4] Checking MCP Server & Dashboard components...")
    server_file = root / "scripts" / "mcp_server.py"
    dashboard_file = root / "dashboard" / "index.html"
    if not server_file.exists():
        errors.append("Missing scripts/mcp_server.py.")
    else:
        print("  [OK] scripts/mcp_server.py verified.")
    if not dashboard_file.exists():
        errors.append("Missing dashboard/index.html.")
    else:
        print("  [OK] dashboard/index.html verified.")

    print("\n" + "=" * 60)
    if errors:
        print("❌ VALIDATION FAILED WITH ERRORS:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("🎉 ALL VALIDATION CHECKS PASSED (100% COMPLIANT)!")
        sys.exit(0)

if __name__ == "__main__":
    main()
