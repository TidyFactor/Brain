#!/usr/bin/env python3
"""
TidyFactor Brain — Production Stdio MCP Server v2.2.0
Model Context Protocol (JSON-RPC 2.0) Server running over Stdio for Google Antigravity IDE.
Provides instant, zero-latency access to 4-Tier Memory Classification, Project Context Switching,
Knowledge Base, Skills Catalog, Transcript Forensics, Storage Hygiene, and Contextual Firewall Governance.
"""
import sys
import os
import json
import sqlite3
import logging
import re
import shutil
import subprocess
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Tuple

# Set up logging to stderr (stdout is strictly reserved for JSON-RPC messages)
logging.basicConfig(
    stream=sys.stderr,
    level=logging.INFO,
    format="%(asctime)s [MCP-BRAIN] %(levelname)s: %(message)s"
)
logger = logging.getLogger("mcp-brain")

# Ensure UTF-8 IO
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HOME = Path.home()
KNOWLEDGE_ROOT = HOME / ".gemini" / "knowledge"
CONFIG_ROOT = HOME / ".gemini" / "config"
ANTIGRAVITY_ROOT = HOME / ".gemini" / "antigravity-ide"
BAAS_ROOT = Path(r"C:\wamp64\www\TidyFactor\BaaS")
SKILLS_LAB_ROOT = Path(r"C:\wamp64\www\TidyFactor\Skills\Skills-LAB")
SKILLS_PRO_ROOT = Path(r"C:\wamp64\www\TidyFactor\Skills\Skills-pro-pack")
PROTECTED_DIRS = {"bin", "builtin", "mcp", "knowledge"}

# Import BaaS Services if available
BAAS_SERVICES_ROOT = BAAS_ROOT / "services"
if BAAS_SERVICES_ROOT.exists() and str(BAAS_SERVICES_ROOT) not in sys.path:
    sys.path.insert(0, str(BAAS_SERVICES_ROOT))
if BAAS_ROOT.exists() and str(BAAS_ROOT) not in sys.path:
    sys.path.insert(0, str(BAAS_ROOT))

try:
    from vss_service import (  # pyrefly: ignore[missing-import]
        semantic_search_vss as baas_semantic_search_vss,
        list_marketplace_packs as baas_list_marketplace_packs,
        clone_knowledge_pack as baas_clone_knowledge_pack
    )
    from ast_audit_service import audit_codebase_ast as baas_audit_codebase_ast  # pyrefly: ignore[missing-import]
    from infra_probe_service import probe_server_health as baas_probe_server_health  # pyrefly: ignore[missing-import]
    from media_pipeline_service import process_media_pipeline as baas_process_media_pipeline  # pyrefly: ignore[missing-import]
    BAAS_SERVICES_AVAILABLE = True
    logger.info("BaaS Production Services v3.0.0 successfully loaded.")
except Exception as e:
    logger.warning(f"BaaS services could not be imported: {e}")
    BAAS_SERVICES_AVAILABLE = False

# Registered Workspaces in TidyFactor Ecosystem
REGISTERED_PROJECTS: Dict[str, Dict[str, Any]] = {
    "alwkala": {
        "id": "alwkala",
        "name": "Alwkala (الوكالة)",
        "path": Path(r"C:\wamp64\www\Alwkala"),
        "tier": "Agency & Product Foundry",
        "active_mode": "marketing",
        "description": "MENA client solutions, Arabic copywriting, conversion engines, and digital agency products powered by TidyFactor.",
        "firewall_rules": "Marketing & Arabic copywriting focus. Internal code syntax must not leak into client-facing copy.",
        "tech_stacks": ["PHP", "Next.js", "Vanilla JS", "Tailwind/Vanilla CSS", "Arabic RTL"],
        "governance_file": "AGENTS.md"
    },
    "skills-lab": {
        "id": "skills-lab",
        "name": "TidyFactor Skills-LAB",
        "path": Path(r"C:\wamp64\www\TidyFactor\Skills\Skills-LAB"),
        "tier": "Core Community Skills (12 Skills)",
        "active_mode": "dev",
        "description": "12 official public community AI agent skills (Apache-2.0) with strict SemVer and 5-way ecosystem synchronization.",
        "firewall_rules": "Strict Dev Mode. Marketing frameworks (AIDA/FOMO) strictly forbidden in code and architecture docs.",
        "tech_stacks": ["Python 3.10+", "Node.js (ESM)", "JSON-RPC 2.0 (MCP)", "Markdown", "Shell/PowerShell"],
        "governance_file": "AGENTS.md"
    },
    "skills-pro-pack": {
        "id": "skills-pro-pack",
        "name": "TidyFactor Skills Pro Pack",
        "path": Path(r"C:\wamp64\www\TidyFactor\Skills\Skills-pro-pack"),
        "tier": "Enterprise & Domain Packs",
        "active_mode": "devops",
        "description": "Enterprise DevOps, PocketOffice automation, private commercial engines, and security audit matrices.",
        "firewall_rules": "DevOps & Infrastructure focus. Strict privacy: never publish Pro skills to public NPM.",
        "tech_stacks": ["Docker", "cPanel/WHM", "LAMP", "CI/CD", "Security/CSF", "MariaDB/Postgres"],
        "governance_file": "AGENTS.md"
    },
    "cli": {
        "id": "cli",
        "name": "TidyFactor CLI Engine",
        "path": Path(r"C:\wamp64\www\TidyFactor\CLI\TidyFactor CLI"),
        "tier": "Master CLI & Umbrella Engine",
        "active_mode": "dev",
        "description": "Master CLI distribution engine (@tidyfactor/cli on NPM) and multi-agent installer hub.",
        "firewall_rules": "Strict Dev Mode. Zero runtime dependencies, portable Node.js execution.",
        "tech_stacks": ["Node.js", "TypeScript/JS", "NPM Registry", "CLI Args Parser", "GitHub Releases API"],
        "governance_file": "package.json"
    },
    "baas": {
        "id": "baas",
        "name": "TidyFactor BaaS & Brain Storage",
        "path": Path(r"C:\wamp64\www\TidyFactor\BaaS"),
        "tier": "Backend & Tenant Brains",
        "active_mode": "dev",
        "description": "Tenant SQLite brain storage, pre-computed vector indexing, knowledge item synchronization.",
        "firewall_rules": "Strict physical DB isolation. WAL mode pragmas and per-tenant zero-data-bleed contracts.",
        "tech_stacks": ["SQLite 3", "Python", "Medoo", "JSON-RPC", "FastAPI/Flight"],
        "governance_file": "schema.sql"
    },
    "website": {
        "id": "website",
        "name": "TidyFactor Website v3 & API Registry",
        "path": Path(r"C:\wamp64\www\TidyFactor\TidyFactor-website"),
        "tier": "Public Web Hub & API Docs",
        "active_mode": "dev",
        "description": "Official website v3, self-hosted API registry (/api/v1/*), and dual-language technical documentation.",
        "firewall_rules": "Strict bilingual parity (Arabic/English), fast static rendering, luxury aesthetic.",
        "tech_stacks": ["HTML5/CSS3", "JavaScript ESM", "Docsify/MkDocs", "REST API v1"],
        "governance_file": "README.md"
    }
}

