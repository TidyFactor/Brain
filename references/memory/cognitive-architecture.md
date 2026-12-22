<!-- last-verified: 2026-09-01 -->
# Cognitive Architecture: Long-Term Disk Memory vs Working Context

Operational principles governing how Antigravity IDE separates disk-backed historical data from the active LLM context window using 4-Tier Memory Classification and Native MCP Server v2.2.0.

---

## 🏛️ 4-Tier Memory Hierarchy vs Active RAM

```
┌─────────────────────────────────────────────────────────────┐
│                 ACTIVE CONTEXT WINDOW (RAM)                 │
│  - Current Conversation Turns                               │
│  - Injected System Instructions & Skill Dispatchers         │
│  - Active Workspace Rules (AGENTS.md)                       │
│  - Scoped KIs (Filtered via Triggers & Active Project)      │
└──────────────────────────────┬──────────────────────────────┘
                               │ On-Demand Recall & Distillation
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                 4-TIER SOVEREIGN BRAIN (DISK)               │
│  - Tier 1: Global Invariants (~/.gemini/knowledge/global/)  │
│  - Tier 2: Tech Stacks (~/.gemini/knowledge/tech/)          │
│  - Tier 3: Project-Scoped (~/.gemini/knowledge/projects/)   │
│  - Tier 4: Ephemeral Brain Sessions & Raw Transcripts       │
└─────────────────────────────────────────────────────────────┘
```

---

## ⚡ Key Architectural Tenets

1. **Zero Base Token Overhead**:
   - Storing 100+ MB of conversation transcripts on disk does NOT consume tokens in the active context window.
   - The LLM context receives only the initial conversation turns and metadata summaries.

2. **On-Demand Distillation via MCP Tools**:
   - Rather than dumping entire conversation histories into context, the agent uses fast MCP tools (`recall_transcripts`, `search_knowledge_base`) to extract atomic facts.

3. **Sovereign Project Context Transitions**:
   - When switching workspaces, `switch_project_context` re-aligns the Contextual Firewall (`[Dev Mode]`, `[Marketing Mode]`, `[DevOps Mode]`) and limits memory lookups to the target repository scope.

4. **Explicit vs Implicit Learning**:
   - **Implicit Learning**: LLM tries to guess preferences from conversation history (prone to noise and drift).
   - **Explicit Learning (The TidyFactor Way)**: Extracting concrete decisions into structured Atomic Knowledge Items (KIs) with deterministic trigger contexts and negative constraints.

5. **Dual Discovery & Active Context Synthesis**:
   - **Exploration First**: Proactively inspect local repository artifacts (`BRAND-GUIDELINES.md`, `.tidyfactor/`, codebase structure, configs, open tabs) to populate ground truth before asking questions.
   - **Adaptive Interactive Options**: Present high-value, structured multiple-choice options (A/B/C/D) when user decisions are required.
   - **Zero Bot Personas**: Forbid robotic persona preambles and theoretical monologue dumps, maximizing token efficiency and cognitive clarity.

