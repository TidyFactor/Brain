# Storage Hygiene Policies & Safety Retention Windows

<!-- last-verified: 2026-12-22 -->

Rules, thresholds, and safety whitelist governing automated cleanup of Antigravity IDE storage.

---

## 🕒 Retention Policies

| Category | Path | Default Retention | Action on Expiry |
| :--- | :--- | :--- | :--- |
| **Browser Recordings** | `~/.gemini/antigravity-ide/browser_recordings/` | **3 Days** | Delete all WebP frames & session folders |
| **Old Conversations** | `~/.gemini/antigravity-ide/conversations/` | **7 Days** | Delete conversation state caches |
| **Brain Sessions** | `~/.gemini/antigravity-ide/brain/<conv-id>/` | **7 Days** | Delete completed task logs and scratch dirs |
| **Temporary Media** | `~/.gemini/antigravity-ide/tempmediaStorage/` | **24 Hours** | Delete all intermediate images |

---

## 🔒 Protected Whitelist (Zero-Deletion Guarantee)

Under NO circumstances will any pruning script touch or modify:
1. `~/.gemini/antigravity-ide/bin/` (Core binaries & runtime executables).
2. `~/.gemini/antigravity-ide/builtin/` (Shipped default skills).
3. `~/.gemini/antigravity-ide/mcp/` (MCP protocol configurations).
4. `~/.gemini/antigravity-ide/knowledge/` (Permanent Knowledge Items).
5. `~/.gemini/config/` (User global skills and configurations).
6. **Active Session Lock**: The currently executing conversation directory (`<current-conv-id>`).

---

## 🛡️ Safety Execution Protocol

1. **Default to Dry-Run**: All CLI invocations of `scripts/hygiene.py` without `--force` MUST only simulate and display affected paths and byte totals.
2. **Atomic Batch Deletions**: Deletions execute within try/catch blocks with error logging to prevent half-deleted directories.
