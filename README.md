<div align="center">

# 🧠 TidyFactor Brain (`@tidyfactor/brain`)

**Cognitive Operating System, 4-Tier Memory Taxonomy & Workspace Switcher v3.0.1 for Antigravity IDE**

[![npm version](https://img.shields.io/npm/v/@tidyfactor/brain.svg?style=flat-square&color=6366F1)](https://www.npmjs.com/package/@tidyfactor/brain)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-A855F7.svg?style=flat-square)](LICENSE)
[![Architecture: TidyFactor](https://img.shields.io/badge/Architecture-TidyFactor--Skill-EC4899.svg?style=flat-square)](https://tidyfactor.com)
[![Engine: Antigravity IDE](https://img.shields.io/badge/Engine-Antigravity--IDE-blue.svg?style=flat-square)](https://antigravity.google)
[![Protocol: MCP v2024-11-05](https://img.shields.io/badge/MCP-2024--11--05-00e599.svg?style=flat-square)](https://modelcontextprotocol.io)
[![Security: Tier 1](https://img.shields.io/badge/Trust-Card%20%26%20Benchmark-10b981.svg?style=flat-square)](BENCHMARK.md)

[ English ](README.md) • [ العربية ](README.ar.md) • [ فارسی ](README.fa.md) • [ Español ](README.es.md) • [ Português ](README.pt.md) • [ 简体中文 ](README.zh.md) • [ Deutsch ](README.de.md) • [ Français ](README.fr.md)

</div>

---

> ### ⚡ Manifesto: Sovereign Memory & Zero Context Drift
> Standard AI coding assistants suffer from two fatal extremes: either they **stuff multi-megabyte chat logs into every single prompt** (skyrocketing token costs and causing hallucinations), or they **operate in isolated silos**, forgetting critical decisions made in sister repositories.  
> **TidyFactor Brain** acts as a **Cognitive Operating System** that cleanly separates **Long-Term Disk Memory** from the **Active Working Context Window**. Powered by Google DeepMind and Gemini breakthroughs—**Project Astra Multimodal Memory**, **4-Tier Knowledge Base Taxonomy**, **Sovereign Project Context Switching**, **Gemini Context Caching**, **Strict Contextual Firewalls**, and a **Native Stdio MCP Server (JSON-RPC 2.0)**—it transforms AI pair programming into a disciplined, scalable, and zero-drift experience.

---

## 🚀 Installation & Quick Start

Choose your preferred installation method:

### Option A: Via TidyFactor CLI (Recommended)
Install directly using the official ecosystem package runner into your active workspace:
```bash
npx @tidyfactor/cli add brain
```
*Or if you have the CLI installed globally (`npm i -g @tidyfactor/cli`):*
```bash
tidyfactor add brain
```

### Option B: Via Open Agent Skills Ecosystem (skills.sh / Vercel Labs)
Install using the universal multi-agent standard across all supported IDEs (Cursor, Antigravity, Claude Code, Windsurf, Trae, Codex):
```bash
npx skills add tidyfactor/brain
```

### Option C: Standalone Zero-Dependency Runner (NPM Direct)
Run the dedicated skill installer directly with automatic cache invalidation:
```bash
npx @tidyfactor/brain@latest
```

---

## 🏛️ 4-Tier Knowledge Base Taxonomy

```text
~/.gemini/knowledge/
├── global/                     # Tier 1: Universal Engineering Standards (SemVer, Security, PRs)
├── tech/                       # Tier 2: Technology & Framework Knowledge (PHP, Next.js, SQLite WAL)
└── projects/                   # Tier 3: Sovereign Workspace & Tenant Memory
    ├── alwkala/                # MENA Client Agency, Arabic Copywriting & Conversion Specs
    ├── skills-lab/             # Core 12 Community AI Agent Skills
    ├── skills-pro-pack/        # Enterprise DevOps & PocketOffice Automation
    ├── cli/                    # Master CLI Engine & Umbrella Hub
    ├── baas/                   # Tenant SQLite Brain Storage & Pre-computed Vectors
    └── website/                # Public Hub v3 & Docsify Engine
```

---

## 🛠️ Native Stdio MCP Server Fleet (9 Production Tools)

| MCP Tool | Capability Description | Input Parameters | Return Type |
| :--- | :--- | :--- | :--- |
| **`switch_project_context`** | Switches or inspects active workspace context, loading scoped rules, KIs, tech stacks, and firewall mode. | `project_id`, `workspace_path` | Structured Briefing Report |
| **`doctor`** | Comprehensive health audit of SQLite Brain, 4-Tier KIs count, disk footprint, and skills matrix. | *None* | Markdown Health Status |
| **`search_knowledge_base`** | Hybrid multi-store semantic & keyword search scoped by 4-Tier taxonomy or project ID. | `query`, `scope`, `project_id`, `domain`, `top_k` | Formatted Markdown Matches |
| **`get_skill_manifest`** | Inspects commands, workflows, subsystems, and rules for any TidyFactor skill (Community or Pro). | `skill_id` | Skill Manifest Block |
| **`generate_audio_overview`** | Synthesizes a 2-host conversational podcast script (NotebookLM style) across customizable styles. | `topic`, `style` | 2-Host Dialogue Script |
| **`extract_knowledge_item`** | Programmatically creates and persists atomic KIs into 4-Tier storage with mandatory negative constraint. | `id`, `title`, `scope`, `project_id`, `domain`, `negative_constraint` | Confirmation & Path |
| **`recall_transcripts`** | Forensics scanner searching past session transcripts on-demand without active context bloat. | `query`, `days`, `limit` | Ranked Decision Snippets |
| **`audit_storage_hygiene`** | Audits disk consumption of recordings, conversations, and sessions with dry-run safety. | `days`, `dry_run`, `prune` | Storage Telemetry Report |
| **`check_contextual_firewall`** | Detects domain contamination (`[Dev Mode]` vs `[Marketing Mode]`), verifying zero context bleed. | `text`, `active_mode` | Compliance Verdict |

---

## 🖥️ Interactive MCP Visual Console & Dashboard (`dashboard/`)

TidyFactor Brain includes a luxury, zero-build-step visual studio located at `dashboard/index.html`:
- **⚡ Workspace Quick Switcher Bar**: Live top header chips to switch active workspace instantly.
- **🔄 Dedicated Workspace Switcher Tab**: Project cards, paths, tech stacks, and live briefing generator.
- **📚 4-Tier Taxonomy Filter**: Scope pills (`Global`, `Tech`, `Projects`) with project-specific dropdown.
- **🎮 JSON-RPC 2.0 Playground**: Interactive execution panel with parameter builder and instant formatted responses.
- **📜 Transcript Forensics Inspector**: Live session transcript scanner and decision extractor.
- **🧹 Storage Hygiene Radar**: Visual meter of recordings, conversations, and sessions with dry-run/prune controls.
- **🛡️ Contextual Firewall Sandbox**: Live text scanner detecting marketing leaks in Dev mode or code leaks in Marketing mode.

---

## 🧪 Automated MCP Test Suite (31 Scenarios)

Execute all 31 deterministic test scenarios:

```bash
# Run comprehensive MCP test suite
python scripts/test_mcp_scenarios.py
```

---

## 📜 License
Apache-2.0 © [TidyFactor](https://tidyfactor.com).
