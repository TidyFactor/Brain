#!/usr/bin/env python3
"""
TidyFactor Brain — Automated Skill Test Runner
Validates frontmatter, commands, workflows, memory, and python tools.
"""
import os
import sys
import subprocess
from pathlib import Path

# Ensure UTF-8 output on Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).parent.resolve()
SKILL_ROOT = SCRIPT_DIR.parent.resolve()

def run_test(name: str, fn) -> bool:
    try:
        fn()
        print(f"  [PASSED] {name}")
        return True
    except Exception as e:
        print(f"  [FAILED] {name}: {e}")
        return False

def test_frontmatter():
    skill_md = SKILL_ROOT / "SKILL.md"
    assert skill_md.exists(), "SKILL.md not found"
    content = skill_md.read_text(encoding="utf-8")
    assert content.startswith("---"), "SKILL.md missing frontmatter"
    
    # Description length check
    desc_start = content.find("description:")
    assert desc_start != -1, "description field missing"
    end_frontmatter = content.find("---", 3)
    desc_text = content[desc_start:end_frontmatter]
    assert len(desc_text) >= 100, f"Description too short ({len(desc_text)} chars)"
    assert len(desc_text) <= 1024, f"Description exceeds 1024 chars ({len(desc_text)} chars)"

def test_commands_and_workflows():
    cmds = list((SKILL_ROOT / "references" / "commands").glob("*.md"))
    wfs = list((SKILL_ROOT / "references" / "workflows").glob("*.md"))
    mems = list((SKILL_ROOT / "references" / "memory").glob("*.md"))
    
    assert len(cmds) >= 5, f"Expected at least 5 command files, found {len(cmds)}"
    assert len(wfs) >= 5, f"Expected at least 5 workflow files, found {len(wfs)}"
    assert len(mems) >= 5, f"Expected at least 5 memory files, found {len(mems)}"

def test_hygiene_tool():
    cmd = [sys.executable, str(SCRIPT_DIR / "hygiene.py"), "--dry-run"]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    assert res.returncode == 0, f"hygiene.py failed: {res.stderr}"

def test_extract_ki_tool():
    test_ki_id = "KI-Test-Validation-Rule"
    cmd = [
        sys.executable, str(SCRIPT_DIR / "extract_ki.py"),
        "--id", test_ki_id,
        "--domain", "Development",
        "--scope", "tech",
        "--title", "Test Automation Rule",
        "--trigger", "Running CI automated test suite",
        "--rule", "- Ensure all assertions pass.",
        "--negative", "- Do not run on production directly."
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    assert res.returncode == 0, f"extract_ki.py failed: {res.stderr}"

def test_audio_overview_tool():
    test_out = SKILL_ROOT / "test_audio.md"
    cmd = [
        sys.executable, str(SCRIPT_DIR / "generate_audio_overview.py"),
        "--topic", "Automated Test Suite Execution",
        "--output", str(test_out)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    assert res.returncode == 0, f"generate_audio_overview.py failed: {res.stderr}"
    
    if test_out.exists():
        test_out.unlink()

def main():
    print("=" * 65)
    print("TIDYFACTOR BRAIN — AUTOMATED SKILL TEST SUITE")
    print("=" * 65)
    
    tests = [
        ("SKILL.md Frontmatter & Description Length", test_frontmatter),
        ("Reference Commands, Workflows & Memory Parity", test_commands_and_workflows),
        ("Storage Hygiene Tool Execution (--dry-run)", test_hygiene_tool),
        ("Multimodal KI Extractor & Validator Execution", test_extract_ki_tool),
        ("NotebookLM Audio Script Generator Execution", test_audio_overview_tool),
    ]

    passed = 0
    for name, fn in tests:
        if run_test(name, fn):
            passed += 1

    print("=" * 65)
    if passed == len(tests):
        print(f"ALL {passed}/{len(tests)} TESTS PASSED WITH 100% SUCCESS!")
        sys.exit(0)
    else:
        print(f"{len(tests) - passed} TESTS FAILED")
        sys.exit(1)

if __name__ == "__main__":
    main()
