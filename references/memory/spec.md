# TidyFactor Skill Compliance Specification

<!-- last-verified: 2026-12-22 -->

Enforces structural and governance compliance across all components of `@tidyfactor/brain`.

---

## 🏛️ 7 Structural Directives

1. **SKILL.md is a Dispatcher**: Contains zero task instructions. Routes intents to commands.
2. **Command = Dispatcher for One Intent**: Injects matching workflow, memory, and scripts.
3. **Workflow = One Outcome with Validation**: Must end with a verifiable checklist.
4. **Memory = Operational Facts & Rules**: Zero marketing fluff or ungrounded prose.
5. **No Empty Structures**: Every folder must contain active, functional markdown or python files.
6. **Zero Sensitive Data**: All sample tokens, paths, and server addresses must use generic placeholders.
7. **Bilingual Parity**: Documentation provided in both English (`README.md`) and Arabic (`README.ar.md`).