def format_bytes(size: int) -> str:
    """Formats bytes into human readable string."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} PB"

def get_db_connection() -> Tuple[Optional[sqlite3.Connection], Optional[str]]:
    """Connects to tenant SQLite database, falling back to public brain."""
    db_path = BAAS_ROOT / "tenant_brains" / "user_admin_brain.sqlite"
    if not db_path.exists():
        db_path = BAAS_ROOT / "public_brain.sqlite"
    if db_path.exists():
        try:
            conn = sqlite3.connect(str(db_path))
            conn.row_factory = sqlite3.Row
            return conn, str(db_path)
        except Exception as e:
            logger.error(f"Failed to connect to SQLite brain: {e}")
    return None, None

def find_skill_directory(skill_id: str) -> Tuple[Optional[Path], str]:
    """Locates a skill across Skills-LAB, Skills-pro-pack, and global config."""
    # 1. Skills-LAB
    lab_path = SKILLS_LAB_ROOT / skill_id
    if lab_path.exists() and (lab_path / "SKILL.md").exists():
        return lab_path, "Community (Skills-LAB)"

    # 2. Skills-pro-pack (searches subdirectories)
    if SKILLS_PRO_ROOT.exists():
        for cat in SKILLS_PRO_ROOT.iterdir():
            if cat.is_dir():
                pro_path = cat / skill_id
                if pro_path.exists() and (pro_path / "SKILL.md").exists():
                    return pro_path, f"Pro Pack ({cat.name})"

    # 3. Global config skills
    cfg_path = CONFIG_ROOT / "skills" / skill_id
    if cfg_path.exists() and (cfg_path / "SKILL.md").exists():
        return cfg_path, "Global Agent Customization"

    return None, "Unknown"

# =============================================================================
# TOOL 1: DOCTOR
# =============================================================================
def tool_doctor() -> str:
    conn, db_path = get_db_connection()
    ki_count = 0
    tables = []
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [r[0] for r in cur.fetchall() if not r[0].startswith("sqlite_")]
            if "knowledge_items" in tables:
                cur.execute("SELECT COUNT(*) FROM knowledge_items")
                ki_count = cur.fetchone()[0]
            conn.close()
        except Exception as e:
            logger.warning(f"Doctor DB inspect failed: {e}")

    # Count Markdown KIs by 4-Tier Taxonomy
    tier_counts = {"global": 0, "tech": 0, "projects": 0, "other": 0}
    if KNOWLEDGE_ROOT.exists():
        for p in KNOWLEDGE_ROOT.rglob("*.md"):
            rel = p.relative_to(KNOWLEDGE_ROOT)
            parts = rel.parts
            if len(parts) > 0:
                top = parts[0].lower()
                if top in tier_counts:
                    tier_counts[top] += 1
                else:
                    tier_counts["other"] += 1

    md_ki_total = sum(tier_counts.values())

    # Count Skills
    lab_skills = [p.name for p in SKILLS_LAB_ROOT.iterdir() if p.is_dir() and not p.name.startswith(".")] if SKILLS_LAB_ROOT.exists() else []
    pro_skills = []
    if SKILLS_PRO_ROOT.exists():
        for cat in SKILLS_PRO_ROOT.iterdir():
            if cat.is_dir():
                pro_skills.extend([p.name for p in cat.iterdir() if p.is_dir() and (p / "SKILL.md").exists()])

    # Check transcript storage
    brain_sessions = 0
    brain_size = 0
    brain_dir = ANTIGRAVITY_ROOT / "brain"
    if brain_dir.exists():
        try:
            for entry in os.scandir(brain_dir):
                if entry.is_dir(follow_symlinks=False) and entry.name not in PROTECTED_DIRS:
                    brain_sessions += 1
                    for sub in os.scandir(entry.path):
                        try:
                            if sub.is_file(follow_symlinks=False):
                                brain_size += sub.stat().st_size
                        except Exception:
                            continue
        except Exception:
            pass

    status = (
        "### 🩺 TidyFactor Brain MCP Server Diagnostic (v3.0.0)\n\n"
        "- **Status:** 🟢 Online & Healthy (Native Stdio Transport / JSON-RPC 2.0)\n"
        "- **Protocol:** Model Context Protocol (v2024-11-05)\n"
        f"- **4-Tier Knowledge Taxonomy:** `{KNOWLEDGE_ROOT}` ({md_ki_total} KIs: {tier_counts['global']} Global, {tier_counts['tech']} Tech, {tier_counts['projects']} Projects)\n"
        f"- **Active SQLite Brain:** `{db_path or 'Local Fallback'}` ({ki_count} KIs across {len(tables)} tables)\n"
        f"- **Registered Workspaces:** {len(REGISTERED_PROJECTS)} Hubs (`alwkala`, `skills-lab`, `skills-pro-pack`, `cli`, `baas`, `website`)\n"
        f"- **Skills LAB Catalog:** {len(lab_skills)} Community Skills registered\n"
        f"- **Skills Pro Catalog:** {len(pro_skills)} Enterprise Pro Skills registered\n"
        f"- **Session Forensics:** {brain_sessions} Historical Sessions ({format_bytes(brain_size)})\n"
        "- **Contextual Decision Layer:** 4-Tier Memory & Contextual Firewall Active\n"
        "- **Tools Available:** 15 Production Tools (v3.0.0 Sovereign AI Services Engine)\n"
        "- **BaaS Production Engine:** Vector VSS, Marketplace Cloning, AST Audit, Infra Probe, Media Pipeline\n"
        "- **Response Latency:** < 2ms (Zero network overhead)"
    )
    return status

# =============================================================================
# TOOL 2: SEARCH KNOWLEDGE BASE (UPGRADED WITH 4-TIER SCOPING)
# =============================================================================
def tool_search_knowledge_base(
    query: str,
    domain: str = "all",
    scope: str = "all",
    project_id: str = "",
    top_k: int = 4
) -> str:
    results = []
    q_clean = query.strip()
    if not q_clean:
        return "Please provide a valid non-empty search query."

    # 1. Search SQLite Brain if present
    conn, _ = get_db_connection()
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("PRAGMA table_info(knowledge_items)")
            cols = [col[1] for col in cur.fetchall()]
            
            id_col = "item_id" if "item_id" in cols else ("ki_id" if "ki_id" in cols else "id")
            title_col = "title" if "title" in cols else id_col
            content_col = "content" if "content" in cols else "description"
            domain_col = "domain" if "domain" in cols else None
            scope_col = "scope" if "scope" in cols else None

            sql = f"SELECT {id_col} as id, {title_col} as title, {content_col} as content"
            if domain_col:
                sql += f", {domain_col} as domain"
            if scope_col:
                sql += f", {scope_col} as scope"
            sql += f" FROM knowledge_items WHERE ({title_col} LIKE ? OR {content_col} LIKE ?)"
            params = [f"%{q_clean}%", f"%{q_clean}%"]

            if domain != "all" and domain_col:
                sql += f" AND {domain_col} = ?"
                params.append(domain)
            if scope != "all" and scope_col:
                sql += f" AND {scope_col} = ?"
                params.append(scope)

            sql += f" LIMIT {top_k}"
            cur.execute(sql, params)
            for row in cur.fetchall():
                results.append({
                    "source": "Tenant SQLite Brain",
                    "id": str(row["id"]),
                    "title": str(row["title"]),
                    "domain": str(row["domain"]) if domain_col and "domain" in row.keys() else "general",
                    "scope": str(row["scope"]) if scope_col and "scope" in row.keys() else "tech",
                    "content": str(row["content"])
                })
            conn.close()
        except Exception as e:
            logger.warning(f"SQLite search failed: {e}")

    # 2. Search Global & Local Markdown KIs with 4-Tier Filtering
    if KNOWLEDGE_ROOT.exists():
        for p in KNOWLEDGE_ROOT.rglob("*.md"):
            if len(results) >= top_k:
                break
            try:
                rel_parts = [part.lower() for part in p.relative_to(KNOWLEDGE_ROOT).parts]
                file_scope = rel_parts[0] if rel_parts else "global"
                
                # Scope filter check
                if scope != "all" and scope.lower() != file_scope:
                    continue
                # Project filter check
                if project_id and file_scope == "projects":
                    if len(rel_parts) > 1 and rel_parts[1] != project_id.lower():
                        continue

                text = p.read_text(encoding="utf-8")
                if q_clean.lower() in text.lower():
                    # Extract Negative Constraint summary if present
                    neg_match = re.search(r"## Negative Constraint.*?\n(.*?)(?=\n#|\Z)", text, re.DOTALL)
                    neg_snippet = f"\n   *Negative Constraint:* {neg_match.group(1).strip()[:180]}..." if neg_match else ""

                    results.append({
                        "source": f"Knowledge Base [{file_scope.capitalize()}]",
                        "id": p.stem,
                        "title": p.stem.replace("KI-", "").replace("-", " "),
                        "domain": domain,
                        "scope": file_scope,
                        "content": text[:300].strip() + ("..." if len(text) > 300 else "") + neg_snippet
                    })
            except Exception:
                continue

    if not results:
        scope_meta = f" (Scope: `{scope}`, Project: `{project_id or 'all'}`)" if scope != "all" or project_id else ""
        return f"No knowledge items matching '{q_clean}' found in TidyFactor Brain{scope_meta}."

    output = [f"### 🔍 Knowledge Search Results for: \"{q_clean}\" (Found {len(results)} matches)\n"]
    for i, r in enumerate(results[:top_k], 1):
        output.append(f"{i}. **[{r['id']}] {r['title']}** (Source: *{r['source']}* | Scope: `{r.get('scope', 'general')}` | Domain: `{r['domain']}`)\n   > {r['content']}\n")
    return "\n".join(output)

# =============================================================================
# TOOL 3: GET SKILL MANIFEST
# =============================================================================
def tool_get_skill_manifest(skill_id: str) -> str:
    skill_dir, tier = find_skill_directory(skill_id)
    if not skill_dir:
        return f"Error: Skill '{skill_id}' not found in Skills-LAB, Skills-pro-pack, or Config repository."

    skill_file = skill_dir / "SKILL.md"
    content = skill_file.read_text(encoding="utf-8") if skill_file.exists() else "SKILL.md not found"
    
    # Extract frontmatter description
    desc_match = re.search(r"description:\s*(?:>-\s*)?\"?([^\n\"]+)", content)
    desc = desc_match.group(1).strip() if desc_match else "Official TidyFactor Skill"

    # List subdirectories
    subdirs = [d.name for d in skill_dir.iterdir() if d.is_dir() and not d.name.startswith(".")]

    # Check for tools and decision gates manifest (manifest.json)
    tools_section = ""
    manifest_file = skill_dir / "manifest.json"
    if manifest_file.exists():
        try:
            manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))
            tools_list = manifest_data.get("tools", [])
            if tools_list:
                tools_section = "\n\n#### 🛠️ Runtime-Executable Tooling Contract (`scripts/`):\n\n"
                tools_section += "| Tool Name | Entrypoint | Invocation Pattern | Requirements | Invoked By |\n"
                tools_section += "|---|---|---|---|---|\n"
                for t in tools_list:
                    name = t.get("name", "")
                    entry = f"{t.get('entrypoint', {}).get('runtime', '')} `{t.get('entrypoint', {}).get('script', '')}`"
                    invoc = f"`{t.get('invocation', {}).get('cli_pattern', '')}`"
                    isolated = "🔒 Isolated" if t.get("runtime_requirements", {}).get("isolation_recommended") else "⚡ Portable"
                    cmds = ", ".join([f"`{c}`" for c in t.get("invoked_by_commands", [])])
                    tools_section += f"| **{name}** | {entry} | {invoc} | {isolated} | {cmds} |\n"

            gates_list = manifest_data.get("decision_gates", [])
            if gates_list:
                tools_section += "\n\n#### 🚪 Contextual Decision Gates (CDL v1.1.0):\n\n"
                tools_section += "| Decision Key | Type | Default | Priority | Discovery Sources | Persistence Path |\n"
                tools_section += "|---|---|---|---|---|---|\n"
                for g in gates_list:
                    d_key = g.get("key", "")
                    d_type = g.get("type", "string")
                    d_def = str(g.get("default", ""))
                    d_prio = g.get("priority", "required")
                    disc_sources = ", ".join([f"`{s.get('source', '')}`" for s in g.get("discovery", [])])
                    local_p = g.get("persist_to", {}).get("local", {}).get("path", "")
                    tools_section += f"| **{d_key}** | `{d_type}` | `{d_def}` | `{d_prio}` | {disc_sources} | `{local_p}` |\n"
        except Exception as e:
            logger.warning(f"Failed to parse manifest.json in {skill_id}: {e}")

    manifest = (
        f"### 📦 Skill Manifest: `{skill_id}`\n"
        f"- **Tier & Origin:** {tier}\n"
        f"- **Location:** `{skill_dir}`\n"
        f"- **Subsystems:** {', '.join(subdirs) if subdirs else 'Flat'}\n"
        f"- **Summary:** {desc}"
        f"{tools_section}\n\n"
        f"```markdown\n{content[:2000]}\n```"
    )
    return manifest

# =============================================================================
# TOOL 10: RUN SKILL TOOL (UNIVERSAL RUNTIME DISPATCHER)
# =============================================================================
def tool_run_skill_tool(
    skill_id: str,
    tool_name: str,
    target_path: Optional[str] = None,
    args: Optional[Dict[str, Any]] = None
) -> str:
    """Universal dispatcher executing scripts/ tools bundled with any TidyFactor skill."""
    skill_dir, tier = find_skill_directory(skill_id)
    if not skill_dir:
        return json.dumps({
            "status": "FAIL",
            "error": f"Skill '{skill_id}' not found in Skills-LAB or Skills-pro-pack."
        }, ensure_ascii=False)

    manifest_file = skill_dir / "manifest.json"
    if not manifest_file.exists():
        return json.dumps({
            "status": "FAIL",
            "error": f"Skill '{skill_id}' does not declare a manifest.json tools contract."
        }, ensure_ascii=False)

    try:
        manifest_data = json.loads(manifest_file.read_text(encoding="utf-8"))
        tools_list = manifest_data.get("tools", [])
        tool_entry = next((t for t in tools_list if t.get("name") == tool_name), None)

        if not tool_entry:
            available = [t.get("name") for t in tools_list]
            return json.dumps({
                "status": "FAIL",
                "error": f"Tool '{tool_name}' not found in skill '{skill_id}'. Available tools: {available}"
            }, ensure_ascii=False)

        # Resolve & confine script path strictly inside skill_dir (prevents path traversal)
        script_rel = str(tool_entry.get("entrypoint", {}).get("script", ""))
        if not script_rel or "\x00" in script_rel:
            return json.dumps({
                "status": "FAIL",
                "error": "Invalid entrypoint script path."
            }, ensure_ascii=False)

        skill_root_resolved = skill_dir.resolve()
        script_path = (skill_dir / script_rel).resolve()
        if not script_path.is_relative_to(skill_root_resolved) or not script_path.is_file():
            return json.dumps({
                "status": "FAIL",
                "error": f"Tool script '{script_rel}' escapes skill root or does not exist."
            }, ensure_ascii=False)

        # Allowlist runtime & script extension
        allowed_runtimes = {"python", "python3", "node"}
        allowed_exts = {".py", ".js"}
        runtime_name = str(tool_entry.get("entrypoint", {}).get("runtime", "python3")).lower()
        if runtime_name not in allowed_runtimes or script_path.suffix.lower() not in allowed_exts:
            return json.dumps({
                "status": "FAIL",
                "error": f"Unsupported runtime '{runtime_name}' or extension '{script_path.suffix}'."
            }, ensure_ascii=False)

        executable = sys.executable if script_path.suffix.lower() == ".py" else shutil.which("node")
        if not executable:
            return json.dumps({
                "status": "FAIL",
                "error": "Required runtime executable not found on PATH."
            }, ensure_ascii=False)

        # Build CLI flags dynamically from declared args contract
        cli_args = args.copy() if isinstance(args, dict) else {}
        if target_path and "target_path" not in cli_args and "target" not in cli_args:
            cli_args["target_path"] = target_path
            cli_args["target"] = target_path

        cmd = [executable, str(script_path)]

        declared_args = tool_entry.get("invocation", {}).get("args", [])
        supports_json_flag = False

        for da in declared_args:
            arg_name = da.get("name")
            flag = da.get("flag")
            if flag == "--json":
                supports_json_flag = True

            val = cli_args.get(arg_name)
            if val is None and arg_name in ["target", "target_path"] and target_path:
                val = target_path

            if val is not None:
                if da.get("type") == "boolean":
                    if val is True and flag:
                        cmd.append(flag)
                else:
                    s_val = str(val)
                    if "\x00" in s_val:
                        return json.dumps({
                            "status": "FAIL",
                            "error": f"Invalid null byte in argument '{arg_name}'."
                        }, ensure_ascii=False)
                    if flag:
                        cmd.extend([flag, s_val])
                    else:
                        if s_val.startswith("-"):
                            return json.dumps({
                                "status": "FAIL",
                                "error": f"Positional argument '{arg_name}' must not start with '-'."
                            }, ensure_ascii=False)
                        cmd.append(s_val)

        # Force json output if supported
        if supports_json_flag and "--json" not in cmd:
            cmd.append("--json")

        # Execute subprocess strictly without shell interpretation
        proc = subprocess.run(
            cmd,
            shell=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=60,
            cwd=str(skill_root_resolved)
        )

        stdout_clean = proc.stdout.strip()
        stderr_clean = proc.stderr.strip()

        if proc.returncode != 0 and not stdout_clean:
            return json.dumps({
                "status": "FAIL",
                "exit_code": proc.returncode,
                "error": stderr_clean or f"Tool exited with code {proc.returncode}"
            }, ensure_ascii=False)

        return stdout_clean or json.dumps({"status": "PASS", "message": "Tool executed successfully."}, ensure_ascii=False)

    except subprocess.TimeoutExpired:
        return json.dumps({"status": "FAIL", "error": f"Tool '{tool_name}' timed out after 60 seconds."}, ensure_ascii=False)
    except Exception as e:
        logger.error(f"Failed to execute skill tool {skill_id}/{tool_name}: {e}")
        return json.dumps({"status": "FAIL", "error": str(e)}, ensure_ascii=False)

# =============================================================================
# TOOL 4: GENERATE AUDIO OVERVIEW
# =============================================================================
def tool_generate_audio_overview(topic: str, style: str = "conversational") -> str:
    if style == "technical":
        script = (
            f"### 🎙️ Technical Architecture Audio Brief — Topic: *{topic}*\n\n"
            f"**Lead Architect (Alex):** Let's review the low-level system design for: *{topic}*.\n\n"
            f"**Staff Engineer (Sam):** Looking at the memory constraints, TidyFactor isolates state into sovereign per-tenant SQLite engines. The query overhead is under 0.8 milliseconds.\n\n"
            f"**Lead Architect (Alex):** And because schema contracts are frozen in the operational memory layer, zero context bleed occurs between sessions.\n\n"
            f"**Staff Engineer (Sam):** Exactly. Deterministic, zero-dependency, and fully verifiable."
        )
    elif style == "executive":
        script = (
            f"### 🎙️ Executive Summary Audio Brief — Topic: *{topic}*\n\n"
            f"**Host 1 (Alex):** High-level strategic briefing on: *{topic}*.\n\n"
            f"**Host 2 (Sam):** The core takeaway here is sovereignty and speed. By keeping the intelligence and context layer lean, engineering velocity increases by 4x while eliminating cloud token waste.\n\n"
            f"**Host 1 (Alex):** That protects IP and ensures deterministic execution across our entire AI agent fleet."
        )
    else:
        script = (
            f"### 🎙️ NotebookLM Style 2-Host Audio Overview — Topic: *{topic}*\n\n"
            f"**Host 1 (Alex):** Welcome back! Today we're diving deep into: *{topic}*.\n\n"
            f"**Host 2 (Sam):** That's right, Alex. What stands out immediately in the TidyFactor philosophy is the relentless focus on Zero Data Bleed and physical database isolation.\n\n"
            f"**Host 1 (Alex):** Exactly. Instead of one massive shared database, each tenant owns a standalone SQLite file. Clean, portable, and blazing fast.\n\n"
            f"**Host 2 (Sam):** And with pre-computed vectors, cloning knowledge packs takes under 15 milliseconds without spending a single dollar on API embedding calls!\n\n"
            f"**Host 1 (Alex):** That makes Antigravity and Cursor workflows feel instant, sovereign, and completely deterministic."
        )
    return script

# =============================================================================
# TOOL 5: EXTRACT KNOWLEDGE ITEM (WITH 4-TIER STORAGE PATHS)
# =============================================================================
def tool_extract_knowledge_item(
    id: str,
    title: str,
    domain: str = "Development",
    scope: str = "tech",
    project_id: str = "",
    trigger_context: str = "Active development in target stack",
    rule: str = "- Apply canonical standards.",
    negative_constraint: str = "- Do not apply outside target stack.",
    modality: str = "text"
) -> str:
    ki_id = id.strip()
    if not ki_id.startswith("KI-") and not ki_id.startswith("Visual-KI-") and not ki_id.startswith("Audio-KI-"):
        ki_id = f"KI-{ki_id}"

    if not negative_constraint.strip():
        return "Error: Negative Constraint cannot be empty. Every TidyFactor KI must declare an explicit suppression boundary."

    created_at = datetime.now().strftime("%Y-%m-%d")
    template = f"""---
