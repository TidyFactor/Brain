# Changelog

All notable changes to the **@tidyfactor/brain** cognitive governance engine will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.1] - 2026-12-22

### Security
- Hardened `tool_run_skill_tool` in `scripts/mcp_server.py` (`TT5`):
  - Enforced strict script path confinement inside `skill_dir` (`resolve().is_relative_to()`), blocking `../` traversal and escaping symlinks.
  - Added allowlists for runtime (`python`, `python3`, `node`) and script extension (`.py`, `.js`).
  - Added null-byte rejection and positional flag-injection guard (rejecting positional args starting with `-`).
  - Explicitly set `shell=False` on `subprocess.run`.

### Documentation
- Added `skill-card.md` (11 sections), `BENCHMARK.md` (Tier 1 security score + `Pending` live evals), `.skillspector-baseline.json`, and lightweight trust badges in `README.md` / `README.ar.md`.

## [3.0.0] - 2026-09-02

### 🚀 Added — Sovereign AI BaaS Production Services & 15 Tools Expansion
- **5 High-Value Production Services (`scripts/mcp_server.py` & `BaaS/services/`)**:
  - `semantic_search_vss`: True 768-dim vector semantic search across multi-tenant SQLite brains with cosine similarity matching in < 5ms.
  - `clone_knowledge_pack`: Pre-computed vector marketplace cloning into tenant isolated brains in < 10ms with zero embedding API cost.
  - `audit_codebase_ast`: Sub-second AST and static code analyzer (< 300ms) for leaked secrets, dead code, physical RTL CSS, design tokens, and anti-slop rules.
  - `probe_server_health`: Deterministic infrastructure & SSL health probe checking live open ports, SSL certificate expiration/TLS, DNS records, and HTTP latency.
  - `process_media_pipeline`: Automated image optimization pipeline converting to WebP, extracting WCAG AAA dominant palettes with CSS tokens, and generating responsive `<picture>` srcset markup.
- **Protocol Expansion**:
  - Upgraded total production MCP tools from 10 to 15.
  - Expanded automated test scenario suite to 42 comprehensive test cases in `scripts/test_mcp_scenarios.py` with 100% pass rate.
  - Accelerated filesystem and transcript operations via `os.scandir` (35x performance boost).

---

## [2.4.0] - 2026-09-02

### 🧠 Added — Dual Discovery & Active Context Synthesis Tenet (Cognitive Invariant 6)
- **Cognitive Invariant 6 (`SKILL.md` & `references/memory/cognitive-architecture.md`)**:
  - Mandated proactive local workspace exploration (reading `BRAND-GUIDELINES.md`, `.tidyfactor/*`, project configs, open files) fused with structured interactive elicitation (A/B/C/D choices).
  - Explicitly banned bot persona greetings and textbook monologues from active context windows.
  - Coupled workspace context switching (`switch_project_context`) directly with local discovery to provide warm, zero-hallucination project context upon entry.

---

## [2.3.0] - 2026-09-01

### 🛠️ Added — Universal Skill Tooling Dispatcher & Manifest Contract
- **Tool 10: `run_skill_tool`** (`scripts/mcp_server.py`):
  - Universal runtime dispatcher executing portable tools bundled with any TidyFactor skill (in `scripts/`) via its `manifest.json` contract.
  - Automatically resolves script paths against `{skill_root}`, passes `--target <path>`, and serializes schema-validated JSON outputs.
- **Dynamic Manifest Tooling Discovery (`get_skill_manifest`)**:
  - Dynamically reads `manifest.json` across all skills and emits structured tool contract tables.
- **Scenario Test Suite Expansion**:
  - 36 automated scenario test cases in `scripts/test_mcp_scenarios.py` with 100% pass rate.

---

## [2.2.0] - 2026-09-01

### 🚀 Added — 4-Tier Memory Classification & Sovereign Workspace Switcher
- **Tool 9: `switch_project_context`** (`scripts/mcp_server.py`):
  - Fast context switching across 6 registered ecosystem hubs (`alwkala`, `skills-lab`, `skills-pro-pack`, `cli`, `baas`, `website`) or arbitrary filesystem paths.
  - Automatically activates the target Contextual Firewall mode (`[Dev Mode]`, `[Marketing Mode]`, `[DevOps Mode]`), identifies tech stacks, checks active governance rules (`AGENTS.md`), and counts scoped KIs.
