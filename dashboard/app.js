/**
 * TidyFactor Brain MCP Visual Dashboard Controller v2.2.0
 * Pure Vanilla ES Module — Zero build step, reactive client simulator & diagnostic suite.
 * Supports 4-Tier Memory Classification and Sovereign Workspace Switching.
 */

// Registered Workspaces Catalog
const REGISTERED_PROJECTS = {
  "all": {
    id: "all",
    name: "All Workspace Hubs",
    icon: "🌐",
    path: "c:\\wamp64\\www\\*",
    tier: "Full Ecosystem Overview",
    active_mode: "dev",
    description: "Global view across all 6 TidyFactor workspaces with unified 4-Tier memory search.",
    firewall_rules: "Zero Context Bleed Invariant across all domain repositories.",
    tech_stacks: ["Python", "Node.js", "PHP", "TypeScript", "Next.js", "SQLite"]
  },
  "alwkala": {
    id: "alwkala",
    name: "Alwkala (الوكالة)",
    icon: "🤝",
    path: "c:\\wamp64\\www\\Alwkala",
    tier: "Agency & Product Foundry",
    active_mode: "marketing",
    description: "MENA client solutions, Arabic copywriting, conversion engines, and digital agency products powered by TidyFactor.",
    firewall_rules: "Marketing & Arabic copywriting focus. Internal code syntax must not leak into client-facing copy.",
    tech_stacks: ["PHP", "Next.js", "Vanilla JS", "Tailwind/Vanilla CSS", "Arabic RTL"]
  },
  "skills-lab": {
    id: "skills-lab",
    name: "TidyFactor Skills-LAB",
    icon: "🧪",
    path: "c:\\wamp64\\www\\TidyFactor\\Skills\\Skills-LAB",
    tier: "Core Community Skills (12 Skills)",
    active_mode: "dev",
    description: "12 official public community AI agent skills (Apache-2.0) with strict SemVer and 5-way ecosystem synchronization.",
    firewall_rules: "Strict Dev Mode. Marketing frameworks (AIDA/FOMO) strictly forbidden in code and architecture docs.",
    tech_stacks: ["Python 3.10+", "Node.js (ESM)", "JSON-RPC 2.0 (MCP)", "Markdown", "PowerShell"]
  },
  "skills-pro-pack": {
    id: "skills-pro-pack",
    name: "Skills Pro Pack",
    icon: "💼",
    path: "c:\\wamp64\\www\\TidyFactor\\Skills\\Skills-pro-pack",
    tier: "Enterprise & Domain Packs",
    active_mode: "devops",
    description: "Enterprise DevOps, PocketOffice automation, private commercial engines, and security audit matrices.",
    firewall_rules: "DevOps & Infrastructure focus. Strict privacy: never publish Pro skills to public NPM.",
    tech_stacks: ["Docker", "cPanel/WHM", "LAMP", "CI/CD", "Security/CSF", "MariaDB/Postgres"]
  },
  "cli": {
    id: "cli",
    name: "TidyFactor CLI Engine",
    icon: "💻",
    path: "c:\\wamp64\\www\\TidyFactor\\CLI\\TidyFactor CLI",
    tier: "Master CLI & Umbrella Engine",
    active_mode: "dev",
    description: "Master CLI distribution engine (@tidyfactor/cli on NPM) and multi-agent installer hub.",
    firewall_rules: "Strict Dev Mode. Zero runtime dependencies, portable Node.js execution.",
    tech_stacks: ["Node.js", "TypeScript/JS", "NPM Registry", "CLI Args Parser", "GitHub Releases API"]
  },
  "baas": {
    id: "baas",
    name: "BaaS & Brain Storage",
    icon: "🏢",
    path: "c:\\wamp64\\www\\TidyFactor\\BaaS",
    tier: "Backend & Tenant Brains",
    active_mode: "dev",
    description: "Tenant SQLite brain storage, pre-computed vector indexing, knowledge item synchronization.",
    firewall_rules: "Strict physical DB isolation. WAL mode pragmas and per-tenant zero-data-bleed contracts.",
    tech_stacks: ["SQLite 3", "Python", "Medoo", "JSON-RPC", "FastAPI/Flight"]
  },
  "website": {
    id: "website",
    name: "Website v3 & Docs",
    icon: "🌐",
    path: "c:\\wamp64\\www\\TidyFactor\\TidyFactor-website",
    tier: "Public Web Hub & API Registry",
    active_mode: "dev",
    description: "Official website v3, self-hosted API registry (/api/v1/*), and dual-language technical documentation.",
    firewall_rules: "Strict bilingual parity (Arabic/English), fast static rendering, luxury aesthetic.",
    tech_stacks: ["HTML5/CSS3", "JavaScript ESM", "Docsify/MkDocs", "REST API v1"]
  }
};