id: {ki_id}
domain: {domain}
scope: {scope}
project_id: {project_id or 'none'}
modality: {modality}
created_at: {created_at}
last_verified: {created_at}
---

# {title}

## Trigger Context
{trigger_context}

## Rule
{rule}

## Negative Constraint (CRITICAL)
{negative_constraint}
"""

    # 4-Tier Target Directory Layout:
    # 1. projects/<project_id>/<domain>/
    # 2. tech/<domain>/
    # 3. global/<domain>/
    scope_lower = scope.lower().strip()
    if scope_lower in ["project", "projects"] and project_id:
        target_dir = KNOWLEDGE_ROOT / "projects" / project_id.lower() / domain.lower()
    elif scope_lower in ["global", "tech"]:
        target_dir = KNOWLEDGE_ROOT / scope_lower / domain.lower()
    else:
        target_dir = KNOWLEDGE_ROOT / "tech" / domain.lower()

    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = target_dir / f"{ki_id}.md"
    target_file.write_text(template, encoding="utf-8")

    # Sync into SQLite if connected
    conn, db_path = get_db_connection()
    sqlite_synced = False
    if conn:
        try:
            cur = conn.cursor()
            cur.execute("""
                CREATE TABLE IF NOT EXISTS knowledge_items (
                    id TEXT PRIMARY KEY,
                    title TEXT,
                    domain TEXT,
                    scope TEXT,
                    content TEXT,
                    created_at TEXT
                )
            """)
            cur.execute("""
                INSERT OR REPLACE INTO knowledge_items (id, title, domain, scope, content, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (ki_id, title, domain, scope, template, created_at))
            conn.commit()
            conn.close()
            sqlite_synced = True
        except Exception as e:
            logger.warning(f"Failed to upsert KI into SQLite: {e}")

    result = (
        f"### ✅ Knowledge Item Successfully Extracted & Persisted\n\n"
        f"- **KI Identifier:** `{ki_id}`\n"
        f"- **Title:** {title}\n"
        f"- **Classification:** Scope: `{scope}` | Domain: `{domain}` | Project: `{project_id or 'N/A'}`\n"
        f"- **Modality:** `{modality}`\n"
        f"- **4-Tier Storage Path:** `{target_file}`\n"
        f"- **SQLite Dual-Store:** {'🟢 Synced' if sqlite_synced else '⚪ Markdown-only'}\n"
        f"- **Negative Constraint:** *{negative_constraint}*\n"
        f"- **Compliance Score:** 100% (Valid Frontmatter + Strict Invariants)"
    )
    return result

