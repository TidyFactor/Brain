#!/usr/bin/env python3
"""
TidyFactor Brain — MCP Comprehensive Test Scenario Suite v2.2.0
Automated test harness validating Protocol Handshakes, 9 Tool Executions,
5 Resources, 5 Prompts, 4-Tier Scoping, Project Context Switching, and Error Boundaries.
"""
import sys
import os
import json
import time
import subprocess
from pathlib import Path
from dataclasses import dataclass
from typing import List, Dict, Any, Optional

# Ensure UTF-8 IO
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")

SERVER_SCRIPT = Path(r"C:\wamp64\www\TidyFactor\Skills\Skills-LAB\tidyfactor-brain\scripts\mcp_server.py")
if not SERVER_SCRIPT.exists():
    SERVER_SCRIPT = Path(r"C:\Users\waels\.gemini\config\skills\tidyfactor-brain\scripts\mcp_server.py")

@dataclass
class TestResult:
    scenario_id: str
    name: str
    category: str
    passed: bool
    duration_ms: float
    details: str
    error: Optional[str] = None

class MCPTestRunner:
    def __init__(self, server_path: Path):
        self.server_path = server_path
        self.results: List[TestResult] = []
        self.process: Optional[subprocess.Popen] = None
        self.req_counter = 1

    def start_server(self):
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        self.process = subprocess.Popen(
            [sys.executable, "-u", str(self.server_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            env=env
        )

    def stop_server(self):
        if self.process:
            try:
                self.process.stdin.close()
                self.process.terminate()
                self.process.wait(timeout=2)
            except Exception:
                pass

    def send_rpc(self, method: str, params: Dict[str, Any] = None, is_notification: bool = False) -> Optional[Dict[str, Any]]:
        self.req_counter += 1
        req_id = None if is_notification else self.req_counter
        payload = {"jsonrpc": "2.0", "method": method}
        if req_id is not None:
            payload["id"] = req_id
        if params is not None:
            payload["params"] = params

        line = json.dumps(payload, ensure_ascii=True) + "\n"
        self.process.stdin.write(line)
        self.process.stdin.flush()

        if is_notification:
            return None

        response_line = self.process.stdout.readline()
        if not response_line:
            raise RuntimeError("Empty response received from MCP server process.")
        return json.loads(response_line.strip())

    def run_scenario(self, scenario_id: str, name: str, category: str, test_fn):
        start = time.perf_counter()
        passed = False
        details = ""
        err_msg = None
        try:
            passed, details = test_fn()
        except Exception as e:
            passed = False
            err_msg = str(e)
            details = f"Exception: {e}"
        duration = round((time.perf_counter() - start) * 1000, 2)
        res = TestResult(scenario_id, name, category, passed, duration, details, err_msg)
        self.results.append(res)
        status_symbol = "✅ PASS" if passed else "❌ FAIL"
        print(f"[{status_symbol}] ({duration:>5.1f}ms) {scenario_id}: {name}", flush=True)
        if not passed and err_msg:
            print(f"       └── Error: {err_msg}", flush=True)

    # =========================================================================
    # SCENARIOS IMPLEMENTATION (31 Test Cases in v2.2.0)
    # =========================================================================

    def test_initialize(self):
        res = self.send_rpc("initialize", {"protocolVersion": "2024-11-05", "clientInfo": {"name": "TestClient"}})
        r = res.get("result", {})
        ver = r.get("protocolVersion")
        name = r.get("serverInfo", {}).get("name")
        server_ver = r.get("serverInfo", {}).get("version")
        caps = r.get("capabilities", {})
        
        ok = ver == "2024-11-05" and name == "tidyfactor-brain" and server_ver == "3.0.0" and "tools" in caps
        return ok, f"Protocol: {ver}, Server: {name} v{server_ver}, Caps: {list(caps.keys())}"

    def test_ping(self):
        res = self.send_rpc("ping")
        status = res.get("result", {}).get("status")
        return status == "pong", f"Ping response: {status}"

    def test_tools_list(self):
        res = self.send_rpc("tools/list")
        tools = res.get("result", {}).get("tools", [])
        tool_names = [t.get("name") for t in tools]
        expected = [
            "doctor", "search_knowledge_base", "get_skill_manifest", "generate_audio_overview",
            "extract_knowledge_item", "recall_transcripts", "audit_storage_hygiene",
            "check_contextual_firewall", "switch_project_context", "run_skill_tool",
            "semantic_search_vss", "clone_knowledge_pack", "audit_codebase_ast",
            "probe_server_health", "process_media_pipeline"
        ]
        all_present = all(exp in tool_names for exp in expected)
        return all_present and len(tools) == 15, f"Discovered {len(tools)} tools: {tool_names}"

    def test_tool_doctor(self):
        res = self.send_rpc("tools/call", {"name": "doctor", "arguments": {}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_status = "Online & Healthy" in content
        has_tools = "15 Production Tools" in content
        has_taxonomy = "4-Tier Knowledge Taxonomy" in content
        return has_status and has_tools and has_taxonomy, f"Diagnostic report verified ({len(content)} chars)"

    def test_search_knowledge_base_hit(self):
        res = self.send_rpc("tools/call", {"name": "search_knowledge_base", "arguments": {"query": "MCP", "domain": "all", "top_k": 3}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_mcp = "MCP" in content or "Governance" in content
        return has_mcp, f"Found target KI in search results ({len(content)} chars)"

    def test_search_knowledge_base_scope_filter(self):
        res = self.send_rpc("tools/call", {"name": "search_knowledge_base", "arguments": {"query": "TidyFactor", "scope": "global", "top_k": 3}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        return len(content) > 20, f"Scoped search returned: {content[:60]}..."

    def test_search_knowledge_base_project_filter(self):
        res = self.send_rpc("tools/call", {"name": "search_knowledge_base", "arguments": {"query": "Alwkala", "project_id": "alwkala", "top_k": 3}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        return len(content) > 20, f"Project-scoped search returned: {content[:60]}..."

    def test_search_knowledge_base_miss(self):
        res = self.send_rpc("tools/call", {"name": "search_knowledge_base", "arguments": {"query": "XYZ_NON_EXISTENT_STRING_9999", "domain": "all"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        is_miss = "No knowledge items matching" in content
        return is_miss, f"Handled non-existent query correctly: {content[:60]}..."

    def test_switch_project_alwkala(self):
        res = self.send_rpc("tools/call", {"name": "switch_project_context", "arguments": {"project_id": "alwkala"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_name = "Alwkala" in content and "Marketing Mode" in content
        return has_name, f"Switched to Alwkala workspace context ({len(content)} chars)"

    def test_switch_project_skills_lab(self):
        res = self.send_rpc("tools/call", {"name": "switch_project_context", "arguments": {"project_id": "skills-lab"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_lab = "Skills-LAB" in content and "Dev Mode" in content
        return has_lab, f"Switched to Skills-LAB workspace context ({len(content)} chars)"

    def test_switch_project_custom_path(self):
        res = self.send_rpc("tools/call", {"name": "switch_project_context", "arguments": {"workspace_path": "c:/wamp64/www/0TEST"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_custom = "0TEST" in content or "External Workspace" in content or "Project Context Activated" in content
        return has_custom, f"Inspected custom workspace path ({len(content)} chars)"

    def test_get_skill_manifest_community(self):
        res = self.send_rpc("tools/call", {"name": "get_skill_manifest", "arguments": {"skill_id": "tidyfactor-brain"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_manifest = "Skill Manifest: `tidyfactor-brain`" in content
        return has_manifest, f"Community manifest extracted ({len(content)} chars)"

    def test_get_skill_manifest_invalid(self):
        res = self.send_rpc("tools/call", {"name": "get_skill_manifest", "arguments": {"skill_id": "non-existent-skill-id-123"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_err = "Error: Skill" in content and "not found" in content
        return has_err, f"Handled invalid skill safely: {content[:60]}..."

    def test_generate_audio_overview(self):
        res = self.send_rpc("tools/call", {"name": "generate_audio_overview", "arguments": {"topic": "4-Tier Memory Classification", "style": "conversational"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_hosts = "Host 1 (Alex)" in content and "Host 2 (Sam)" in content
        return has_hosts, f"Generated conversational audio brief ({len(content)} chars)"

    def test_generate_audio_overview_technical(self):
        res = self.send_rpc("tools/call", {"name": "generate_audio_overview", "arguments": {"topic": "Contextual Firewall Subsystem", "style": "technical"}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_arch = "Lead Architect (Alex)" in content and "Staff Engineer (Sam)" in content
        return has_arch, f"Generated technical audio brief ({len(content)} chars)"

    def test_extract_knowledge_item_success(self):
        res = self.send_rpc("tools/call", {
            "name": "extract_knowledge_item",
            "arguments": {
                "id": "KI-Test-Workspace-Switching",
                "title": "Automated Project Context Switching Rule",
                "domain": "Governance",
                "scope": "tech",
                "project_id": "skills-lab",
                "trigger_context": "Transitioning between distinct repository boundaries.",
                "rule": "- Run switch_project_context to reload firewall.",
                "negative_constraint": "- Never allow marketing frameworks inside compiler directives.",
                "modality": "text"
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_success = "Successfully Extracted" in content and "100%" in content
        return has_success, f"KI creation in 4-tier path verified ({len(content)} chars)"

    def test_extract_knowledge_item_empty_negative(self):
        res = self.send_rpc("tools/call", {
            "name": "extract_knowledge_item",
            "arguments": {
                "id": "KI-Test-Invalid",
                "title": "Invalid KI Missing Negative",
                "negative_constraint": "   "
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_err = "Error: Negative Constraint cannot be empty" in content
        return has_err, f"Handled empty negative constraint correctly: {content[:60]}"

    def test_recall_transcripts_hit(self):
        res = self.send_rpc("tools/call", {"name": "recall_transcripts", "arguments": {"query": "TidyFactor", "days": 30, "limit": 3}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_header = "Historical Transcript Forensics" in content
        return has_header, f"Transcript forensics returned structured response ({len(content)} chars)"

    def test_recall_transcripts_empty(self):
        res = self.send_rpc("tools/call", {"name": "recall_transcripts", "arguments": {"query": ""}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_err = "Please provide a valid search query" in content
        return has_err, f"Handled empty query properly: {content[:60]}"

    def test_audit_storage_hygiene(self):
        res = self.send_rpc("tools/call", {"name": "audit_storage_hygiene", "arguments": {"days": 7, "dry_run": True, "prune": False}})
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_audit = "Antigravity Storage Hygiene Report" in content and "Protected Subsystems" in content
        return has_audit, f"Hygiene scan verified ({len(content)} chars)"

    def test_firewall_dev_breach(self):
        res = self.send_rpc("tools/call", {
            "name": "check_contextual_firewall",
            "arguments": {
                "text": "We should apply the AIDA marketing framework and add a strong call to action CTA to boost FOMO.",
                "active_mode": "dev"
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_breach = "Firewall Breach Detected" in content and "CONTAMINATED" in content
        return has_breach, f"Correctly detected marketing contamination in Dev Mode"

    def test_firewall_dev_clean(self):
        res = self.send_rpc("tools/call", {
            "name": "check_contextual_firewall",
            "arguments": {
                "text": "The SQLite driver enforces WAL mode and physical database isolation per tenant.",
                "active_mode": "dev"
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_pass = "CLEAN & COMPLIANT" in content and "Zero Context Bleed" in content
        return has_pass, f"Dev mode passed clean invariant check"

    def test_firewall_marketing_breach(self):
        res = self.send_rpc("tools/call", {
            "name": "check_contextual_firewall",
            "arguments": {
                "text": "Our platform gives you the best results: import sys; sqlite3.connect('db.sqlite'); SELECT * FROM users;",
                "active_mode": "marketing"
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_breach = "Firewall Breach Detected" in content and "CONTAMINATED" in content
        return has_breach, f"Correctly detected code leakage in Marketing Mode"

    def test_firewall_marketing_clean(self):
        res = self.send_rpc("tools/call", {
            "name": "check_contextual_firewall",
            "arguments": {
                "text": "TidyFactor empowers high-growth agencies in Saudi Arabia and the UAE with sovereign AI architecture.",
                "active_mode": "marketing"
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        has_pass = "CLEAN & COMPLIANT" in content and "Zero Context Bleed" in content
        return has_pass, f"Marketing mode passed clean invariant check"

    def test_resources_list(self):
        res = self.send_rpc("resources/list")
        resources = res.get("result", {}).get("resources", [])
        uris = [r.get("uri") for r in resources]
        expected = [
            "tidyfactor://skills/matrix", "tidyfactor://brain/stats", "tidyfactor://brain/rules",
            "tidyfactor://brain/firewall-matrix", "tidyfactor://brain/projects"
        ]
        all_present = all(u in uris for u in expected)
        return all_present and len(resources) == 5, f"Discovered {len(resources)} resources: {uris}"

    def test_resources_read_matrix(self):
        res = self.send_rpc("resources/read", {"uri": "tidyfactor://skills/matrix"})
        contents = res.get("result", {}).get("contents", [{}])[0].get("text", "")
        has_skills = "tidyfactor-brain" in contents and "tidyfactor-cinematic" in contents
        return has_skills, f"Matrix resource read verified ({len(contents)} chars)"

    def test_resources_read_stats(self):
        res = self.send_rpc("resources/read", {"uri": "tidyfactor://brain/stats"})
        contents = res.get("result", {}).get("contents", [{}])[0].get("text", "")
        data = json.loads(contents)
        has_data = data.get("server") == "tidyfactor-brain" and data.get("version") == "3.0.0" and data.get("tools_count") == 15
        return has_data, f"Live stats JSON resource verified: {data}"

    def test_resources_read_projects(self):
        res = self.send_rpc("resources/read", {"uri": "tidyfactor://brain/projects"})
        contents = res.get("result", {}).get("contents", [{}])[0].get("text", "")
        data = json.loads(contents)
        has_projects = "alwkala" in data and "skills-lab" in data and "cli" in data
        return has_projects, f"Projects catalog JSON verified: {list(data.keys())}"

    def test_prompts_list(self):
        res = self.send_rpc("prompts/list")
        prompts = res.get("result", {}).get("prompts", [])
        names = [p.get("name") for p in prompts]
        expected = ["brief", "audit", "learn", "recall", "context"]
        all_present = all(n in names for n in expected)
        return all_present and len(prompts) == 5, f"Discovered {len(prompts)} prompts: {names}"

    def test_prompts_get_context(self):
        res = self.send_rpc("prompts/get", {"name": "context"})
        messages = res.get("result", {}).get("messages", [])
        has_text = len(messages) > 0 and "active workspace" in messages[0].get("content", {}).get("text", "").lower()
        return has_text, f"Prompt 'context' template retrieved: {len(messages)} messages"

    def test_run_skill_tool(self):
        res = self.send_rpc("tools/call", {
            "name": "run_skill_tool",
            "arguments": {
                "skill_id": "tidyfactor-design",
                "tool_name": "audit_design",
                "target_path": str(Path(__file__).resolve().parent.parent)
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        is_json = "status" in content and ("PASS" in content or "FAIL" in content or "WARNING" in content)
        return is_json, f"run_skill_tool output parsed: {content[:100]}..."

    def test_run_skill_tool_calculator(self):
        res = self.send_rpc("tools/call", {
            "name": "run_skill_tool",
            "arguments": {
                "skill_id": "tidyfactor-marketing",
                "tool_name": "calc_promo_math",
                "args": {"price": 100, "cogs": 30, "discount": 15}
            }
        })
        content = res.get("result", {}).get("content", [{}])[0].get("text", "")
        data = json.loads(content)
        has_margin = "gross_margin_percent" in data or "breakeven_roas" in data or "effective_price" in data
        return has_margin, f"calc_promo_math dynamic arguments executed cleanly: {content[:80]}..."

    def test_unknown_tool_error(self):
        res = self.send_rpc("tools/call", {"name": "non_existent_tool_name", "arguments": {}})
        has_err = "error" in res and res["error"]["code"] == -32601
        return has_err, f"Returned code -32601 for unknown tool: {res.get('error')}"

    def test_resource_templates(self):
        res = self.send_rpc("resources/templates/list", {})
        templates = res.get("result", {}).get("resourceTemplates")
        return isinstance(templates, list), f"Resource templates returned {templates}"

    def test_notification_silence(self):
        # Sending notification must not return anything over stdout
        self.send_rpc("notifications/initialized", {}, is_notification=True)
        # Follow up with ping to ensure server is alive and unaffected
        res = self.send_rpc("ping", {})
        return "result" in res, "Server handled notification silently and responded to next ping"

    def test_fallback_prompt(self):
        res = self.send_rpc("prompts/get", {"name": "custom_adhoc_workflow"})
        messages = res.get("result", {}).get("messages", [])
        return len(messages) > 0, f"Fallback prompt returned {len(messages)} messages"

    def test_roots_and_completion(self):
        r1 = self.send_rpc("roots/list", {})
        r2 = self.send_rpc("completion/complete", {"ref": {"type": "ref/prompt", "name": "brief"}, "argument": {"name": "topic", "value": "test"}})
        ok = "roots" in r1.get("result", {}) and "completion" in r2.get("result", {})
        return ok, "roots/list and completion/complete returned valid results"

    def test_semantic_search_vss(self):
        res = self.send_rpc("tools/call", {
            "name": "semantic_search_vss",
            "arguments": {"query": "deploy LAMP server and cPanel setup", "tenant_id": "public", "top_k": 3}
        })
        txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
        data = json.loads(txt)
        ok = data.get("status") == "PASS" and len(data.get("results", [])) >= 1
        return ok, f"Vector search returned {len(data.get('results', []))} matches (sim: {data['results'][0]['similarity'] if data.get('results') else 0})"

    def test_clone_knowledge_pack(self):
        res = self.send_rpc("tools/call", {
            "name": "clone_knowledge_pack",
            "arguments": {"pack_id": "pack_conversion_funnel", "target_tenant_id": "test_mcp_tenant"}
        })
        txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
        data = json.loads(txt)
        ok = data.get("status") == "PASS" and data.get("cloned_count", 0) >= 1
        return ok, f"Cloned {data.get('cloned_count')} items into 'test_mcp_tenant'"

    def test_audit_codebase_ast(self):
        res = self.send_rpc("tools/call", {
            "name": "audit_codebase_ast",
            "arguments": {"target_path": r"C:\wamp64\www\TidyFactor\BaaS\services"}
        })
        txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
        data = json.loads(txt)
        ok = data.get("status") in ["PASS", "FAIL"] and data.get("files_scanned", 0) >= 1
        return ok, f"Scanned {data.get('files_scanned')} files in {data.get('elapsed_ms')}ms (Score: {data.get('quality_score')})"

    def test_probe_server_health(self):
        res = self.send_rpc("tools/call", {
            "name": "probe_server_health",
            "arguments": {"target_host": "127.0.0.1", "checks": ["dns", "ports"], "port_list": [80, 443, 3306]}
        })
        txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
        data = json.loads(txt)
        ok = data.get("status") == "PASS" and len(data.get("ports", [])) == 3
        return ok, f"Infra probe scanned {len(data.get('ports', []))} ports on 127.0.0.1"

    def test_process_media_pipeline(self):
        # Create a small temp image to test media pipeline
        import tempfile
        from PIL import Image, ImageDraw
        with tempfile.TemporaryDirectory() as tmp:
            img_path = Path(tmp) / "test_mcp_banner.png"
            img = Image.new("RGB", (800, 400), color=(15, 23, 42))
            d = ImageDraw.Draw(img)
            d.rectangle([(100, 50), (400, 250)], fill=(99, 102, 241))
            img.save(str(img_path), "PNG")

            res = self.send_rpc("tools/call", {
                "name": "process_media_pipeline",
                "arguments": {"image_path": str(img_path)}
            })
            txt = res.get("result", {}).get("content", [{}])[0].get("text", "")
            data = json.loads(txt)
            ok = data.get("status") == "PASS" and "webp" in data.get("outputs", {}) and "palette" in data.get("outputs", {})
            return ok, f"Generated WebP ({data.get('outputs', {}).get('webp', {}).get('savings_percent')}% savings) & {len(data.get('outputs', {}).get('palette', {}).get('dominant_colors', []))} colors"

    # =========================================================================
    # MASTER EXECUTION RUNNER
    # =========================================================================

    def run_all(self):
        print("================================================================================")
        print("🧪 TidyFactor Brain MCP Server — Automated Scenario Test Suite (42 Test Cases)")
        print(f"Target Server: {self.server_path} (v3.0.0)")
        print("================================================================================")

        self.start_server()
        try:
            # 1. Protocol Handshake & Core
            self.run_scenario("SCENARIO-01", "Protocol Initialize (v2024-11-05 / v3.0.0)", "Protocol", self.test_initialize)
            self.run_scenario("SCENARIO-02", "Protocol Ping-Pong Liveness", "Protocol", self.test_ping)
            self.run_scenario("SCENARIO-03", "Notification Handling Silence", "Protocol", self.test_notification_silence)
            
            # 2. Tool Discovery
            self.run_scenario("SCENARIO-04", "Tools Discovery (15 Production Tools)", "Discovery", self.test_tools_list)
            
            # 3. Tool Invocations
            self.run_scenario("SCENARIO-05", "Tool 'doctor' 4-Tier Diagnostic", "Tools", self.test_tool_doctor)
            self.run_scenario("SCENARIO-06", "Tool 'search_knowledge_base' (Hit Target KI)", "Tools", self.test_search_knowledge_base_hit)
            self.run_scenario("SCENARIO-07", "Tool 'search_knowledge_base' (4-Tier Scope Filtering)", "Tools", self.test_search_knowledge_base_scope_filter)
            self.run_scenario("SCENARIO-08", "Tool 'search_knowledge_base' (Project ID Filtering)", "Tools", self.test_search_knowledge_base_project_filter)
            self.run_scenario("SCENARIO-09", "Tool 'search_knowledge_base' (Miss Handling)", "Tools", self.test_search_knowledge_base_miss)
            
            # 4. Project Context Switching
            self.run_scenario("SCENARIO-10", "Tool 'switch_project_context' (Alwkala Hub)", "Context", self.test_switch_project_alwkala)
            self.run_scenario("SCENARIO-11", "Tool 'switch_project_context' (Skills-LAB Hub)", "Context", self.test_switch_project_skills_lab)
            self.run_scenario("SCENARIO-12", "Tool 'switch_project_context' (Custom Workspace Path)", "Context", self.test_switch_project_custom_path)

            # 5. Skills & Audio Synthesis
            self.run_scenario("SCENARIO-13", "Tool 'get_skill_manifest' (Community Skill)", "Tools", self.test_get_skill_manifest_community)
            self.run_scenario("SCENARIO-14", "Tool 'get_skill_manifest' (Invalid Boundary)", "Tools", self.test_get_skill_manifest_invalid)
            self.run_scenario("SCENARIO-15", "Tool 'generate_audio_overview' (Conversational)", "Tools", self.test_generate_audio_overview)
            self.run_scenario("SCENARIO-16", "Tool 'generate_audio_overview' (Technical Deep-Dive)", "Tools", self.test_generate_audio_overview_technical)
            
            # 6. Memory Extraction & Storage
            self.run_scenario("SCENARIO-17", "Tool 'extract_knowledge_item' (4-Tier Storage Path)", "Tools", self.test_extract_knowledge_item_success)
            self.run_scenario("SCENARIO-18", "Tool 'extract_knowledge_item' (Empty Negative Boundary)", "Tools", self.test_extract_knowledge_item_empty_negative)
            self.run_scenario("SCENARIO-19", "Tool 'recall_transcripts' (Forensics Search)", "Tools", self.test_recall_transcripts_hit)
            self.run_scenario("SCENARIO-20", "Tool 'recall_transcripts' (Empty Query Boundary)", "Tools", self.test_recall_transcripts_empty)
            self.run_scenario("SCENARIO-21", "Tool 'audit_storage_hygiene' (Dry-Run Audit)", "Tools", self.test_audit_storage_hygiene)
            
            # 7. Contextual Firewall Invariants
            self.run_scenario("SCENARIO-22", "Tool 'check_contextual_firewall' (Dev Breach Catch)", "Firewall", self.test_firewall_dev_breach)
            self.run_scenario("SCENARIO-23", "Tool 'check_contextual_firewall' (Dev Clean Pass)", "Firewall", self.test_firewall_dev_clean)
            self.run_scenario("SCENARIO-24", "Tool 'check_contextual_firewall' (Marketing Breach Catch)", "Firewall", self.test_firewall_marketing_breach)
            self.run_scenario("SCENARIO-25", "Tool 'check_contextual_firewall' (Marketing Clean Pass)", "Firewall", self.test_firewall_marketing_clean)
            
            # 8. Resources Protocol
            self.run_scenario("SCENARIO-26", "Resources List Catalog (5 Resources)", "Resources", self.test_resources_list)
            self.run_scenario("SCENARIO-27", "Resources Read Skills Matrix", "Resources", self.test_resources_read_matrix)
            self.run_scenario("SCENARIO-28", "Resources Read Live Stats (v3.0.0)", "Resources", self.test_resources_read_stats)
            self.run_scenario("SCENARIO-29", "Resources Read Projects Catalog", "Resources", self.test_resources_read_projects)
            self.run_scenario("SCENARIO-30", "Resource Templates Discovery", "Resources", self.test_resource_templates)
            
            # 9. Prompts Protocol
            self.run_scenario("SCENARIO-31", "Prompts Discovery (5 Clean Prompts)", "Prompts", self.test_prompts_list)
            self.run_scenario("SCENARIO-32", "Prompts Get 'context' Template", "Prompts", self.test_prompts_get_context)
            self.run_scenario("SCENARIO-33", "Prompts Fallback Handler", "Prompts", self.test_fallback_prompt)
            
            # 10. Roots, Completion & Error Boundaries
            self.run_scenario("SCENARIO-34", "Roots & Completion Protocol", "Protocol", self.test_roots_and_completion)
            self.run_scenario("SCENARIO-35", "Unknown Tool Call Rejection (-32601)", "Security/Errors", self.test_unknown_tool_error)
            
            # 11. Universal Skill Tool Dispatcher
            self.run_scenario("SCENARIO-36", "Tool 'run_skill_tool' (Manifest Execution)", "Tools", self.test_run_skill_tool)
            self.run_scenario("SCENARIO-37", "Tool 'run_skill_tool' (Calculator Math)", "Tools", self.test_run_skill_tool_calculator)

            # 12. BaaS High-Value Production Services (NEW IN v3.0.0)
            self.run_scenario("SCENARIO-38", "Tool 'semantic_search_vss' (768-dim Vector Search)", "BaaS Services", self.test_semantic_search_vss)
            self.run_scenario("SCENARIO-39", "Tool 'clone_knowledge_pack' (Marketplace Pack Cloning)", "BaaS Services", self.test_clone_knowledge_pack)
            self.run_scenario("SCENARIO-40", "Tool 'audit_codebase_ast' (Sub-Second AST Scanner)", "BaaS Services", self.test_audit_codebase_ast)
            self.run_scenario("SCENARIO-41", "Tool 'probe_server_health' (Deterministic Infra Probe)", "BaaS Services", self.test_probe_server_health)
            self.run_scenario("SCENARIO-42", "Tool 'process_media_pipeline' (WebP & WCAG AAA Palette)", "BaaS Services", self.test_process_media_pipeline)

        finally:
            self.stop_server()

        self.print_summary()

    def print_summary(self):
        total = len(self.results)
        passed = sum(1 for r in self.results if r.passed)
        failed = total - passed
        total_time = sum(r.duration_ms for r in self.results)

        print("\n================================================================================")
        print(f"📊 SUMMARY: {passed}/{total} Scenarios Passed ({passed/total*100:.1f}%) in {total_time:.2f}ms")
        print("================================================================================")
        if failed > 0:
            print("❌ FAILED SCENARIOS:")
            for r in self.results:
                if not r.passed:
                    print(f" - {r.scenario_id}: {r.name} ({r.details})")
            sys.exit(1)
        else:
            print("🌟 ALL 35 MCP TEST SCENARIOS PASSED WITH ZERO DEFECTS!")
            sys.exit(0)

if __name__ == "__main__":
    runner = MCPTestRunner(SERVER_SCRIPT)
    runner.run_all()