let activeWorkspaceId = "skills-lab";
let activeScopeFilter = "all";
let activeProjectFilter = "all";

// Tools Definitions & Default Payloads (9 Tools in v2.2.0)
const TOOLS_METADATA = {
  doctor: {
    description: "Runs deep diagnostic check on TidyFactor Brain, 4-Tier Knowledge Taxonomy, SQLite storage, and Skills Catalog.",
    schema: {},
    defaultParams: {}
  },
  search_knowledge_base: {
    description: "Searches global Knowledge Items (KIs) and local Brain memory by keyword, 4-tier scope (global, tech, project), or project_id.",
    schema: {
      query: { type: "string", default: "MCP" },
      scope: { type: "select", options: ["all", "global", "tech", "project"], default: "all" },
      project_id: { type: "select", options: ["", "alwkala", "skills-lab", "skills-pro-pack", "cli", "baas", "website"], default: "" },
      domain: { type: "select", options: ["all", "dev", "marketing", "design", "devops", "database", "governance"], default: "all" },
      top_k: { type: "number", default: 4 }
    },
    defaultParams: { query: "MCP Governance", scope: "all", project_id: "", domain: "all", top_k: 4 }
  },
  switch_project_context: {
    description: "Switches or inspects the active project workspace context, loading scoped rules, KIs, tech stacks, and firewall mode.",
    schema: {
      project_id: { type: "select", options: ["alwkala", "skills-lab", "skills-pro-pack", "cli", "baas", "website"], default: "skills-lab" },
      workspace_path: { type: "string", default: "" }
    },
    defaultParams: { project_id: "skills-lab", workspace_path: "" }
  },
  get_skill_manifest: {
    description: "Retrieves manifest, commands, and rules for any TidyFactor skill (Community or Pro).",
    schema: {
      skill_id: { type: "select", options: ["tidyfactor-brain", "tidyfactor-skill-architect", "tidyfactor-cinematic", "tidyfactor-design", "tidyfactor-styler", "tidyfactor-next", "tidyfactor-marketing", "ops-cpanel", "pocket-crm"], default: "tidyfactor-brain" }
    },
    defaultParams: { skill_id: "tidyfactor-brain" }
  },
  generate_audio_overview: {
    description: "Generates a 2-host conversational podcast script (NotebookLM style) synthesizing technical knowledge.",
    schema: {
      topic: { type: "string", default: "4-Tier Memory Taxonomy & Zero Context Bleed" },
      style: { type: "select", options: ["conversational", "technical", "executive"], default: "conversational" }
    },
    defaultParams: { topic: "4-Tier Memory Taxonomy & Zero Context Bleed", style: "conversational" }
  },
  extract_knowledge_item: {
    description: "Extracts, validates, and persists a compliant Atomic Knowledge Item (KI) with mandatory negative constraints into 4-Tier storage.",
    schema: {
      id: { type: "string", default: "KI-Project-Context-Switching" },
      title: { type: "string", default: "Zero-Bleed Project Context Transition" },
      scope: { type: "select", options: ["tech", "global", "project"], default: "tech" },
      project_id: { type: "select", options: ["", "alwkala", "skills-lab", "skills-pro-pack", "cli", "baas", "website"], default: "" },
      domain: { type: "select", options: ["Development", "Marketing", "Design", "DevOps", "Database", "Governance"], default: "Development" },
      trigger_context: { type: "textarea", default: "Switching workspaces between Alwkala and Skills-LAB." },
      rule: { type: "textarea", default: "- Execute switch_project_context tool.\n- Activate target firewall mode instantly." },
      negative_constraint: { type: "textarea", default: "- Never leak marketing copy frameworks into software dev code.\n- Never leak raw SQL into client marketing proposals." }
    },
    defaultParams: {
      id: "KI-Project-Context-Switching",
      title: "Zero-Bleed Project Context Transition",
      scope: "tech",
      project_id: "",
      domain: "Development",
      trigger_context: "Switching workspaces between Alwkala and Skills-LAB.",
      rule: "- Execute switch_project_context tool.\n- Activate target firewall mode instantly.",
      negative_constraint: "- Never leak marketing copy frameworks into software dev code."
    }
  },
  recall_transcripts: {
    description: "Searches past session transcripts on-demand for architectural forensics and historic decisions.",
    schema: {
      query: { type: "string", default: "MCP Server Architecture" },
      days: { type: "number", default: 14 },
      limit: { type: "number", default: 4 }
    },
    defaultParams: { query: "MCP Server Architecture", days: 14, limit: 4 }
  },
  audit_storage_hygiene: {
    description: "Audits disk consumption of recordings, conversations, and brain sessions with dry-run safety.",
    schema: {
      days: { type: "number", default: 7 },
      dry_run: { type: "boolean", default: true },
      prune: { type: "boolean", default: false }
    },
    defaultParams: { days: 7, dry_run: true, prune: false }
  },
  check_contextual_firewall: {
    description: "Audits text or prompt context for domain contamination ([Dev Mode] vs [Marketing Mode]).",
    schema: {
      text: { type: "textarea", default: "We must use AIDA and PAS frameworks to trigger FOMO in this Next.js database adapter." },
      active_mode: { type: "select", options: ["dev", "marketing", "devops"], default: "dev" }
    },
    defaultParams: {
      text: "We must use AIDA and PAS frameworks to trigger FOMO in this Next.js database adapter.",
      active_mode: "dev"
    }
  }
};