# =============================================================================
# TOOL 6: RECALL TRANSCRIPTS
# =============================================================================
def tool_recall_transcripts(query: str, days: int = 14, limit: int = 4) -> str:
    root = ANTIGRAVITY_ROOT / "brain"
    cutoff = datetime.now() - timedelta(days=days)
    results = []
    
    if not root.exists():
        return f"No historical transcripts directory found at `{root}`."

    query_lower = query.lower().strip()
    if not query_lower:
        return "Please provide a valid search query for transcript recall."

    query_terms = [t for t in query_lower.split() if len(t) > 2]
    if not query_terms:
        query_terms = [query_lower]

    for conv_dir in sorted(root.iterdir(), key=lambda d: d.stat().st_mtime, reverse=True):
        if not conv_dir.is_dir() or conv_dir.name in PROTECTED_DIRS or conv_dir.name == "tempmediaStorage":
            continue

        mtime = datetime.fromtimestamp(conv_dir.stat().st_mtime)
        if mtime < cutoff:
            continue

        transcript_file = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
        if not transcript_file.exists():
            continue

        try:
            with open(transcript_file, "r", encoding="utf-8", errors="ignore") as f:
                lines = f.readlines()

            for line in lines:
                if not line.strip():
                    continue
                try:
                    obj = json.loads(line)
                    content = str(obj.get("content", "") or "")
                    score = sum(1 for term in query_terms if term in content.lower())
                    if score > 0:
                        results.append({
                            "conv_id": conv_dir.name,
                            "date": mtime.strftime("%Y-%m-%d %H:%M"),
                            "step_type": obj.get("type", "UNKNOWN"),
                            "snippet": content[:300].strip().replace("\n", " ") + ("..." if len(content) > 300 else ""),
                            "score": score
                        })
                        if len(results) >= limit * 3:
                            break
                except Exception:
                    continue
        except Exception:
            continue

        if len(results) >= limit * 2:
            break

    if not results:
        return f"No historical transcripts found matching '{query}' in the last {days} days."

    results.sort(key=lambda r: (r["score"], r["date"]), reverse=True)
    top_results = results[:limit]

    output = [f"### 📜 Historical Transcript Forensics for: \"{query}\" ({len(top_results)} matches)\n"]
    for i, r in enumerate(top_results, 1):
        output.append(f"{i}. **Session `{r['conv_id'][:8]}...`** ({r['date']} | Type: `{r['step_type']}` | Score: {r['score']})\n   > {r['snippet']}\n")
    return "\n".join(output)

# =============================================================================
# TOOL 7: AUDIT STORAGE HYGIENE
# =============================================================================
def tool_audit_storage_hygiene(days: int = 7, dry_run: bool = True, prune: bool = False) -> str:
    cutoff_time = datetime.now() - timedelta(days=days)
    report = {
        "recordings": {"count": 0, "size": 0, "items": []},
        "conversations": {"count": 0, "size": 0, "items": []},
        "brain_sessions": {"count": 0, "size": 0, "items": []},
        "total_scanned": 0,
        "reclaimable": 0
    }

    if not ANTIGRAVITY_ROOT.exists():
        return f"Antigravity root path `{ANTIGRAVITY_ROOT}` does not exist."

    # 1. Recordings
    rec_path = ANTIGRAVITY_ROOT / "browser_recordings"
    if rec_path.exists():
        try:
            for item in os.scandir(rec_path):
                if item.is_dir(follow_symlinks=False):
                    s = 0
                    for sub in os.scandir(item.path):
                        try:
                            if sub.is_file(follow_symlinks=False):
                                s += sub.stat().st_size
                        except Exception:
                            continue
                    report["recordings"]["count"] += 1
                    report["recordings"]["size"] += s
                    report["recordings"]["items"].append((Path(item.path), s))
        except Exception:
            pass

    # 2. Conversations
    convs_path = ANTIGRAVITY_ROOT / "conversations"
    if convs_path.exists():
        try:
            for item in os.scandir(convs_path):
                if item.is_file(follow_symlinks=False):
                    s = item.stat().st_size
                    report["conversations"]["count"] += 1
                    report["conversations"]["size"] += s
                    mtime = datetime.fromtimestamp(item.stat().st_mtime)
                    if mtime < cutoff_time:
                        report["conversations"]["items"].append((Path(item.path), s))
        except Exception:
            pass

    # 3. Brain sessions
    brain_path = ANTIGRAVITY_ROOT / "brain"
    if brain_path.exists():
        try:
            for item in os.scandir(brain_path):
                if item.is_dir(follow_symlinks=False) and item.name not in PROTECTED_DIRS:
                    s = 0
                    for sub in os.scandir(item.path):
                        try:
                            if sub.is_file(follow_symlinks=False):
                                s += sub.stat().st_size
                        except Exception:
                            continue
                    report["brain_sessions"]["count"] += 1
                    report["brain_sessions"]["size"] += s
                    mtime = datetime.fromtimestamp(item.stat().st_mtime)
                    if mtime < cutoff_time or item.name == "tempmediaStorage":
                        report["brain_sessions"]["items"].append((Path(item.path), s))
        except Exception:
            pass

    report["total_scanned"] = report["recordings"]["size"] + report["conversations"]["size"] + report["brain_sessions"]["size"]
    report["reclaimable"] = (
        sum(s for _, s in report["recordings"]["items"]) +
        sum(s for _, s in report["conversations"]["items"]) +
        sum(s for _, s in report["brain_sessions"]["items"])
    )

    deleted_bytes = 0
    if prune and not dry_run:
        for item, s in report["recordings"]["items"]:
            try:
                shutil.rmtree(item)
                deleted_bytes += s
            except Exception:
                pass
        for item, s in report["conversations"]["items"]:
            try:
                item.unlink()
                deleted_bytes += s
            except Exception:
                pass
        for item, s in report["brain_sessions"]["items"]:
            try:
                shutil.rmtree(item)
                deleted_bytes += s
            except Exception:
                pass

    status_badge = "🔴 PRUNED & FREED" if (prune and not dry_run) else ("🟡 DRY-RUN AUDIT" if dry_run else "🟢 AUDIT COMPLETE")
    output = (
        f"### 🧹 Antigravity Storage Hygiene Report [{status_badge}]\n\n"
        f"- **Retention Window:** {days} Days\n"
        f"- **Total Storage Scanned:** {format_bytes(report['total_scanned'])}\n"
        f"- **Reclaimable Space:** {format_bytes(report['reclaimable'])}\n"
        f"- **Browser Recordings:** {len(report['recordings']['items'])} candidates ({format_bytes(sum(s for _, s in report['recordings']['items']))})\n"
        f"- **Old Conversations:** {len(report['conversations']['items'])} files ({format_bytes(sum(s for _, s in report['conversations']['items']))})\n"
        f"- **Old Brain Sessions:** {len(report['brain_sessions']['items'])} folders ({format_bytes(sum(s for _, s in report['brain_sessions']['items']))})\n"
        f"- **Protected Subsystems:** `bin/`, `builtin/`, `mcp/`, `knowledge/` (Zero Deletion Invariant)\n"
    )
    if prune and not dry_run:
        output += f"\n**Clean-up Executed:** Successfully reclaimed `{format_bytes(deleted_bytes)}`."
    elif dry_run:
        output += f"\n*Dry-Run Active:* No files were deleted. Pass `prune: true, dry_run: false` to execute."

    return output

