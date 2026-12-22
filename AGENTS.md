# 🧠 TidyFactor Brain — Agent Operational Protocol

This document governs the operational rules and behavioral constraints for any AI Agent executing or managing **TidyFactor Brain** inside Antigravity IDE.

---

## 🏛️ Core Cognitive Directives

1. **Zero-Pollution Rule (Context Protection)**:
   - Never inject full raw transcript files (`.jsonl`) into the active context window.
   - Always run `scripts/recall_transcript.py` or use structured query filters to extract atomic facts.

2. **Atomic KI Invariant**:
   - When converting session insights into Knowledge Items (KIs), always adhere to the schema:
     `ID`, `Domain`, `Scope`, `Trigger Context`, `Rule`, and `Negative Constraint`.
   - Never write open-ended narrative prose without negative constraints.

3. **Strict Domain Segregation (Firewall Enforcement)**:
   - `[Dev Mode]` -> Apply engineering, architecture, MariaDB, PHP, Next.js, and server rules. Discard all marketing copy styles.
   - `[Marketing Mode]` -> Apply SOSTAC, PAS, AIDA, conversion tracking, and campaign funnels. Discard code syntax and server configuration details.

4. **Storage Hygiene Safety Gates**:
   - Pruning scripts must never execute without dry-run preview unless `--force` is explicitly provided.
   - Never delete items inside `bin/`, `builtin/`, `mcp/`, or `knowledge/`.
