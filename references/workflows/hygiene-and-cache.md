# Workflow: Storage Hygiene & Cache Governance

A deterministic, safety-gated procedure for auditing, optimizing, and pruning temporary artifacts, old session transcripts, and browser recordings across Antigravity IDE storage.

---

## 📋 Step-by-Step Procedure

### Step 1: Pre-Execution Non-Destructive Audit
1. Run the audit diagnostic to calculate disk usage across:
   - `~/.gemini/antigravity-ide/browser_recordings/`
   - `~/.gemini/antigravity-ide/conversations/`
   - `~/.gemini/antigravity-ide/brain/`
   - `~/.gemini/antigravity-ide/implicit/`
2. Execute command:
   ```bash
   python scripts/hygiene.py --dry-run
   ```
3. Review the breakdown of candidate files vs. protected files.

### Step 2: Safety Boundary Verification
Verify that candidate lists DO NOT contain any paths from the **Protected Whitelist**:
- `bin/` (Core binaries)
- `builtin/` (Shipped default skills)
- `mcp/` (MCP server registrations)
- `knowledge/` (Permanent Knowledge Items)
- Active session directory (Current conversation lock)

### Step 3: Targeted Pruning Execution
Execute pruning with the approved retention threshold (default 7 days):
```bash
# Standard 7-day retention cleanup
python scripts/hygiene.py --days 7 --force
```

### Step 4: Post-Cleanup Integrity Check
1. Verify total space freed and confirm zero broken references.
2. Confirm the active session continues to function smoothly without interrupted logs.

---

## 🧪 Validation Checklist

- [ ] Audit output displayed exact byte counts and candidate file lists.
- [ ] No protected directories (`bin/`, `builtin/`, `mcp/`, `knowledge/`) were modified or deleted.
- [ ] Active conversation directory remained untouched.
- [ ] Over 80% of stale storage was reclaimed.
- [ ] Post-cleanup audit confirmed zero orphaned locks.
