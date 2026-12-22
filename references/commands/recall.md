# Command: recall

Runtime dispatcher for zero-latency transcript forensics, historical decision retrieval, and predictive RAG context injection.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Recall a past technical decision or server fix from previous sessions.
- Search session transcripts (`transcript.jsonl`) without bloating the active context window.
- Ingest and index project context trees via Context Caching concepts.
- Proactively inject relevant KIs based on modified file types and code AST.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/recall-and-predictive-rag.md`
- **Memory**: `references/memory/predictive-rag-caching.md`
- **Executable Script**: `scripts/recall_transcript.py`

## 🚫 What this command does NOT load
- Disk pruning scripts (`memory/storage-policies.md`)
- Audio overview generators (`scripts/generate_audio_overview.py`)

---

## ⚙️ Quick Execution Dispatch
```bash
# Search transcripts for a specific topic query
python scripts/recall_transcript.py --query "Mailman memory leak G5 server" --days 14

# Retrieve historic decision summaries on Homebrew setup
python scripts/recall_transcript.py --query "Homebrew Single Master Repository" --limit 3
```
