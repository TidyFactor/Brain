# Workflow: Multimodal Knowledge Item (KI) Extraction

Step-by-step procedure for converting ephemeral session breakthroughs, UI design visual tokens, and audio meeting summaries into structured, atomic Knowledge Items (KIs).

---

## 📋 Step-by-Step Procedure

### Step 1: Modality & Scope Classification
1. Determine the input modality:
   - **Text / Code**: Architecture rules, database schemas, API invariants.
   - **Visual UI (Project Astra style)**: Screenshot bounding boxes, visual anti-patterns, design tokens.
   - **Audio (Meeting / Briefing)**: Verbal strategic decisions, sprint goals, client constraints.
2. Determine the target scope:
   - **`global`**: Applies universally across all repositories (`~/.gemini/knowledge/global/`).
   - **`tech`**: Applies to specific stacks (`~/.gemini/knowledge/tech/<framework>/`).
   - **`project`**: Applies only to the current repo (`.agents/knowledge/` or `references/memory/`).

### Step 2: Atomic Schema Formulation
Draft the KI using the non-negotiable atomic schema:
```markdown
---
id: KI-<Domain>-<DescriptiveName>
domain: Development | Marketing | Design | DevOps | Database
scope: global | tech | project
created_at: YYYY-MM-DD
last_verified: YYYY-MM-DD
---

# <KI Title>

## Trigger Context
Exact condition, file pattern, or prompt intent that activates this rule.

## Rule
Concrete, actionable directives in bullet points.

## Negative Constraint (CRITICAL)
Explicit exceptions and scenarios where this rule is FORBIDDEN to activate.
```

### Step 3: Tool Extraction & Schema Validation
Run the extraction script to validate syntax and enforce negative constraints:
```bash
python scripts/extract_ki.py \
  --type text \
  --id KI-NextJS-Server-Actions-Error-Handling \
  --domain Development \
  --scope tech \
  --file "path/to/draft_ki.md"
```

### Step 4: Storage Deployment
1. Write the verified file into the designated knowledge scope directory.
2. Update the scope's `manifest.json` index.

---

## 🧪 Validation Checklist

- [ ] KI declares a unique, prefixed identifier (`KI-*`).
- [ ] Schema contains all 6 required fields (`id`, `domain`, `scope`, `trigger_context`, `rule`, `negative_constraint`).
- [ ] Negative constraint is non-empty and unambiguously states when to suppress the rule.
- [ ] File was stored in the correct scope directory without polluting global scope.
- [ ] Script validation (`scripts/extract_ki.py`) returned exit code 0.