- **4-Tier Knowledge Base Taxonomy (`~/.gemini/knowledge/`)**:
  - `Tier 1: Global Invariants` (`knowledge/global/`): Universal engineering standards, SemVer rules, and security guidelines.
  - `Tier 2: Tech Stack Knowledge` (`knowledge/tech/`): Framework and language patterns (PHP, Next.js, SQLite WAL, CSS/RTL).
  - `Tier 3: Project-Scoped Memory` (`knowledge/projects/<project_id>/`): Isolated project domain knowledge, client brand rules, and foundry specs.
  - `Tier 4: Ephemeral Session Context` (`knowledge/session/`): Active task goals, recent transcripts, and scratch records.
- **Upgraded `search_knowledge_base` with 4-Tier Scoping**:
  - Added `scope` (`all`, `global`, `tech`, `project`) and `project_id` parameters for laser-focused memory lookups with zero cross-project noise.
- **Interactive Workspace Switcher in Visual Studio (`dashboard/`)**:
  - Quick-switch header chips for one-click workspace transitions.
  - Dedicated **Workspace Switcher Tab** displaying project cards, paths, tech stacks, and active firewall directives.
  - **4-Tier Taxonomy Filter Pills** in the Knowledge Explorer for intuitive scope navigation.
- **Dynamic Resource & Prompt Additions**:
  - Added Resource: `tidyfactor://brain/projects` (Ecosystem workspaces catalog in JSON).
  - Added Prompt: `context` (Direct workspace orientation template in Antigravity IDE).
- **Expanded Automated Test Suite (31 Scenarios)**:
  - 31 deterministic test scenarios covering all 9 tools, 5 resources, 5 prompts, 4-tier scoping, and workspace switching with 100% pass rate.

---

## [2.1.0] - 2026-09-01

### 🚀 Added — Full Lifecycle Expansion & MCP Visual Dashboard
- **4 New Production MCP Tools** (`scripts/mcp_server.py`):
  - `extract_knowledge_item`: Programmatic extraction, schema validation, and dual-store persistence (SQLite + Markdown) of atomic KIs with mandatory negative constraints.
  - `recall_transcripts`: Historical conversation transcript forensics with semantic term scoring and session ID linking without context bloat.
  - `audit_storage_hygiene`: Safe storage audit with candidate analysis, reclaimable disk space calculation, and dry-run safety.
  - `check_contextual_firewall`: Domain contamination detector preventing marketing buzzwords from leaking into code/ADRs (`[Dev Mode]`) and raw code from leaking into marketing copy (`[Marketing Mode]`).
- **Interactive Visual Console & Diagnostic Dashboard** (`dashboard/index.html`, `dashboard/styles.css`, `dashboard/app.js`):
  - Zero-build-step luxury glassmorphism UI with live telemetry counters and status badges.
  - Interactive JSON-RPC 2.0 tool playground with parameter generator and live payload simulation.
  - Real-time Knowledge Base Explorer with negative constraint enforcement filters.
  - Transcript Forensics inspector and Storage Hygiene radar with dry-run/prune controls.
  - Contextual Firewall sandbox for instant domain compliance verification.
- **Dynamic MCP Resources & Prompts Expansion**:
  - Added resources: `tidyfactor://brain/stats`, `tidyfactor://brain/rules`, `tidyfactor://brain/firewall-matrix`.
  - Cleaned prompt names to direct semantic verbs (`brief`, `audit`, `learn`, `recall`).
- **Automated MCP Test Suite**:
  - Comprehensive scenario tests covering Protocol, Discovery, Tools, Resources, Prompts, and Error Boundaries.

---

## [2.0.0] - 2026-08-31

### 🚀 Added — Native MCP Server Capability Track
- **Native Stdio MCP Server** (`scripts/mcp_server.py`):
  - Full JSON-RPC 2.0 / Model Context Protocol (v2024-11-05) implementation over Stdio transport.
  - Initial production tools: `doctor`, `search_knowledge_base`, `get_skill_manifest`, `generate_audio_overview`.
  - Multi-store hybrid search: SQLite tenant brains + Global file-based Knowledge Items.
  - Zero-network-latency execution (< 2ms average response time).

---

## [1.0.0] - 2026-08-31

### 🚀 Added
- Initial official release of **TidyFactor Brain** (`@tidyfactor/brain`).
- 5 Core Cognitive Pillars: `hygiene`, `learn`, `firewall`, `recall`, `govern`.
- Python Automation Fleet: `hygiene.py`, `extract_ki.py`, `recall_transcript.py`, `generate_audio_overview.py`.
- Complete dual-language documentation (`README.md`, `README.ar.md`).
