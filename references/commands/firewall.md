# Command: firewall

Runtime dispatcher for domain mode switching, context scoping, and enforcing impenetrable contextual firewalls.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Switch active operational mode (`[Dev Mode]`, `[Marketing Mode]`, `[Design Mode]`, `[DevOps Mode]`).
- Isolate marketing rules from technical engineering code.
- Enforce directory-level scoping (`global/`, `tech/`, `marketing/`, `project/`).
- Prevent cross-project or cross-discipline context bleed.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/firewall-domain-isolation.md`
- **Memory**: `references/memory/contextual-firewalls.md`

## 🚫 What this command does NOT load
- Disk pruning scripts (`memory/storage-policies.md`)
- Audio podcast generation (`workflows/govern-and-audio-overview.md`)

---

## ⚙️ Quick Mode Directives
- **To activate Software Engineering**: Prefix prompt with `[Dev Mode]`
- **To activate Marketing & Strategy**: Prefix prompt with `[Marketing Mode]`
- **To activate UI/UX Design & RTL**: Prefix prompt with `[Design Mode]`
- **To activate Infrastructure & Cloud**: Prefix prompt with `[DevOps Mode]`