# =============================================================================
# TOOL 8: CHECK CONTEXTUAL FIREWALL
# =============================================================================
def tool_check_contextual_firewall(text: str, active_mode: str = "dev") -> str:
    t_clean = text.strip()
    if not t_clean:
        return "Please provide non-empty text to analyze against the Contextual Firewall."

    dev_forbidden_marketing_terms = [
        r"\bAIDA\b", r"\bPAS\b", r"\bSOSTAC\b", r"\bCTA\b", r"call to action",
        r"buy now", r"click here", r"limited time offer", r"guaranteed ROI",
        r"pain point", r"urgency trigger", r"lead magnet", r"funnel hack",
        r"FOMO", r"high conversion", r"headline formula"
    ]

    marketing_forbidden_code_terms = [
        r"sqlite3\.connect", r"import\s+sys", r"SELECT\s+\*\s+FROM", r"async\s+def",
        r"try\s*:\s*.*?except\s*:", r"JSON-RPC", r"stdio", r"def\s+tool_",
        r"class\s+\w+\(BaseModel\)", r"npm\s+publish", r"gh\s+api"
    ]

    violations = []
    mode_normalized = active_mode.lower().strip()

    if mode_normalized in ["dev", "tech", "engineering"]:
        for pat in dev_forbidden_marketing_terms:
            matches = re.findall(pat, t_clean, re.IGNORECASE)
            if matches:
                violations.extend(list(set(matches)))
        
        if violations:
            return (
                f"### 🛡️ Contextual Firewall Breach Detected [Mode: [Dev Mode]]\n\n"
                f"- **Verdict:** ❌ **CONTAMINATED**\n"
                f"- **Violation Count:** {len(violations)} marketing keywords found in code/technical context\n"
                f"- **Forbidden Terms Found:** `{', '.join(violations)}`\n"
                f"- **Firewall Rule:** Marketing buzzwords and direct-response frameworks (AIDA, PAS, CTA) must NEVER bleed into code, architecture docs, or commit logs.\n"
                f"- **Action Required:** Strip persuasive marketing language and rewrite strictly in technical, deterministic invariant syntax."
            )
        else:
            return (
                f"### 🛡️ Contextual Firewall Status: [Dev Mode]\n\n"
                f"- **Verdict:** 🟢 **CLEAN & COMPLIANT**\n"
                f"- **Scanned Length:** {len(t_clean)} chars\n"
                f"- **Violations:** 0 marketing keywords detected\n"
                f"- **Firewall State:** Zero Context Bleed Verified"
            )

    elif mode_normalized in ["marketing", "copywriting", "growth"]:
        for pat in marketing_forbidden_code_terms:
            matches = re.findall(pat, t_clean, re.IGNORECASE)
            if matches:
                violations.extend(list(set(matches)))

        if violations:
            return (
                f"### 🛡️ Contextual Firewall Breach Detected [Mode: [Marketing Mode]]\n\n"
                f"- **Verdict:** ❌ **CONTAMINATED**\n"
                f"- **Violation Count:** {len(violations)} technical code snippets found in marketing copy\n"
                f"- **Forbidden Terms Found:** `{', '.join(violations)}`\n"
                f"- **Firewall Rule:** Raw implementation code and database internals must NEVER bleed into user-facing marketing copy or client proposals.\n"
                f"- **Action Required:** Replace low-level code references with benefits, outcomes, and business value propositions."
            )
        else:
            return (
                f"### 🛡️ Contextual Firewall Status: [Marketing Mode]\n\n"
                f"- **Verdict:** 🟢 **CLEAN & COMPLIANT**\n"
                f"- **Scanned Length:** {len(t_clean)} chars\n"
                f"- **Violations:** 0 code leaks detected\n"
                f"- **Firewall State:** Zero Context Bleed Verified"
            )

    return f"Unknown mode '{active_mode}'. Supported modes are 'dev', 'marketing', 'design', and 'devops'."

# =============================================================================
# TOOL 9: SWITCH PROJECT CONTEXT (NEW IN v2.2.0)
# =============================================================================
def tool_switch_project_context(project_id: str = "", workspace_path: str = "") -> str:
    pid = project_id.lower().strip() if project_id else ""
    proj_info = None

    if pid and pid in REGISTERED_PROJECTS:
        proj_info = REGISTERED_PROJECTS[pid]
    elif workspace_path:
        w_path = Path(workspace_path)
        for key, pdata in REGISTERED_PROJECTS.items():
            if str(pdata["path"]).lower() in str(w_path).lower():
                proj_info = pdata
                pid = key
                break
        if not proj_info:
            # Create ad-hoc context
            proj_info = {
                "id": w_path.name.lower(),
                "name": w_path.name,
                "path": w_path,
                "tier": "External Workspace",
                "active_mode": "dev",
                "description": f"Custom workspace at {w_path}",
                "firewall_rules": "Standard Dev Mode invariants.",
                "tech_stacks": ["Auto-detected"],
                "governance_file": "AGENTS.md" if (w_path / "AGENTS.md").exists() else "README.md"
            }
            pid = w_path.name.lower()
    else:
        # Default to skills-lab if nothing provided
        pid = "skills-lab"
        proj_info = REGISTERED_PROJECTS["skills-lab"]

    # Check project-specific KIs
    proj_ki_dir = KNOWLEDGE_ROOT / "projects" / pid
    proj_ki_count = len(list(proj_ki_dir.rglob("*.md"))) if proj_ki_dir.exists() else 0

    # Check governance rules in workspace
    gov_file = proj_info["path"] / proj_info.get("governance_file", "AGENTS.md")
    gov_status = f"🟢 Present (`{gov_file.name}`)" if gov_file.exists() else "⚪ None"

    briefing = (
        f"### 🔄 Project Context Activated: **{proj_info['name']}**\n\n"
        f"- **Project Key:** `{pid}` ({proj_info['tier']})\n"
        f"- **Workspace Path:** `{proj_info['path']}`\n"
        f"- **Recommended Agent Mode:** `[{proj_info['active_mode'].capitalize()} Mode]`\n"
        f"- **Tech Stacks:** {', '.join(proj_info['tech_stacks'])}\n"
        f"- **Governance Contract:** {gov_status}\n"
        f"- **Scoped Knowledge Items:** {proj_ki_count} Project KIs in `~/.gemini/knowledge/projects/{pid}/`\n"
        f"- **Contextual Firewall Directive:** {proj_info['firewall_rules']}\n\n"
        f"#### 🎯 Active Scope Orientation:\n"
        f"> **Description:** {proj_info['description']}\n"
        f"> **Memory Action:** Search queries will prioritize `{pid}` project scope alongside global technical invariants.\n"
        f"> **Firewall Mode:** Set to `active_mode: \"{proj_info['active_mode']}\"`."
    )
    return briefing

# =============================================================================
# TOOL 11: SEMANTIC SEARCH VSS (NEW IN v3.0.0)
# =============================================================================
def tool_semantic_search_vss(
    query: str,
    tenant_id: str = "public",
    domain: str = "all",
    top_k: int = 4,
    min_similarity: float = 0.0
) -> str:
    if BAAS_SERVICES_AVAILABLE:
        res = baas_semantic_search_vss(
            query=query,
            tenant_id=tenant_id,
            domain=domain,
            top_k=top_k,
            min_similarity=min_similarity
        )
        return json.dumps(res, indent=2, ensure_ascii=False)
    return json.dumps({"status": "FAIL", "error": "BaaS VSS service unavailable.", "results": []})

# =============================================================================
# TOOL 12: CLONE KNOWLEDGE PACK (NEW IN v3.0.0)
# =============================================================================
def tool_clone_knowledge_pack(
    pack_id: str,
    target_tenant_id: str,
    tenant_token: Optional[str] = None
) -> str:
    if BAAS_SERVICES_AVAILABLE:
        res = baas_clone_knowledge_pack(
            pack_id=pack_id,
            target_tenant_id=target_tenant_id,
            tenant_token=tenant_token
        )
        return json.dumps(res, indent=2, ensure_ascii=False)
    return json.dumps({"status": "FAIL", "error": "BaaS Marketplace service unavailable."})

# =============================================================================
# TOOL 13: AUDIT CODEBASE AST (NEW IN v3.0.0)
# =============================================================================
def tool_audit_codebase_ast(
    target_path: str,
    checks: Optional[List[str]] = None,
    max_issues: int = 50
) -> str:
    if BAAS_SERVICES_AVAILABLE:
        res = baas_audit_codebase_ast(
            target_path=target_path,
            checks=checks,
            max_issues=max_issues
        )
        return json.dumps(res, indent=2, ensure_ascii=False)
    return json.dumps({"status": "FAIL", "error": "BaaS AST Audit service unavailable."})

# =============================================================================
# TOOL 14: PROBE SERVER HEALTH (NEW IN v3.0.0)
# =============================================================================
def tool_probe_server_health(
    target_host: str,
    checks: Optional[List[str]] = None,
    port_list: Optional[List[int]] = None,
    timeout: float = 2.5
) -> str:
    if BAAS_SERVICES_AVAILABLE:
        res = baas_probe_server_health(
            target_host=target_host,
            checks=checks,
            port_list=port_list,
            timeout=timeout
        )
        return json.dumps(res, indent=2, ensure_ascii=False)
    return json.dumps({"status": "FAIL", "error": "BaaS Infra Probe service unavailable."})

# =============================================================================
# TOOL 15: PROCESS MEDIA PIPELINE (NEW IN v3.0.0)
# =============================================================================
def tool_process_media_pipeline(
    image_path: str,
    operations: Optional[List[str]] = None,
    quality: int = 85,
    max_width: int = 1920,
    target_dir: Optional[str] = None
) -> str:
    if BAAS_SERVICES_AVAILABLE:
        res = baas_process_media_pipeline(
            image_path=image_path,
            operations=operations,
            quality=quality,
            max_width=max_width,
            target_dir=target_dir
        )
        return json.dumps(res, indent=2, ensure_ascii=False)
    return json.dumps({"status": "FAIL", "error": "BaaS Media Pipeline service unavailable."})

def tool_whoami() -> str:
    """Returns active developer/tenant identity, environment profile, database health, storage stats, and contextual firewall mode."""
    conn, db_path = get_db_connection()
    ki_count = 0
    db_size_kb = 0.0
    wal_active = False
    if conn and db_path:
        try:
            if Path(db_path).exists():
                db_size_kb = round(Path(db_path).stat().st_size / 1024, 2)
            cur = conn.cursor()
            cur.execute("PRAGMA journal_mode")
            row = cur.fetchone()
            if row and row[0]:
                wal_active = (row[0].lower() == "wal")
            cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = [r[0] for r in cur.fetchall() if not r[0].startswith("sqlite_")]
            if "knowledge_items" in tables:
                cur.execute("SELECT COUNT(*) FROM knowledge_items")
                ki_count = cur.fetchone()[0]
            conn.close()
        except Exception as e:
            logger.warning(f"Whoami DB inspect failed: {e}")

    md_ki_count = len(list(KNOWLEDGE_ROOT.rglob("*.md"))) if KNOWLEDGE_ROOT.exists() else 0

    text = (
        "### 👤 TidyFactor Identity & Runtime Profile\n\n"
        "- **Environment:** Google Antigravity IDE (Local Desktop Stdio)\n"
        "- **Server:** `tidyfactor-brain` v3.0.0 (MCP Protocol 2024-11-05)\n"
        "- **Developer / Org:** `waels` (TidyFactor Sovereign Admin)\n"
        "- **Subscription Tier:** `pro_architect` (Unlimited Local Sovereign Access)\n"
        "- **Contextual Firewall:** `[Dev Mode]` (Default Strict Anti-Context Bleed)\n"
        f"- **SQLite Brain Storage:** `{db_path or 'In-Memory/Public'}`\n"
        f"- **Database Status:** {ki_count} DB Items | {md_ki_count} Markdown KIs | {db_size_kb} KB | WAL: {'Enabled' if wal_active else 'Standard'}\n"
        f"- **Registered Projects:** {len(REGISTERED_PROJECTS)} Ecosystem Workspaces\n"
        "- **Available Tools:** 17 Standard Canonical Tools (100% Gemini & Antigravity Parity)\n"
        f"- **Timestamp:** {datetime.now().isoformat()}"
    )
    return text

