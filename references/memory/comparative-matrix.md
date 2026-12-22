# Agentic IDE Memory Architecture Comparative Matrix

<!-- last-verified: 2026-12-22 -->

An objective, comparative analysis of how leading AI development environments manage context, memory lifecycle, and project boundaries.

---

## 📊 Comparative Architecture Matrix

| Dimension | Antigravity IDE (Global Brain) | Cursor IDE | Windsurf (Cascade) | Aider (CLI Agent) |
| :--- | :--- | :--- | :--- | :--- |
| **Memory Scope** | **Global & Cross-Project**<br>(Local `~/.gemini/` machine hub) | **Workspace Bound**<br>(Restricted to active repo) | **Flow State Continuity**<br>(Connected project session) | **Git Repo Bound**<br>(Tied to `.git` folder) |
| **Context Overhead** | **Zero Default Overhead**<br>(On-Demand Disk Retrieval) | **High Token Consumption**<br>(`@Codebase` vector lookups) | **Dynamic Balancing**<br>(Smart file context window) | **AST Map Compression**<br>(Repo map token economy) |
| **Persistence Engine** | **Structured KIs + Transcripts**<br>(`/learn` + Disk JSONL logs) | **`.cursorrules` + Prompts**<br>(Project-level rule files) | **Continuous Flow Memory**<br>(Inferred intent tracking) | **`.aider.chat.history.md`**<br>(Plain markdown logs) |
| **Privacy & Cost** | **100% Local Disk Storage**<br>(Free offline archives) | **Cloud Embeddings**<br>(Remote index sync) | **Proprietary Cascade Index**<br>(Cloud-assisted inference) | **Local LLM / Direct API**<br>(Direct token billing) |
| **Multimodal Support** | **Full (Text, Vision, Audio KIs)**<br>(DeepMind Astra & NotebookLM) | **Text & Image Input**<br>(Screenshot attachments) | **Text & Multi-file Diff**<br>(Code AST navigation) | **Text Only**<br>(Console terminal stream) |

---

## 💡 Strategic Takeaways

1. **Antigravity Superiority in Cross-Project Learning**:
   - Ideal for engineering leads and full-stack creators who manage fleets of interconnected projects and want architectural decisions from Project A to immediately inform Project B.

2. **Mitigating Antigravity Challenges**:
   - **Context Bleed**: Solved via `tidyfactor-brain`'s **Contextual Firewalls** and **Negative Constraints**.
   - **Disk I/O Latency**: Solved via `recall_transcript.py` ripgrep indexing and **Predictive RAG Context Caching**.
