# Skill Card — `tidyfactor-brain`

## Description
`tidyfactor-brain` provides a 4-tier cognitive memory taxonomy, project context switching, contextual firewall governance, and a local stdio MCP server (`run_skill_tool` dispatcher) for AI coding agents.

This skill is **ready for commercial and non-commercial use**.

## Owner
**TidyFactor Engineering** — Maintained under [TidyFactor](https://github.com/TidyFactor) (`hello@tidyfactor.com`).

## License/Terms of Use
[Apache-2.0](LICENSE)

## Use Case
- **Primary users**: Developers and AI coding agents (Google Antigravity, Claude Code, Cursor, Codex).
- **Intended tasks**: Persistent memory governance, KI extraction, transcript recall, storage hygiene, and invoking declared skill scripts via `run_skill_tool`.
- **Out of scope / anti-triggers**: General prompt writing, UI styling, or cloud database administration.

## Deployment Geography for Use
Global (8-language documentation: EN, AR, FA, ES, PT, ZH, DE, FR).

### Requirements / Dependencies
- **Requires API Key or External Credential**: `No` (local stdio MCP server).
- **Credential Type(s)**: `None`
- **Runtime / External Tools**: `Python 3.12+` (standard library core); optional `Node.js 18+` for `.js` skill tools.
- **Network Access**: `None` during normal local operation (`mcp_server.py` runs over stdio).

Do not include secrets in prompts, logs, or output; use least-privilege credentials and rotate keys as appropriate.

## Known Risks and Mitigations
- **Risk**: `tool_run_skill_tool` executes subprocess commands for tools declared in a skill's `manifest.json` (`SkillSpector TT5`).
  **Mitigation**: Hardened in `v3.0.1` (`scripts/mcp_server.py:458–546`) with `resolve().is_relative_to(skill_dir)` path confinement, runtime/extension allowlists (`python`/`python3`/`node`, `.py`/`.js`), null-byte & positional `-` flag-injection rejection, explicit `shell=False`, and `timeout=60` (5/5 unit tests passed).
- **Risk**: Storage hygiene (`hygiene.py`) removes expired temporary session logs.
  **Mitigation**: Defaults to `--dry-run` and enforces a protected whitelist (`bin/`, `builtin/`, `mcp/`, `knowledge/`, `config/`).

## References
- **Repository**: `https://github.com/TidyFactor/Brain`
- **Release Tag**: `v3.0.1`
- **Security & Benchmark**: [BENCHMARK.md](BENCHMARK.md) (`SkillSpector v2.14.0 --no-llm`)
- **Baseline**: [`.skillspector-baseline.json`](.skillspector-baseline.json) (Persian `U+200C` ZWNJ in `README.fa.md` + documented protected paths in `storage-policies.md`)
- **Detached Signature (OMS)**: `Pending` (trust anchor not yet provisioned; fail-open mode)

## Skill Output
- **Output type(s)**: JSON-RPC 2.0 MCP responses, structured JSON CLI outputs, Markdown Knowledge Items & audio overview scripts.
- **Output format**: JSON (wire protocol), Markdown, YAML.
- **Output parameters**: Defined in `manifest.json` (`manifest_schema_version: 1.1.0`, `skill_root_anchor: self`).
- **Side effects & limits**: Writes local KIs/reports inside configured workspace roots only; never mutates protected agent directories.

## Skill Version
`v3.0.1` (synchronized with `package.json`, `.tidyfactor`, `brand.json`, and `CHANGELOG.md`).

## Ethical Considerations
Users should review proposed deletion plans in `--dry-run` mode before executing `--force` hygiene purges, and keep private workspace KIs isolated via contextual firewalls.