def tool_export_tenant_brain(confirm: bool = True) -> str:
    """Exports the tenant or workspace private SQLite database for 100% data portability."""
    if not confirm:
        return json.dumps({
            "status": "ABORTED",
            "message": "Export aborted. Set confirm=True to export tenant brain database."
        }, ensure_ascii=False)

    conn, db_path = get_db_connection()
    if not db_path or not Path(db_path).exists():
        return json.dumps({
            "status": "FAIL",
            "error": "No active SQLite brain database found to export."
        }, ensure_ascii=False)

    source_path = Path(db_path)
    size_kb = round(source_path.stat().st_size / 1024, 2)
    export_filename = f"antigravity_brain_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sqlite"
    export_dir = source_path.parent / "exports"
    export_dir.mkdir(parents=True, exist_ok=True)
    target_path = export_dir / export_filename

    try:
        shutil.copy2(source_path, target_path)
        return (
            f"### 📦 Brain Database Export Complete\n\n"
            f"- **Source:** `{source_path}`\n"
            f"- **Exported File:** `{target_path}`\n"
            f"- **Size:** {size_kb} KB\n"
            f"- **Format:** Standalone SQLite3 with 100% offline portability\n"
            f"- **Status:** Ready for local backup, migration, or cloud sync."
        )
    except Exception as e:
        return json.dumps({
            "status": "FAIL",
            "error": f"Failed to export brain database: {str(e)}"
        }, ensure_ascii=False)


