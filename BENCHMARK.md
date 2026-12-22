# BENCHMARK — `tidyfactor-brain`

> **Single Source of Truth** for evaluation and security evidence. Unrun live evaluation dimensions are marked **`Pending`** — no estimated or fabricated numbers are published.

| Field | Value |
| :--- | :--- |
| **Skill Version** | `v3.0.1` |
| **Repository** | `https://github.com/TidyFactor/Brain` |
| **Scanner** | `SkillSpector v2.14.0` (`--no-llm`, clean copy excluding `dist/`) |
| **Measured Date** | `2026-12-22` |
| **Baseline Policy** | [`.skillspector-baseline.json`](.skillspector-baseline.json) (35/36 fleet false positives triaged; `TT5` mitigated in code + unit-tested) |

## Five Evaluation Dimensions (`baseline → with skill`)

| Dimension | Status | Evidence / Notes |
| :--- | :---: | :--- |
| **Security (Tier 1)** | `PASS (mitigated + baselined)` | Raw unique scan: `1 CRIT` (`TT5`), `4 HIGH`, `19 MED`, `1 LOW`. `TT5` hardened in `scripts/mcp_server.py:458–546` (`is_relative_to`, runtime/extension allowlist, null-byte & positional flag-injection guards, `shell=False`); **5/5 security unit tests passed**. Remaining doc/ZWNJ false positives triaged in `.skillspector-baseline.json`. |
| **Correctness (Tier 3)** | `Pending` | Live agent eval dataset (`evals/evals.json`) not yet executed. |
| **Discoverability (Tier 3)** | `Pending` | Positive + negative trigger (`anti-triggers`) evals pending. |
| **Effectiveness (Tier 3)** | `Pending` | Sandbox `baseline → with skill` run pending. |
| **Efficiency (Tier 3)** | `Pending` | Token delta measurement pending. |

## Related Artifacts
- [Skill Card](skill-card.md)
- [CHANGELOG](CHANGELOG.md)
- [Baseline Suppressions](.skillspector-baseline.json)
