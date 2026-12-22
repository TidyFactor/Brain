# Command: learn

Runtime dispatcher for converting active conversation insights into structured Atomic Knowledge Items (KIs) across Text, Visual UI, and Audio modalities.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Extract an architectural decision or technical fix into a permanent Knowledge Item.
- Create a Visual KI from a UI component snapshot or visual regression.
- Ingest an audio meeting transcript or brief into structured rules.
- Format a new KI with strict Trigger Context and Negative Constraints.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/learn-multimodal-ki.md`
- **Memory**: `references/memory/multimodal-ki-anatomy.md`
- **Executable Script**: `scripts/extract_ki.py`

## 🚫 What this command does NOT load
- Disk pruning and storage cleanup (`memory/storage-policies.md`)
- Comparative benchmark matrix (`memory/comparative-matrix.md`)

---

## ⚙️ Quick Execution Dispatch
```bash
# Extract and validate a new atomic Text KI
python scripts/extract_ki.py --type text --id KI-Postgres-Pool-Tuning --domain Development --scope tech

# Extract a Visual KI from UI snapshot
python scripts/extract_ki.py --type visual --id KI-RTL-Card-Alignment --domain Design --scope global --image-path "/path/to/screenshot.png"
```