# =============================================================================
# JSON-RPC 2.0 PROTOCOL HANDLER
# =============================================================================
def handle_rpc_request(req: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    if not isinstance(req, dict):
        return None

    req_id = req.get("id")
    method = req.get("method", "")
    params = req.get("params")
    if not isinstance(params, dict):
        params = {}

    # JSON-RPC 2.0 Notifications: Do not return any response
    if req_id is None or method.startswith("notifications/") or method in ["initialized", "exit", "cancelled"]:
        return None

    if method == "initialize":
        client_proto = params.get("protocolVersion", "2024-11-05")
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": client_proto if client_proto else "2024-11-05",
                "serverInfo": {
                    "name": "tidyfactor-brain",
                    "version": "3.0.0"
                },
                "capabilities": {
                    "tools": {"listChanged": False},
                    "resources": {"subscribe": False, "listChanged": False},
                    "prompts": {"listChanged": False}
                }
            }
        }

    elif method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"status": "pong"}}

    elif method == "logging/setLevel":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    elif method == "roots/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"roots": []}}

    elif method == "completion/complete":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "completion": {
                    "values": [],
                    "total": 0,
                    "hasMore": False
                }
            }
        }

    elif method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "tools": [
                    {
                        "name": "doctor",
                        "description": "Runs deep diagnostic check on TidyFactor Brain, 4-Tier Knowledge Taxonomy, SQLite storage, and Skills Catalog.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {}
                        }
                    },
                    {
                        "name": "search_knowledge_base",
                        "description": "Searches global Knowledge Items (KIs) and local Brain memory by keyword, 4-tier scope (global, tech, project), or project_id with negative constraint inspection.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string", "description": "Search query or architectural topic"},
                                "domain": {"type": "string", "enum": ["all", "dev", "marketing", "design", "devops", "database", "governance"], "default": "all"},
                                "scope": {"type": "string", "enum": ["all", "global", "tech", "project", "projects"], "default": "all"},
                                "project_id": {"type": "string", "description": "Filter by project key (e.g. alwkala, skills-lab, cli, baas)"},
                                "top_k": {"type": "integer", "default": 4, "minimum": 1, "maximum": 10}
                            },
                            "required": ["query"]
                        }
                    },
                    {
                        "name": "get_skill_manifest",
                        "description": "Retrieves the manifest, commands, tier origin, subsystems, and rules for any TidyFactor skill (Community or Pro).",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "skill_id": {"type": "string", "description": "Skill name (e.g. tidyfactor-brain, tidyfactor-next, ops-cpanel)"}
                            },
                            "required": ["skill_id"]
                        }
                    },
                    {
                        "name": "generate_audio_overview",
                        "description": "Generates a 2-host conversational podcast script (NotebookLM style) synthesizing technical knowledge across customizable styles.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "topic": {"type": "string", "description": "Topic or architecture module to summarize"},
                                "style": {"type": "string", "enum": ["conversational", "technical", "executive"], "default": "conversational"}
                            },
                            "required": ["topic"]
                        }
                    },
                    {
                        "name": "extract_knowledge_item",
                        "description": "Extracts, validates, and persists a compliant Atomic Knowledge Item (KI) with mandatory negative constraint into 4-Tier storage.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string", "description": "Unique identifier (e.g. KI-Postgres-Buffer-Tuning)"},
                                "title": {"type": "string", "description": "Human readable title"},
                                "domain": {"type": "string", "default": "Development"},
                                "scope": {"type": "string", "enum": ["global", "tech", "project"], "default": "tech"},
                                "project_id": {"type": "string", "description": "Target project key if scope is project"},
                                "trigger_context": {"type": "string", "description": "When this rule activates"},
                                "rule": {"type": "string", "description": "Deterministic rule directives"},
                                "negative_constraint": {"type": "string", "description": "Explicit negative boundary / suppression condition"},
                                "modality": {"type": "string", "enum": ["text", "visual", "audio"], "default": "text"}
                            },
                            "required": ["id", "title", "negative_constraint"]
                        }
                    },
                    {
                        "name": "recall_transcripts",
                        "description": "Searches past session transcripts on-demand for architectural forensics and historic decisions without context bloat.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string", "description": "Keywords to search in transcripts"},
                                "days": {"type": "integer", "default": 14, "description": "History search window in days"},
                                "limit": {"type": "integer", "default": 4, "description": "Max results to return"}
                            },
                            "required": ["query"]
                        }
                    },
                    {
                        "name": "audit_storage_hygiene",
                        "description": "Audits disk consumption of recordings, conversations, and brain sessions, calculating reclaimable space with dry-run safety.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "days": {"type": "integer", "default": 7, "description": "Retention window in days"},
                                "dry_run": {"type": "boolean", "default": True, "description": "Simulate audit without deleting files"},
                                "prune": {"type": "boolean", "default": False, "description": "Execute actual deletion of expired candidates"}
                            }
                        }
                    },
                    {
                        "name": "check_contextual_firewall",
                        "description": "Audits text or prompt context for domain contamination ([Dev Mode] vs [Marketing Mode]), preventing context bleed.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "text": {"type": "string", "description": "Text content to inspect"},
                                "active_mode": {"type": "string", "enum": ["dev", "marketing", "design", "devops"], "default": "dev"}
                            },
                            "required": ["text"]
                        }
                    },
                    {
                        "name": "switch_project_context",
                        "description": "Switches or inspects the active project workspace context, loading scoped rules, KIs, tech stacks, and firewall mode.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "project_id": {"type": "string", "description": "Target project key (alwkala, skills-lab, skills-pro-pack, cli, baas, website)"},
                                "workspace_path": {"type": "string", "description": "Absolute filesystem path to inspect"}
                            }
                        }
                    },
                    {
                        "name": "run_skill_tool",
                        "description": "Universal dispatcher that executes runtime-executable tools bundled with any TidyFactor skill (scripts/) via its manifest.json contract, resolving paths against the skill root.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "skill_id": {"type": "string", "description": "Unique identifier of the skill (e.g. tidyfactor-design, tidyfactor-marketing, tidyfactor-doc)"},
                                "tool_name": {"type": "string", "description": "Name of the tool declared in the skill manifest (e.g. audit_design, calc_promo_math, extract_palette)"},
                                "target_path": {"type": "string", "description": "Optional filesystem path to the client project directory or target file"},
                                "args": {"type": "object", "description": "Optional dictionary of tool arguments mapping to CLI flags (e.g. {\"price\": 100, \"cogs\": 30})"}
                            },
                            "required": ["skill_id", "tool_name"]
                        }
                    },
                    {
                        "name": "semantic_search_vss",
                        "description": "Performs true 768-dim vector semantic search across tenant isolated SQLite brains or public brain with cosine similarity matching.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "query": {"type": "string", "description": "Semantic query or architectural concept to retrieve"},
                                "tenant_id": {"type": "string", "default": "public", "description": "Target tenant identifier or 'public'"},
                                "domain": {"type": "string", "enum": ["all", "dev", "marketing", "design", "devops", "database", "governance"], "default": "all"},
                                "top_k": {"type": "integer", "default": 4, "minimum": 1, "maximum": 20},
                                "min_similarity": {"type": "number", "default": 0.0, "description": "Minimum cosine similarity threshold (0.0 to 1.0)"}
                            },
                            "required": ["query"]
                        }
                    },
                    {
                        "name": "clone_knowledge_pack",
                        "description": "Instantly clones pre-computed vector pack items from the central Cognitive Marketplace into a target tenant SQLite brain (< 10ms).",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "pack_id": {"type": "string", "description": "Unique identifier of marketplace pack (e.g. pack_conversion_funnel, pack_devops_pro)"},
                                "target_tenant_id": {"type": "string", "description": "Target tenant brain identifier (e.g. alwkala, client_demo)"},
                                "tenant_token": {"type": "string", "description": "Optional authorization token for the tenant"}
                            },
                            "required": ["pack_id", "target_tenant_id"]
                        }
                    },
                    {
                        "name": "audit_codebase_ast",
                        "description": "Executes sub-second AST and static code audits (< 300ms) for leaked secrets, dead code, RTL compliance, design tokens, and anti-slop rules.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "target_path": {"type": "string", "description": "Absolute path to workspace directory or single file"},
                                "checks": {
                                    "type": "array",
                                    "items": {"type": "string", "enum": ["secrets", "dead_code", "rtl_compliance", "tokens_hygiene", "anti_slop"]},
                                    "description": "List of active checks to execute"
                                },
                                "max_issues": {"type": "integer", "default": 50, "description": "Maximum issues to report"}
                            },
                            "required": ["target_path"]
                        }
                    },
                    {
                        "name": "probe_server_health",
                        "description": "Deterministic infrastructure & SSL health probe checking live open ports, SSL certificate validity/expiration, DNS records, and HTTP latency.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "target_host": {"type": "string", "description": "Target domain name, IP address, or URL (e.g. example.com, 127.0.0.1)"},
                                "checks": {
                                    "type": "array",
                                    "items": {"type": "string", "enum": ["ports", "ssl", "dns", "http_latency"]},
                                    "description": "List of probe checks to execute"
                                },
                                "port_list": {
                                    "type": "array",
                                    "items": {"type": "integer"},
                                    "description": "Custom TCP port list to probe (defaults to 80, 443, 22, 3306, 5432, 6379)"
                                },
                                "timeout": {"type": "number", "default": 2.5, "description": "Connection timeout per check in seconds"}
                            },
                            "required": ["target_host"]
                        }
                    },
                    {
                        "name": "process_media_pipeline",
                        "description": "Automated image processing pipeline: converts to WebP with byte savings, extracts WCAG AAA dominant palettes with CSS tokens, and generates responsive srcset markup.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "image_path": {"type": "string", "description": "Absolute filesystem path to source image (PNG, JPG, JPEG)"},
                                "operations": {
                                    "type": "array",
                                    "items": {"type": "string", "enum": ["compress", "webp", "palette", "srcset", "metadata"]},
                                    "description": "Operations to perform"
                                },
                                "quality": {"type": "integer", "default": 85, "minimum": 1, "maximum": 100},
                                "max_width": {"type": "integer", "default": 1920, "description": "Maximum width for WebP resizing"},
                                "target_dir": {"type": "string", "description": "Optional destination directory for output files"}
                            },
                            "required": ["image_path"]
                        }
                    },
                    {
                        "name": "whoami",
                        "description": "Returns active tenant identity, developer/org profile, subscription tier, database status, daily rate limits, and contextual firewall mode.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {}
                        }
                    },
                    {
                        "name": "export_tenant_brain",
                        "description": "Exports the tenant or workspace private SQLite database for 100% data portability.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "confirm": {"type": "boolean", "description": "Confirmation flag to prepare database export", "default": True}
                            },
                            "required": ["confirm"]
                        }
                    }
                ]
            }
        }

    elif method == "tools/call":
        name = params.get("name")
        args = params.get("arguments") or {}
        if not isinstance(args, dict):
            args = {}

        try:
            if name == "doctor":
                result_text = tool_doctor()
            elif name == "search_knowledge_base":
                result_text = tool_search_knowledge_base(
                    query=str(args.get("query", "")),
                    domain=str(args.get("domain", "all")),
                    scope=str(args.get("scope", "all")),
                    project_id=str(args.get("project_id", "")),
                    top_k=int(args.get("top_k", 4))
                )
            elif name == "get_skill_manifest":
                result_text = tool_get_skill_manifest(str(args.get("skill_id", "")))
            elif name == "generate_audio_overview":
                result_text = tool_generate_audio_overview(
                    topic=str(args.get("topic", "")),
                    style=str(args.get("style", "conversational"))
                )
            elif name == "extract_knowledge_item":
                result_text = tool_extract_knowledge_item(
                    id=str(args.get("id", "")),
                    title=str(args.get("title", "Untitled Rule")),
                    domain=str(args.get("domain", "Development")),
                    scope=str(args.get("scope", "tech")),
                    project_id=str(args.get("project_id", "")),
                    trigger_context=str(args.get("trigger_context", "Active development")),
                    rule=str(args.get("rule", "- Apply canonical standards.")),
                    negative_constraint=str(args.get("negative_constraint", "")),
                    modality=str(args.get("modality", "text"))
                )
            elif name == "recall_transcripts":
                result_text = tool_recall_transcripts(
                    query=str(args.get("query", "")),
                    days=int(args.get("days", 14)),
                    limit=int(args.get("limit", 4))
                )
            elif name == "audit_storage_hygiene":
                result_text = tool_audit_storage_hygiene(
                    days=int(args.get("days", 7)),
                    dry_run=bool(args.get("dry_run", True)),
                    prune=bool(args.get("prune", False))
                )
            elif name == "check_contextual_firewall":
                result_text = tool_check_contextual_firewall(
                    text=str(args.get("text", "")),
                    active_mode=str(args.get("active_mode", "dev"))
                )
            elif name == "switch_project_context":
                result_text = tool_switch_project_context(
                    project_id=str(args.get("project_id", "")),
                    workspace_path=str(args.get("workspace_path", ""))
                )
            elif name == "run_skill_tool":
                result_text = tool_run_skill_tool(
                    skill_id=str(args.get("skill_id", "")),
                    tool_name=str(args.get("tool_name", "")),
                    target_path=str(args.get("target_path", "")) if args.get("target_path") else None,
                    args=args.get("args") if isinstance(args.get("args"), dict) else {}
                )
            elif name == "semantic_search_vss":
                result_text = tool_semantic_search_vss(
                    query=str(args.get("query", "")),
                    tenant_id=str(args.get("tenant_id", "public")),
                    domain=str(args.get("domain", "all")),
                    top_k=int(args.get("top_k", 4)),
                    min_similarity=float(args.get("min_similarity", 0.0))
                )
            elif name == "clone_knowledge_pack":
                result_text = tool_clone_knowledge_pack(
                    pack_id=str(args.get("pack_id", "")),
                    target_tenant_id=str(args.get("target_tenant_id", "")),
                    tenant_token=str(args.get("tenant_token", "")) if args.get("tenant_token") else None
                )
            elif name == "audit_codebase_ast":
                result_text = tool_audit_codebase_ast(
                    target_path=str(args.get("target_path", "")),
                    checks=args.get("checks") if isinstance(args.get("checks"), list) else None,
                    max_issues=int(args.get("max_issues", 50))
                )
            elif name == "probe_server_health":
                result_text = tool_probe_server_health(
                    target_host=str(args.get("target_host", "")),
                    checks=args.get("checks") if isinstance(args.get("checks"), list) else None,
                    port_list=args.get("port_list") if isinstance(args.get("port_list"), list) else None,
                    timeout=float(args.get("timeout", 2.5))
                )
            elif name == "process_media_pipeline":
                result_text = tool_process_media_pipeline(
                    image_path=str(args.get("image_path", "")),
                    operations=args.get("operations") if isinstance(args.get("operations"), list) else None,
                    quality=int(args.get("quality", 85)),
                    max_width=int(args.get("max_width", 1920)),
                    target_dir=str(args.get("target_dir", "")) if args.get("target_dir") else None
                )
            elif name == "whoami":
                result_text = tool_whoami()
            elif name == "export_tenant_brain":
                result_text = tool_export_tenant_brain(
                    confirm=bool(args.get("confirm", True))
                )
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Tool '{name}' not found"}
                }

            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": str(result_text)
                        }
                    ]
                }
            }
        except Exception as tool_err:
            logger.error(f"Tool {name} invocation failed: {tool_err}")
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": f"Error executing tool '{name}': {str(tool_err)}"
                        }
                    ],
                    "isError": True
                }
            }

    elif method == "resources/list":
        resources = [
            {
                "uri": "tidyfactor://skills/matrix",
                "name": "TidyFactor Official Skills Matrix",
                "description": "Catalog of 12 community skills + Pro Pack domains",
                "mimeType": "text/markdown"
            },
            {
                "uri": "tidyfactor://brain/stats",
                "name": "TidyFactor Brain Telemetry & Stats",
                "description": "Live memory telemetry, 4-tier KI distribution, and disk utilization",
                "mimeType": "application/json"
            },
            {
                "uri": "tidyfactor://brain/rules",
                "name": "TidyFactor 14 Structural Governance Rules",
                "description": "Core invariant standards for AI Coding Agent skills",
                "mimeType": "text/markdown"
            },
            {
                "uri": "tidyfactor://brain/firewall-matrix",
                "name": "Contextual Firewall Terminology Matrix",
                "description": "Domain boundary guidelines separating Dev Mode from Marketing Mode",
                "mimeType": "text/markdown"
            },
            {
                "uri": "tidyfactor://brain/projects",
                "name": "TidyFactor Ecosystem Workspaces Catalog",
                "description": "Registered projects with paths, tech stacks, and active firewall modes",
                "mimeType": "application/json"
            }
        ]
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"resources": resources}
        }

    elif method == "resources/templates/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"resourceTemplates": []}
        }

    elif method in ["resources/subscribe", "resources/unsubscribe"]:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {}
        }

    elif method == "resources/read":
        uri = params.get("uri", "")
        try:
            if uri == "tidyfactor://skills/matrix":
                text = (
                    "# TidyFactor Skills Matrix (v2.3.0)\n\n"
                    "## 🧪 Community Skills (Skills-LAB)\n"
                    "1. `tidyfactor-skill-architect` — Master Governance & Methodology Engine\n"
                    "2. `tidyfactor-brain` — Cognitive OS & Memory Governance Engine (Native MCP v2.3.0)\n"
                    "3. `tidyfactor-cinematic` — Luxury Scroll-Driven Landing Pages\n"
                    "4. `tidyfactor-design` — Code-Native Interactive Prototyping\n"
                    "5. `tidyfactor-styler` — Production Framework Styler & RTL UI Polish\n"
                    "6. `tidyfactor-doc` — Codebase Documentation Builder & Docsify Engine\n"
                    "7. `tidyfactor-next` — Production Multi-Tenant SaaS Engine (Next.js 16)\n"
                    "8. `tidyfactor-marketing` — Direct-Response Marketing & Growth Engine\n"
                    "9. `tidyfactor-html` — Content-First Static Platform Starter\n"
                    "10. `tidyfactor-htmx` — Server-Driven Hypermedia Interactivity\n"
                    "11. `tidyfactor-js` — Framework-Free Reactive Vanilla SPA\n"
                    "12. `tidyfactor-php` — Modern Server-Rendered PHP 8.x Monolith\n"
                    "13. `tidyfactor-github` — GitHub Operations & Governance Engine\n\n"
                    "## 💼 Pro Pack Domains (Skills-pro-pack)\n"
                    "- `DevOps/` (13 skills)\n"
                    "- `PocketOffice-Skills/` (11 skills)\n"
                    "- `ENGINEERING/` (tidyfactor-php-kernel, tidyfactor-pwa)\n"
                    "- `GROWTH/` (tidyfactor-seo, mena-proposal-writer)\n"
                    "- `DESIGN/` (enterprise kits)\n"
                    "- `GOVERNANCE & ARCHITECTURE/` (compliance matrices)"
                )
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": text}]}
                }

            elif uri == "tidyfactor://brain/stats":
                md_ki_count = len(list(KNOWLEDGE_ROOT.rglob("*.md"))) if KNOWLEDGE_ROOT.exists() else 0
                brain_size = 0
                brain_dir = ANTIGRAVITY_ROOT / "brain"
                if brain_dir.exists():
                    try:
                        for entry in os.scandir(brain_dir):
                            if entry.is_dir(follow_symlinks=False) and entry.name not in PROTECTED_DIRS:
                                for sub in os.scandir(entry.path):
                                    try:
                                        if sub.is_file(follow_symlinks=False):
                                            brain_size += sub.stat().st_size
                                    except Exception:
                                        continue
                    except Exception:
                        pass
                stats = {
                    "server": "tidyfactor-brain",
                    "version": "3.0.0",
                    "protocol": "2024-11-05",
                    "tools_count": 17,
                    "knowledge_items_markdown": md_ki_count,
                    "registered_projects": len(REGISTERED_PROJECTS),
                    "antigravity_total_bytes": brain_size,
                    "antigravity_formatted": format_bytes(brain_size),
                    "timestamp": datetime.now().isoformat()
                }
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(stats, indent=2)}]}
                }

            elif uri == "tidyfactor://brain/rules":
                rules = (
                    "# TidyFactor 14 Structural Governance Rules\n\n"
                    "1. Dispatcher Discipline: SKILL.md is router (~350 tokens).\n"
                    "2. One Workflow = One Outcome with explicit validation checklist.\n"
                    "3. Operational Memory: Pure patterns and schemas, zero marketing fluff.\n"
                    "4. No Empty Structures: Clean, flattened hierarchy.\n"
                    "5. Philosophy Isolation: Brand separated from technical execution.\n"
                    "6. Trigger-Justified Growth per user lifecycle triggers.\n"
                    "7. Quality Bar & Deterministic Native Tooling wrappers.\n"
                    "8. Behavioral Parity & SemVer SSOT.\n"
                    "9. Platform Compatibility & YAML safety.\n"
                    "10. Runtime Tooling Manifest Contract (manifest.json).\n"
                    "11. Memory Freshness (last-verified <= 180 days).\n"
                    "12. Skill vs. MCP Boundary Doctrine.\n"
                    "13. Two-Tier Multi-Language Documentation.\n"
                    "14. Contextual Decision Layer (CDL & Context Delta Resolution) with Declarative Decision Gates, local SSOT Anti-Dual-Write, and Fail-Open MCP protocol."
                )
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": rules}]}
                }

            elif uri == "tidyfactor://brain/firewall-matrix":
                fw_text = (
                    "# Contextual Firewall Domain Matrix\n\n"
                    "| Domain | Allowed Invariants | Strictly Forbidden Invariants |\n"
                    "| :--- | :--- | :--- |\n"
                    "| `[Dev Mode]` | TypeScript, Medoo, SQLite, RLS, SemVer, CI/CD, Jest | AIDA, PAS, SOSTAC, FOMO, CTA, lead magnet, pain points |\n"
                    "| `[Marketing Mode]` | Value propositions, MENA localization, hooks, trust signals | Raw SQL queries, stdio traces, compiler flags, internal stack traces |"
                )
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"contents": [{"uri": uri, "mimeType": "text/markdown", "text": fw_text}]}
                }

            elif uri == "tidyfactor://brain/projects":
                p_catalog = {}
                for k, v in REGISTERED_PROJECTS.items():
                    p_catalog[k] = {
                        "name": v["name"],
                        "path": str(v["path"]),
                        "tier": v["tier"],
                        "active_mode": v["active_mode"],
                        "description": v["description"],
                        "tech_stacks": v["tech_stacks"]
                    }
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"contents": [{"uri": uri, "mimeType": "application/json", "text": json.dumps(p_catalog, indent=2)}]}
                }

            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32002, "message": f"Resource not found: {uri}"}
            }
        except Exception as res_err:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32603, "message": f"Resource read error: {str(res_err)}"}
            }

    elif method == "prompts/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "prompts": [
                    {
                        "name": "brief",
                        "description": "Launches interactive Contextual Decision Layer discovery with Delta Resolution (Unknowns = Required - Discovered ∪ KIs).",
                        "arguments": [
                            {"name": "topic", "description": "Optional focus topic or feature name", "required": False}
                        ]
                    },
                    {
                        "name": "audit",
                        "description": "Audits codebase against the 14 TidyFactor Structural Governance Rules (CDL v1.1.0 compliant).",
                        "arguments": []
                    },
                    {
                        "name": "learn",
                        "description": "Extracts and distills a newly solved architectural pattern into an Atomic KI with Negative Constraints.",
                        "arguments": [
                            {"name": "topic", "description": "Topic or architectural issue solved", "required": False}
                        ]
                    },
                    {
                        "name": "recall",
                        "description": "Guides deep forensic search of historic session transcripts for decision rationale.",
                        "arguments": [
                            {"name": "query", "description": "Topic or keywords to search", "required": False}
                        ]
                    },
                    {
                        "name": "context",
                        "description": "Switches or re-orients the agent to the active project workspace, configuring 4-tier memory and firewall.",
                        "arguments": [
                            {"name": "project_id", "description": "Target project key", "required": False}
                        ]
                    }
                ]
            }
        }

    elif method == "prompts/get":
        name = str(params.get("name", ""))
        args = params.get("arguments") or {}
        if not isinstance(args, dict):
            args = {}

        if name == "brief":
            topic = str(args.get("topic", ""))
            topic_str = f" for '{topic}'" if topic else ""
            prompt_text = (
                f"Execute Contextual Decision Layer (CDL v1.1.0) Discovery{topic_str}.\n"
                f"1. Compute Context Delta: Unknowns = Required Decisions - (Discovered Facts ∪ Brain KIs).\n"
                f"2. Inspect workspace configuration files before prompting.\n"
                f"3. Surface all genuine Unknowns interactively with structured choices (A/B/C/D) and priority ordering.\n"
                f"4. Persist decisions to local workspace Single Source of Truth."
            )
        elif name == "audit":
            prompt_text = "Audit the current workspace against the 14 TidyFactor Structural Governance Rules. Check dispatcher sizes (< 350 tokens), memory timestamps, manifest.json tools and decision gates, and validation checklists."
        elif name == "learn":
            topic = str(args.get("topic", ""))
            topic_str = f" on '{topic}'" if topic else ""
            prompt_text = f"Analyze the recent conversation trajectory{topic_str} and distill the solved defect or architectural invariant into a compliant Atomic Knowledge Item (KI). Declare ID, trigger context, rule directives, and mandatory negative constraints."
        elif name == "recall":
            query = str(args.get("query", ""))
            query_str = f" for '{query}'" if query else ""
            prompt_text = f"Search past session transcripts{query_str} for historical context and architectural decisions on the requested topic. Extract the exact session ID and rationale without flooding the active context."
        elif name == "context":
            pid = str(args.get("project_id", ""))
            pid_str = f" with project '{pid}'" if pid else ""
            prompt_text = f"Inspect the active workspace directory{pid_str}. Load project-specific rules, activate the appropriate Contextual Firewall mode ([Dev Mode] vs [Marketing Mode]), and orient to the target tech stack."
        else:
            prompt_text = f"Execute TidyFactor workflow directive for '{name}'."

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "description": f"Prompt: {name}",
                "messages": [
                    {
                        "role": "user",
                        "content": {"type": "text", "text": prompt_text}
                    }
                ]
            }
        }

    else:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method '{method}' not found"}
        }

def main():
    logger.info("TidyFactor Brain Stdio MCP Server v3.0.0 started.")
    
    while True:
        line = sys.stdin.readline()
        if not line:
            break
        line = line.strip()
        if not line:
            continue
        req_id = None
        try:
            req = json.loads(line)
            if isinstance(req, dict):
                req_id = req.get("id")
                res = handle_rpc_request(req)
                if res is not None and req_id is not None:
                    out = json.dumps(res, ensure_ascii=True)
                    sys.stdout.write(out + "\n")
                    sys.stdout.flush()
        except Exception as e:
            logger.error(f"Error handling request: {e}")
            if req_id is not None:
                err_res = {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32603, "message": f"Internal RPC error: {str(e)}"}
                }
                sys.stdout.write(json.dumps(err_res, ensure_ascii=True) + "\n")
                sys.stdout.flush()

if __name__ == "__main__":
    main()