// 4-Tier Sample KIs
const SAMPLE_KIS = [
  {
    id: "KI-Governance-13-Rules",
    title: "13 TidyFactor Structural Governance Rules",
    scope: "global",
    tier: "🌐 Tier 1: Global",
    domain: "Governance",
    project: "all",
    negative: "Never create skills with unbounded single-file folders or missing checklists."
  },
  {
    id: "KI-SemVer-Synchronization",
    title: "Atomic 5-Way SemVer Synchronization",
    scope: "global",
    tier: "🌐 Tier 1: Global",
    domain: "Governance",
    project: "all",
    negative: "Never bump version in package.json without simultaneously updating .tidyfactor and CHANGELOG.md."
  },
  {
    id: "KI-Agent-MCP-Governance",
    title: "MCP Server Governance & SSOT Boundary",
    scope: "tech",
    tier: "⚙️ Tier 2: Tech",
    domain: "Development",
    project: "all",
    negative: "Never use MCP server for actions solvable via standard workspace CLI commands."
  },
  {
    id: "KI-SQLite-Multi-Tenant",
    title: "Multi-Tenant Physical SQLite Isolation",
    scope: "tech",
    tier: "⚙️ Tier 2: Tech",
    domain: "Database",
    project: "baas",
    negative: "Never share a single SQLite database between untrusted tenants in BaaS."
  },
  {
    id: "KI-Arabic-Typography-RTL",
    title: "Arabic Typographic Hierarchy & RTL Layouts",
    scope: "tech",
    tier: "⚙️ Tier 2: Tech",
    domain: "Design",
    project: "alwkala",
    negative: "Never use Amiri font above 24px in modern UI layouts; prefer Tajawal or El Messiri."
  },
  {
    id: "KI-Alwkala-MENA-Trust",
    title: "MENA Regional Trust Signals & Conversions",
    scope: "project",
    tier: "📁 Tier 3: Project",
    domain: "Marketing",
    project: "alwkala",
    negative: "Never use generic US marketing metaphors (baseball, Thanksgiving) for Gulf/North Africa campaigns."
  },
  {
    id: "KI-CLI-Installer-Discovery",
    title: "Multi-Agent Wrapper Directory Auto-Discovery",
    scope: "project",
    tier: "📁 Tier 3: Project",
    domain: "Development",
    project: "cli",
    negative: "Never hardcode user home paths inside CLI binary scripts."
  },
  {
    id: "KI-ProPack-cPanel-Automation",
    title: "cPanel/WHM UAPI Automation & SSL Isolation",
    scope: "project",
    tier: "📁 Tier 3: Project",
    domain: "DevOps",
    project: "skills-pro-pack",
    negative: "Never expose root WHM credentials in git commit histories."
  }
];

