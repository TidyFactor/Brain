# Command: context

Runtime dispatcher for 4-Tier Memory Classification, sovereign workspace context transitions, and Contextual Firewall mode alignment.

---

## 🎯 Target Intent
Triggered when the user asks to:
- Switch workspace context between registered ecosystem hubs (`alwkala`, `skills-lab`, `skills-pro-pack`, `cli`, `baas`, `website`) or arbitrary filesystem paths.
- Inspect the active project's tech stacks, scoped Knowledge Items, and governance rules (`AGENTS.md`).
- Align Contextual Firewall mode (`[Dev Mode]`, `[Marketing Mode]`, `[DevOps Mode]`) to prevent cross-domain context bleed.
- Query Knowledge Items scoped to a specific project tier without cross-repo contamination.

---

## 📦 What this command loads

- **Workflow**: `references/workflows/mcp-test-scenarios.md`
- **Memory**: `references/memory/cognitive-architecture.md`
- **Memory**: `references/memory/contextual-firewalls.md`
- **MCP Tool**: `switch_project_context`
- **Dashboard Studio**: `dashboard/index.html` (Workspace Switcher Tab)

## 🚫 What this command does NOT load
- Storage pruning scripts (`scripts/hygiene.py`)
- Audio overview generation scripts (`scripts/generate_audio_overview.py`)

---

## ⚙️ Quick Execution Dispatch
```bash
# In Antigravity IDE, call MCP Prompt:
/mcp:tidyfactor-brain:context

# Or execute MCP Tool directly via JSON-RPC:
{"method": "tools/call", "params": {"name": "switch_project_context", "arguments": {"project_id": "alwkala"}}}
```
