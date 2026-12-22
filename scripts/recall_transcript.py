#!/usr/bin/env python3
"""
TidyFactor Brain — Zero-Latency Transcript Recall & Forensics Tool
Searches past session transcripts on-demand to distill architectural decisions without context bloat.
"""
import os
import sys
import json
import re
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# Ensure UTF-8 output
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _utils import get_antigravity_root, log_info, log_success, log_warning, log_error

def search_transcripts(query: str, days: int = 14, limit: int = 5) -> list[dict]:
    root = get_antigravity_root() / "brain"
    cutoff = datetime.now() - timedelta(days=days)
    results = []
    
    if not root.exists():
        return results

    query_lower = query.lower()
    query_terms = [t for t in query_lower.split() if len(t) > 2]

    # Iterate session dirs
    for conv_dir in sorted(root.iterdir(), key=lambda d: d.stat().st_mtime, reverse=True):
        if not conv_dir.is_dir() or conv_dir.name in {"knowledge", "tempmediaStorage"}:
            continue

        mtime = datetime.fromtimestamp(conv_dir.stat().st_mtime)
        if mtime < cutoff:
            continue

        transcript_file = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
        if not transcript_file.exists():
            continue

        try:
            with open(transcript_file, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()

            for line_idx, line in enumerate(lines):
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                    content = obj.get("content", "") or ""
                    
                    # Match score
                    score = sum(1 for term in query_terms if term in content.lower())
                    if score >= max(1, len(query_terms) // 2):
                        results.append({
                            "conv_id": conv_dir.name,
                            "date": mtime.strftime("%Y-%m-%d %H:%M"),
                            "step_type": obj.get("type", "UNKNOWN"),
                            "snippet": content[:350].strip() + ("..." if len(content) > 350 else ""),
                            "score": score
                        })
                        if len(results) >= limit * 2:
                            break
                except Exception:
                    continue
        except Exception:
            continue

        if len(results) >= limit:
            break

    # Sort by score and recency
    results.sort(key=lambda r: (r["score"], r["date"]), reverse=True)
    return results[:limit]

def main():
    parser = argparse.ArgumentParser(description="Zero-Latency Session Transcript Recall Tool")
    parser.add_argument("--query", required=True, help="Search terms to query in historic transcripts")
    parser.add_argument("--days", type=int, default=14, help="Search history window in days (default: 14)")
    parser.add_argument("--limit", type=int, default=3, help="Max results to return (default: 3)")
    args = parser.parse_args()

    log_info(f"Searching transcripts for '{args.query}' in last {args.days} days...")
    hits = search_transcripts(args.query, days=args.days, limit=args.limit)

    if not hits:
        log_warning("No matching historical records found.")
        sys.exit(0)

    print("\n" + "=" * 70)
    print(f"HISTORICAL TRANSCRIPT RECALL RESULTS ({len(hits)} Matches)")
    print("=" * 70)
    for idx, hit in enumerate(hits, 1):
        print(f"\n[{idx}] Session: {hit['conv_id']} | Date: {hit['date']} | Type: {hit['step_type']}")
        print("-" * 70)
        print(f"{hit['snippet']}")
    print("=" * 70 + "\n")
    log_success("Transcript recall completed successfully.")

if __name__ == "__main__":
    main()