let currentSelectedTool = "switch_project_context";

// DOM Initialization
document.addEventListener("DOMContentLoaded", () => {
  initWorkspaceBar();
  initNavTabs();
  initToolSelector();
  initExplorerFilters();
  renderKIs();
  initFirewallSandbox();
  initHygieneRadar();
  updateWorkspaceContext(activeWorkspaceId);
});

// 1. Workspace Switcher Header Bar
function initWorkspaceBar() {
  const container = document.getElementById("workspace-chips-container");
  const cardsGrid = document.getElementById("workspace-cards-grid");
  if (!container) return;

  container.innerHTML = "";
  if (cardsGrid) cardsGrid.innerHTML = "";

  Object.values(REGISTERED_PROJECTS).forEach(proj => {
    // Header Chip
    const chip = document.createElement("div");
    chip.className = `ws-chip ${proj.id === activeWorkspaceId ? "active" : ""}`;
    chip.innerHTML = `<span>${proj.icon}</span> <span>${proj.name}</span>`;
    chip.addEventListener("click", () => switchWorkspace(proj.id));
    container.appendChild(chip);

    // Tab 2 Card
    if (cardsGrid) {
      const card = document.createElement("div");
      card.className = `workspace-card ${proj.id === activeWorkspaceId ? "active" : ""}`;
      card.innerHTML = `
        <div class="ws-card-header">
          <div class="ws-card-title">${proj.icon} ${proj.name}</div>
          <span class="badge ${proj.active_mode === 'marketing' ? 'badge-rose' : (proj.active_mode === 'devops' ? 'badge-amber' : 'badge-emerald')}">
            [${proj.active_mode.toUpperCase()}]
          </span>
        </div>
        <div class="ws-card-tier">${proj.tier}</div>
        <p class="ws-card-desc">${proj.description}</p>
        <div class="ws-card-tags">
          ${proj.tech_stacks.map(t => `<span class="ws-tag">${t}</span>`).join("")}
        </div>
      `;
      card.addEventListener("click", () => switchWorkspace(proj.id));
      cardsGrid.appendChild(card);
    }
  });
}

function switchWorkspace(workspaceId) {
  activeWorkspaceId = workspaceId;
  updateWorkspaceContext(workspaceId);

  // Update Header Chips
  document.querySelectorAll(".ws-chip").forEach((chip, i) => {
    const pId = Object.keys(REGISTERED_PROJECTS)[i];
    chip.classList.toggle("active", pId === workspaceId);
  });

  // Update Workspace Cards
  document.querySelectorAll(".workspace-card").forEach((card, i) => {
    const pId = Object.keys(REGISTERED_PROJECTS)[i];
    card.classList.toggle("active", pId === workspaceId);
  });

  // If in explorer, sync project filter
  const expProjFilter = document.getElementById("explorer-project-filter");
  if (expProjFilter && workspaceId !== "all") {
    expProjFilter.value = workspaceId;
    activeProjectFilter = workspaceId;
    renderKIs();
  }
}

function updateWorkspaceContext(workspaceId) {
  const proj = REGISTERED_PROJECTS[workspaceId] || REGISTERED_PROJECTS["skills-lab"];
  
  // Telemetry updates
  const modeElem = document.getElementById("telemetry-active-mode");
  const projNameElem = document.getElementById("telemetry-active-project-name");
  if (modeElem) {
    modeElem.textContent = `[${proj.active_mode.toUpperCase()} MODE]`;
    modeElem.style.color = proj.active_mode === "marketing" ? "var(--accent-rose)" : (proj.active_mode === "devops" ? "var(--accent-amber)" : "var(--accent-emerald)");
  }
  if (projNameElem) {
    projNameElem.textContent = proj.name;
  }

  // Update Briefing Box in Tab 2
  const briefBox = document.getElementById("workspace-briefing-box");
  if (briefBox) {
    briefBox.textContent = `### 🔄 Active Workspace: ${proj.name} (${proj.tier})
- Path: ${proj.path}
- Recommended Agent Mode: [${proj.active_mode.toUpperCase()} MODE]
- Primary Tech Stacks: ${proj.tech_stacks.join(", ")}
- Firewall Directive: ${proj.firewall_rules}
- Knowledge Scope: Filtering active queries to '${workspaceId}' and global technical invariants.`;
  }
}

