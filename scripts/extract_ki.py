#!/usr/bin/env python3
"""
TidyFactor Brain — Multimodal KI Extractor & Schema Validator
Generates, formats, and validates Atomic Knowledge Items (KIs).
"""
import os
import sys
import re
import argparse
from datetime import datetime
from pathlib import Path

# Ensure UTF-8 output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _utils import get_knowledge_root, log_info, log_success, log_warning, log_error

KI_TEMPLATE = """---
id: {ki_id}
domain: {domain}
scope: {scope}
modality: {modality}
created_at: {created_at}
last_verified: {created_at}
---

# {title}

## Trigger Context
{trigger_context}

## Rule
{rule}

## Negative Constraint (CRITICAL)
{negative_constraint}
"""

def validate_ki_content(content: str) -> tuple[bool, list[str]]:
    errors = []
    
    # Check frontmatter
    if not content.startswith("---"):
        errors.append("Missing YAML frontmatter opening '---'")
    
    required_frontmatter = ["id:", "domain:", "scope:"]
    for rf in required_frontmatter:
        if rf not in content:
            errors.append(f"Missing required frontmatter field '{rf}'")

    # Check required headings
    required_sections = ["## Trigger Context", "## Rule", "## Negative Constraint"]
    for rs in required_sections:
        if rs not in content:
            errors.append(f"Missing required section heading '{rs}'")

    # Validate Negative Constraint is not empty
    nc_match = re.search(r"## Negative Constraint.*?\n(.*?)(?=\n#|\Z)", content, re.DOTALL)
    if not nc_match or not nc_match.group(1).strip():
        errors.append("Negative Constraint section cannot be empty. Must state explicit suppression conditions.")

    return len(errors) == 0, errors

def create_ki(ki_id: str, domain: str, scope: str, title: str, trigger: str, rule: str, negative: str, modality: str = "text", out_dir: Path = None) -> Path:
    if not ki_id.startswith("KI-") and not ki_id.startswith("Visual-KI-") and not ki_id.startswith("Audio-KI-"):
        ki_id = f"KI-{ki_id}"

    created_at = datetime.now().strftime("%Y-%m-%d")
    content = KI_TEMPLATE.format(
        ki_id=ki_id,
        domain=domain,
        scope=scope,
        modality=modality,
        created_at=created_at,
        title=title,
        trigger_context=trigger,
        rule=rule,
        negative_constraint=negative
    )

    is_valid, errors = validate_ki_content(content)
    if not is_valid:
        raise ValueError(f"KI Validation failed: {', '.join(errors)}")

    if out_dir is None:
        root = get_knowledge_root()
        out_dir = root / scope / domain.lower()
    
    out_dir.mkdir(parents=True, exist_ok=True)
    target_file = out_dir / f"{ki_id}.md"
    target_file.write_text(content, encoding="utf-8")
    return target_file

def main():
    parser = argparse.ArgumentParser(description="Multimodal Knowledge Item (KI) Extractor & Validator")
    parser.add_argument("--id", required=True, help="Unique identifier (e.g. KI-Postgres-Buffer-Tuning)")
    parser.add_argument("--domain", default="Development", choices=["Development", "Marketing", "Design", "DevOps", "Database", "Strategy"], help="Domain discipline")
    parser.add_argument("--scope", default="tech", choices=["global", "tech", "project"], help="Knowledge scope")
    parser.add_argument("--modality", default="text", choices=["text", "visual", "audio"], help="Modality type")
    parser.add_argument("--title", default="Untitled Rule", help="Human-readable title")
    parser.add_argument("--trigger", default="Active development in matching stack", help="Trigger context")
    parser.add_argument("--rule", default="- Apply canonical standards.", help="Rule directives")
    parser.add_argument("--negative", default="- Do not apply outside target stack.", help="Negative constraint")
    parser.add_argument("--file", help="Validate an existing KI markdown file")
    args = parser.parse_args()

    if args.file:
        path = Path(args.file)
        if not path.exists():
            log_error(f"File not found: {path}")
            sys.exit(1)
        valid, errs = validate_ki_content(path.read_text(encoding="utf-8"))
        if valid:
            log_success(f"[SUCCESS] KI File '{path.name}' is 100% compliant!")
            sys.exit(0)
        else:
            log_error(f"[ERROR] Validation failed for '{path.name}':\n  " + "\n  ".join(errs))
            sys.exit(1)

    try:
        created_path = create_ki(
            ki_id=args.id,
            domain=args.domain,
            scope=args.scope,
            title=args.title,
            trigger=args.trigger,
            rule=args.rule,
            negative=args.negative,
            modality=args.modality
        )
        log_success(f"[SUCCESS] Successfully generated and verified KI: {created_path}")
    except Exception as e:
        log_error(f"Failed to create KI: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
