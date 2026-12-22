<!-- last-verified: 2026-09-01 -->
# MCP Server Governance & Architecture (v2.2.0)

Specification for managing Model Context Protocol (MCP) integrations across Antigravity IDE and TidyFactor Cognitive OS.

---

## 🏛️ 1. Skill vs. MCP SSOT Boundary Doctrine

- **Skills (`SKILL.md`)**: Sovereign domain for static procedural knowledge, prompt templates, operational memory, deterministic validation checklists, and local CLI toolchain wrappers (`tsc`, `node`, `python`, `git`).
- **MCP Servers (`mcp_config.json`)**: Sovereign domain for stateful runtime execution, dynamic real-time database queries (PostgreSQL, SQLite), cloud API bridges (GitHub, BaaS), workspace context switching, and automated diagnostic studios.

---

## ⚙️ 2. Transport Protocol & Tools Fleet (9 Production Tools)

### Stdio Transport (Local Fast IPC)
- Communicates via JSON-RPC 2.0 over standard I/O streams (`stdin` / `stdout`).
- Response latency strictly `< 2ms` with zero cloud embedding costs.
- Tools Fleet:
  1. `doctor`: Deep subsystem health diagnostic.
  2. `search_knowledge_base`: Hybrid search across SQLite and 4-tier Markdown storage.
  3. `switch_project_context`: Sovereign workspace transition engine.
  4. `get_skill_manifest`: Multi-tier skill manifest inspection.
  5. `generate_audio_overview`: 2-host conversational/technical podcast synthesizer.
  6. `extract_knowledge_item`: Programmatic atomic KI creator with mandatory negative boundary.
  7. `recall_transcripts`: Historical conversation forensics scanner.
  8. `audit_storage_hygiene`: Safe disk consumption radar with dry-run protection.
  9. `check_contextual_firewall`: Domain contamination and context bleed detector.

---

## 🧠 3. 4-Tier Memory Classification Architecture

```text
~/.gemini/knowledge/
├── global/                     # Tier 1: Universal Engineering Standards (SemVer, Security)
├── tech/                       # Tier 2: Technology & Framework Knowledge (PHP, Next.js, SQLite WAL)
└── projects/                   # Tier 3: Sovereign Workspace & Tenant Memory
    ├── alwkala/                # Agency & MENA Client Solutions
    ├── skills-lab/             # 12 Core Community Skills
    ├── skills-pro-pack/        # Enterprise DevOps & PocketOffice
    ├── cli/                    # Master CLI Engine
    ├── baas/                   # Tenant SQLite Brains
    └── website/                # Public Hub v3 & Docsify
```

---

## 🧭 4. Clean Prompt Naming Schema (Direct Semantic Verbs)

MCP prompts are exposed directly to the IDE command palette without redundant prefixes:
- `brief`: Interactive project discovery interview.
- `audit`: Codebase audit against the 13 Governance Rules.
- `learn`: Atomic KI extraction from solved challenges.
- `recall`: Decision rationale discovery from historic transcripts.
- `context`: Instant workspace orientation and firewall alignment.

---

## 🛡️ 5. Safety & Context Invariants

1. **Principle of Least Privilege**: Default to read-only access on diagnostic tools during discovery and reasoning tasks.
2. **Secret Sanitization**: Zero plaintext API keys or write tokens in tracked version control files.
3. **Context Economy**: Prevent context bloat by retrieving only distilled snippets rather than raw transcript files.
4. **Negative Constraint**: Every Knowledge Item and tool invocation must declare an explicit suppression boundary to maintain zero data bleed.