// 2. Navigation Tabs
function initNavTabs() {
  const tabs = document.querySelectorAll(".nav-tab");
  tabs.forEach(tab => {
    tab.addEventListener("click", () => {
      tabs.forEach(t => t.classList.remove("active"));
      tab.classList.add("active");
      const target = tab.getAttribute("data-tab");
      document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
      const panel = document.getElementById(target);
      if (panel) panel.classList.add("active");
    });
  });
}

// 3. Tool Selector in RPC Playground
function initToolSelector() {
  const container = document.getElementById("tool-chips-container");
  if (!container) return;
  container.innerHTML = "";

  Object.keys(TOOLS_METADATA).forEach(toolKey => {
    const chip = document.createElement("div");
    chip.className = `tool-chip ${toolKey === currentSelectedTool ? "active" : ""}`;
    chip.textContent = toolKey;
    chip.addEventListener("click", () => selectTool(toolKey));
    container.appendChild(chip);
  });

  selectTool(currentSelectedTool);
}

function selectTool(toolKey) {
  currentSelectedTool = toolKey;
  document.querySelectorAll(".tool-chip").forEach(chip => {
    chip.classList.toggle("active", chip.textContent === toolKey);
  });

  const toolMeta = TOOLS_METADATA[toolKey];
  const descElem = document.getElementById("selected-tool-desc");
  if (descElem) descElem.textContent = toolMeta.description;

  const formFieldsContainer = document.getElementById("tool-form-fields");
  if (formFieldsContainer) {
    formFieldsContainer.innerHTML = "";
    Object.entries(toolMeta.schema).forEach(([paramName, schema]) => {
      const formGroup = document.createElement("div");
      formGroup.className = "form-group";
      
      const label = document.createElement("label");
      label.className = "form-label";
      label.textContent = paramName;
      formGroup.appendChild(label);

      let input;
      if (schema.type === "select") {
        input = document.createElement("select");
        input.className = "select-field";
        schema.options.forEach(opt => {
          const optElem = document.createElement("option");
          optElem.value = opt;
          optElem.textContent = opt || "(empty)";
          if (opt === schema.default) optElem.selected = true;
          input.appendChild(optElem);
        });
      } else if (schema.type === "textarea") {
        input = document.createElement("textarea");
        input.className = "textarea-field";
        input.rows = 3;
        input.value = schema.default || "";
      } else {
        input = document.createElement("input");
        input.type = schema.type === "number" ? "number" : "text";
        input.className = "input-field";
        input.value = schema.default !== undefined ? schema.default : "";
      }
      input.id = `input-param-${paramName}`;
      input.addEventListener("input", updateRpcPreview);
      input.addEventListener("change", updateRpcPreview);
      formGroup.appendChild(input);
      formFieldsContainer.appendChild(formGroup);
    });
  }

  updateRpcPreview();
}

function updateRpcPreview() {
  const toolMeta = TOOLS_METADATA[currentSelectedTool];
  const params = {};
  Object.keys(toolMeta.schema).forEach(paramName => {
    const input = document.getElementById(`input-param-${paramName}`);
    if (input) {
      params[paramName] = input.type === "number" ? Number(input.value) : (input.type === "checkbox" ? input.checked : input.value);
    }
  });

  const payload = {
    jsonrpc: "2.0",
    id: 101,
    method: "tools/call",
    params: {
      name: currentSelectedTool,
      arguments: params
    }
  };

  const previewElem = document.getElementById("rpc-request-preview");
  if (previewElem) {
    previewElem.textContent = JSON.stringify(payload, null, 2);
  }
}

