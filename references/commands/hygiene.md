# Command: hygiene

Runtime dispatcher for storage hygiene, memory audit, and automated safe pruning.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Audit Antigravity IDE storage usage.
- Clean up old conversation logs, browser recordings, or temporary tasks.
- Check disk space occupied by the Global Brain.
- Optimize IDE startup and search performance.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/hygiene-and-cache.md`
- **Memory**: `references/memory/storage-policies.md`
- **Executable Script**: `scripts/hygiene.py`

## 🚫 What this command does NOT load
- Multimodal KI generation (`memory/multimodal-ki-anatomy.md`)
- Domain firewall configurations (`memory/contextual-firewalls.md`)
- Comparative benchmark matrix (`memory/comparative-matrix.md`)

---

## ⚙️ Quick Execution Dispatch
```bash
# Non-destructive dry-run audit (Default)
python scripts/hygiene.py --dry-run

# Purge items older than 7 days
python scripts/hygiene.py --days 7 --force

# Custom aggressive purge for sessions older than 3 days
python scripts/hygiene.py --days 3 --force
```
