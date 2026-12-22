# Workflow: Zero-Latency Recall & Predictive RAG

Step-by-step procedure for searching historical session transcripts on-demand and proactively injecting the correct Knowledge Items based on active project state.

---

## 📋 Step-by-Step Procedure

### Step 1: Historical Decision Discovery
When the user asks to recall a past decision or debugging outcome:
1. Formulate a targeted ripgrep search query:
   ```bash
   python scripts/recall_transcript.py --query "<Search Terms>" --days 14 --limit 3
   ```
2. The script searches `~/.gemini/antigravity-ide/brain/*/logs/transcript.jsonl` efficiently without loading massive files into memory.

### Step 2: Atomic Fact Distillation
1. Review the matching transcript snippets.
2. Extract ONLY the resolution, architectural rationale, or configuration value.
3. Formulate an atomic response or temporary memory injection.
4. DO NOT dump the raw JSON transcript to the user or active prompt.

### Step 3: Predictive Context Caching & Injection
When working inside an active project:
1. Scan opened files and AST triggers (e.g. `schema.sql`, `Route::get`, `next.config.js`).
2. Identify corresponding KIs with matching `Trigger Context`.
3. Filter out any KIs violating `Negative Constraints`.
4. Warm-load the top relevant KIs into the agent's immediate awareness.

---

## 🧪 Validation Checklist

- [ ] Search query executed across local JSONL transcripts in under 2 seconds.
- [ ] Only distilled answers and facts were surfaced to the context window.
- [ ] Active context window was not polluted with multi-megabyte raw logs.
- [ ] Predictive RAG matched relevant KIs based on file extension and AST.