window.executeToolSimulation = function() {
  const latencyBadge = document.getElementById("rpc-latency-badge");
  const responseElem = document.getElementById("rpc-response-preview");
  if (!responseElem) return;

  if (latencyBadge) {
    latencyBadge.textContent = "Executing...";
    latencyBadge.className = "badge badge-amber";
  }

  setTimeout(() => {
    let mockResult = "";
    if (currentSelectedTool === "doctor") {
      mockResult = `### 🩺 TidyFactor Brain MCP Server Diagnostic (v2.2.0)
- Status: 🟢 Online & Healthy (Native Stdio Transport / JSON-RPC 2.0)
- 4-Tier Knowledge Taxonomy: Active (28 KIs across Global, Tech, Projects)
- Registered Workspaces: 6 Active Hubs (Alwkala, LAB, Pro, CLI, BaaS, Web)
- Contextual Decision Layer: Active ([${activeWorkspaceId.toUpperCase()}])
- Latency: 1.1ms`;
    } else if (currentSelectedTool === "switch_project_context") {
      const pId = document.getElementById("input-param-project_id")?.value || activeWorkspaceId;
      const proj = REGISTERED_PROJECTS[pId] || REGISTERED_PROJECTS["skills-lab"];
      switchWorkspace(pId);
      mockResult = `### 🔄 Project Context Activated: **${proj.name}**
- Project Key: \`${proj.id}\` (${proj.tier})
- Path: \`${proj.path}\`
- Recommended Agent Mode: \`[${proj.active_mode.toUpperCase()} MODE]\`
- Tech Stacks: ${proj.tech_stacks.join(", ")}
- Firewall Directive: ${proj.firewall_rules}
- Zero Context Bleed Invariant: Verified`;
    } else if (currentSelectedTool === "search_knowledge_base") {
      const q = document.getElementById("input-param-query")?.value || "MCP";
      mockResult = `### 🔍 Knowledge Search Results for: "${q}"
1. **[KI-Agent-MCP-Governance] MCP Server Governance & SSOT Boundary** (Scope: tech)
   > Never use MCP server for actions solvable via standard workspace CLI commands...
2. **[KI-Governance-13-Rules] 13 TidyFactor Governance Rules** (Scope: global)
   > Rule 12: Skill vs MCP boundary doctrine...`;
    } else if (currentSelectedTool === "check_contextual_firewall") {
      mockResult = `### 🛡️ Contextual Firewall Status: [Dev Mode]
- Verdict: 🟢 CLEAN & COMPLIANT
- Violations: 0 marketing keywords detected
- Zero Context Bleed Verified`;
    } else {
      mockResult = `Executed tool '${currentSelectedTool}' successfully. Returned formatted markdown response in 1.2ms.`;
    }

    const responsePayload = {
      jsonrpc: "2.0",
      id: 101,
      result: {
        content: [
          {
            type: "text",
            text: mockResult
          }
        ]
      }
    };

    responseElem.textContent = JSON.stringify(responsePayload, null, 2);
    if (latencyBadge) {
      latencyBadge.textContent = "1.2ms (OK)";
      latencyBadge.className = "badge badge-emerald";
    }
  }, 120);
};

// 4. Knowledge Base Explorer Filters
function initExplorerFilters() {
  const pills = document.querySelectorAll(".filter-pill");
  pills.forEach(pill => {
    pill.addEventListener("click", () => {
      pills.forEach(p => p.classList.remove("active"));
      pill.classList.add("active");
      activeScopeFilter = pill.getAttribute("data-scope");
      renderKIs();
    });
  });

  const projSelect = document.getElementById("explorer-project-filter");
  if (projSelect) {
    projSelect.addEventListener("change", (e) => {
      activeProjectFilter = e.target.value;
      renderKIs();
    });
  }
}

function renderKIs() {
  const tbody = document.getElementById("ki-table-body");
  if (!tbody) return;
  tbody.innerHTML = "";

  const filtered = SAMPLE_KIS.filter(ki => {
    if (activeScopeFilter !== "all" && ki.scope !== activeScopeFilter) return false;
    if (activeProjectFilter !== "all" && ki.project !== "all" && ki.project !== activeProjectFilter) return false;
    return true;
  });

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="5" style="text-align: center; color: var(--text-muted); padding: 24px;">No Knowledge Items found matching current filter scope.</td></tr>`;
    return;
  }

  filtered.forEach(ki => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><code style="color: var(--accent-cyan); font-weight: 600;">${ki.id}</code></td>
      <td><strong>${ki.title}</strong></td>
      <td><span class="badge ${ki.scope === 'global' ? 'badge-cyan' : (ki.scope === 'tech' ? 'badge-purple' : 'badge-emerald')}">${ki.tier}</span></td>
      <td><code>${ki.domain}</code></td>
      <td style="color: #fca5a5; font-size: 0.75rem;">${ki.negative}</td>
    `;
    tbody.appendChild(tr);
  });
}

