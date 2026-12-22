# Command: govern

Runtime dispatcher for Knowledge Base refactoring, NotebookLM-style dual-agent audio overview script generation, and Agentic IDE comparative benchmarking.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Audit and refactor existing Knowledge Items for drift, contradiction, or staleness.
- Generate a NotebookLM-style conversational audio script (podcast overview) of project architecture.
- Compare Antigravity IDE memory architecture with Cursor, Windsurf, or Aider.
- Sync KIs between global user directory and local workspace repos.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/govern-and-audio-overview.md`
- **Memory**: `references/memory/comparative-matrix.md` + `references/memory/cognitive-architecture.md`
- **Executable Scripts**: `scripts/refactor_knowledge.py` + `scripts/generate_audio_overview.py`

## 🚫 What this command does NOT load
- Storage pruning scripts (`memory/storage-policies.md`)
- Mode switching matrices (`memory/contextual-firewalls.md`)

---

## ⚙️ Quick Execution Dispatch
```bash
# Refactor and audit existing KIs for staleness & contradictions
python scripts/refactor_knowledge.py --audit

# Generate a NotebookLM-style dual-agent audio overview podcast script
python scripts/generate_audio_overview.py --topic "TidyFactor Ecosystem Architecture & Context Engine" --output "docs/audio_brief_script.md"
```
