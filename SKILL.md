---
name: tidyfactor-brain
description: "Cognitive OS, 4-Tier Memory Governance & Sovereign Workspace Switcher for Antigravity IDE with Native Stdio MCP Server v2.2.0. Manages 4-Tier Knowledge Taxonomy (Global, Tech, Project, Session), Workspace Context Switching, Multimodal KIs via Project Astra, Contextual Firewalls ([Dev Mode] vs [Marketing Mode]), Zero-Latency Recall via Gemini Context Caching, NotebookLM Audio Overviews, and 9 Production MCP Tools over Stdio JSON-RPC 2.0. Trigger on commands 'brief', 'context', 'switch', 'hygiene', 'learn', 'firewall', 'recall', 'govern', 'mcp', 'audit', 'prune', 'extract', or requests to switch projects, manage KIs, prevent context bleed, or manage MCP servers."
---

# TidyFactor Brain

A cognitive command dispatcher. This file does not perform operations directly — it routes user intents to the appropriate command, which loads the precise workflow, memory models, and automation tools.

---

## 🧭 Cognitive Command Dispatch Matrix

| User Intent / Query | Command File | Loads Workflow & Memory | Automation Tool |
| :--- | :--- | :--- | :--- |
| **"Switch project" / "Change workspace" / "سياق المشروع" / "الانتقال بين المشاريع"** | `references/commands/context.md` | `memory/cognitive-architecture.md`<br>+ `memory/contextual-firewalls.md` | MCP Tool `switch_project_context`<br>Prompt `context` |
| **"Storage hygiene" / "Audit disk" / "Clean brain" / "تنظيف الذاكرة"** | `references/commands/hygiene.md` | `workflows/hygiene-and-cache.md`<br>+ `memory/storage-policies.md` | `python scripts/hygiene.py`<br>MCP Tool `audit_storage_hygiene` |
| **"Extract KI" / "Learn rule" / "Visual KI" / "استخراج عنصر معرفة"** | `references/commands/learn.md` | `workflows/learn-multimodal-ki.md`<br>+ `memory/multimodal-ki-anatomy.md` | `python scripts/extract_ki.py`<br>MCP Tool `extract_knowledge_item` |
| **"Switch mode" / "Dev mode" / "Marketing mode" / "عزل المجالات"** | `references/commands/firewall.md` | `workflows/firewall-domain-isolation.md`<br>+ `memory/contextual-firewalls.md` | MCP Tool `check_contextual_firewall`<br>Contextual Firewall Matrix |
| **"Recall decision" / "Search transcript" / "استرجاع قرار قديم"** | `references/commands/recall.md` | `workflows/recall-and-predictive-rag.md`<br>+ `memory/predictive-rag-caching.md` | `python scripts/recall_transcript.py`<br>MCP Tool `recall_transcripts` |
| **"Refactor KIs" / "Audio overview" / "Compare IDEs" / "حوكمة المعرفة"** | `references/commands/govern.md` | `workflows/govern-and-audio-overview.md`<br>+ `memory/comparative-matrix.md`<br>+ `memory/cognitive-architecture.md` | `python scripts/generate_audio_overview.py`<br>MCP Tool `generate_audio_overview` |
| **"MCP server" / "Start MCP" / "Test MCP" / "خادم MCP" / "إدارة MCP"** | `references/workflows/mcp-test-scenarios.md` | `memory/mcp-governance-architecture.md` | `python scripts/mcp_server.py`<br>`python scripts/test_mcp_scenarios.py` |

---

## 🏛️ Non-Negotiable Cognitive Invariants

1. **Separation of Long-Term Storage vs Working Context**: Global Brain transcripts reside on disk (`~/.gemini/antigravity-ide/brain/`). Never inject raw JSONL files into the active context window. Use on-demand extraction (`recall`) to distill facts into atomic tokens.
2. **4-Tier Knowledge Taxonomy**: Memory is organized into 4 disciplined tiers (`global/`, `tech/`, `projects/<id>/`, `session/`) with explicit negative boundaries to prevent cross-project context bleed.
3. **Strict Domain Isolation**: Maintain impenetrable contextual firewalls between Software Engineering (`[Dev Mode]`), Digital Marketing (`[Marketing Mode]`), and Server Administration (`[DevOps Mode]`). Marketing frameworks (AIDA, PAS, SOSTAC) must NEVER bleed into code comments or technical documentation.
4. **Safety-Gated Storage Hygiene**: Pruning operations must always support `--dry-run`, adhere to retention windows (default 7 days), and strictly protect system-critical directories (`bin/`, `builtin/`, `mcp/`, `knowledge/`).
5. **Progressive Disclosure**: Load only the specific command, workflow, and memory file required for the immediate task. Never flood the context window with the entire skill codebase.
6. **Dual Discovery & Active Context Synthesis**: Build working context by fusing proactive workspace exploration (reading `BRAND-GUIDELINES.md`, `.tidyfactor/*`, project configs, open files) with disciplined interactive elicitation (structured A/B/C/D choices). Never dump unsolicited robot persona preambles or theoretical monologues into the context.
