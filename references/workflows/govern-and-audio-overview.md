# Workflow: Knowledge Governance & NotebookLM Audio Synthesis

Step-by-step procedure for refactoring aging Knowledge Items, auditing contradictions, and generating dual-agent conversational podcast scripts (NotebookLM style) for rapid project onboarding.

---

## 📋 Step-by-Step Procedure

### Step 1: Knowledge Base Staleness & Drift Audit
1. Run the knowledge refactor tool:
   ```bash
   python scripts/refactor_knowledge.py --audit
   ```
2. The tool checks all KIs for:
   - **Age > 180 days** without re-verification.
   - **Duplicate / Overlapping Rules**: Suggests merging.
   - **Contradictory Constraints**: Highlights conflicting guidelines between KIs.

### Step 2: Knowledge Refactoring & Merging
1. Merge complementary KIs into unified comprehensive rules.
2. Remove obsolete tech rules (e.g. outdated framework versions).
3. Update `last_verified` timestamps upon successful validation.

### Step 3: NotebookLM-Style Audio Overview Generation
When preparing project onboarding material:
1. Run the audio script generator specifying the target domain or project directory:
   ```bash
   python scripts/generate_audio_overview.py \
     --topic "TidyFactor Ecosystem Architecture & Context Engine" \
     --output "docs/audio_overview_script.md"
   ```
2. The tool synthesizes all relevant KIs and architectural memory files into an engaging, structured dialogue between two AI hosts (**Alex** — Senior Architect, and **Sarah** — Lead Systems Engineer).
3. The generated script can be read directly or fed to TTS (Text-to-Speech) / NotebookLM.

---

## 🧪 Validation Checklist

- [ ] Staleness audit identified all KIs older than 180 days.
- [ ] No contradictory rules remain in the active knowledge registry.
- [ ] Generated audio script features natural conversational flow, technical depth, and accurate citations.
- [ ] Script output saved cleanly under documentation path.