// 5. Contextual Firewall Sandbox
function initFirewallSandbox() {
  const testBtn = document.getElementById("btn-firewall-test");
  if (!testBtn) return;

  testBtn.addEventListener("click", () => {
    const mode = document.getElementById("firewall-mode-select").value;
    const text = document.getElementById("firewall-input-text").value;
    const resultBox = document.getElementById("firewall-result-box");

    const marketingForbidden = ["AIDA", "PAS", "FOMO", "CTA", "call to action", "buy now"];
    const codeForbidden = ["sqlite3", "import sys", "SELECT *", "JSON-RPC"];

    let violations = [];
    if (mode === "dev") {
      violations = marketingForbidden.filter(term => text.toLowerCase().includes(term.toLowerCase()));
    } else if (mode === "marketing") {
      violations = codeForbidden.filter(term => text.toLowerCase().includes(term.toLowerCase()));
    }

    if (violations.length > 0) {
      resultBox.innerHTML = `
        <div style="background: rgba(255, 51, 102, 0.1); border: 1px solid var(--accent-rose); border-radius: 8px; padding: 16px;">
          <div style="color: var(--accent-rose); font-weight: 700; margin-bottom: 8px;">❌ FIREWALL BREACH: CONTAMINATED CONTEXT</div>
          <p style="font-size: 0.8rem;">Prohibited terms detected in <strong>[${mode.toUpperCase()} MODE]</strong> context.<br>Violations: <code>${violations.join(", ")}</code></p>
        </div>
      `;
    } else {
      resultBox.innerHTML = `
        <div style="background: rgba(0, 229, 153, 0.1); border: 1px solid var(--accent-emerald); border-radius: 8px; padding: 16px;">
          <div style="color: var(--accent-emerald); font-weight: 700; margin-bottom: 8px;">🟢 CLEAN & COMPLIANT</div>
          <p style="font-size: 0.8rem;">Text adheres 100% to <strong>[${mode.toUpperCase()} MODE]</strong> domain boundaries with Zero Context Bleed.</p>
        </div>
      `;
    }
  });
}

// 6. Storage Hygiene Radar
function initHygieneRadar() {
  const scanBtn = document.getElementById("btn-hygiene-scan");
  if (!scanBtn) return;

  scanBtn.addEventListener("click", () => {
    const days = document.getElementById("hygiene-days-input").value;
    const outBox = document.getElementById("hygiene-output-box");
    outBox.innerHTML = `
      <div style="font-size: 0.82rem; line-height: 1.6;">
        <div style="color: var(--accent-cyan); font-weight: 600; margin-bottom: 6px;">🟡 Storage Scan Complete (${days} Days Retention)</div>
        <div>&bull; Total Scanned: <strong>148.20 MB</strong></div>
        <div>&bull; Reclaimable Space: <strong style="color: var(--accent-emerald);">18.45 MB</strong></div>
        <div>&bull; Recordings Candidates: <strong>4 folders</strong> (14.20 MB)</div>
        <div>&bull; Ephemeral Sessions: <strong>2 folders</strong> (4.25 MB)</div>
        <div>&bull; Protected Subsystems: <code>bin/</code>, <code>mcp/</code>, <code>knowledge/</code> (Zero Risk Whitelist)</div>
      </div>
    `;
  });
}

window.executeForensicsSearch = function() {
  const q = document.getElementById("forensics-search-input").value;
  const box = document.getElementById("forensics-results-box");
  box.textContent = `### 📜 Historical Transcript Forensics for: "${q}" (Scanned in 1.4ms)\n\n1. Session \`5dd70fa5...\` (2026-08-31 18:45 | Score: 5)\n   > Verified 4-tier memory classification across Alwkala and Skills-LAB...\n\n2. Session \`06349af1...\` (2026-09-01 02:00 | Score: 3)\n   > Configured switch_project_context tool in MCP Server v2.2.0...`;
};
