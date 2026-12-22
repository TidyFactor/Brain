# Predictive RAG & Infinite Context Caching

<!-- last-verified: 2026-12-22 -->

Operational principles for zero-latency retrieval and proactive context injection inspired by Gemini Context Caching and Graph RAG architectures.

---

## ⚡ Context Caching Lifecycle

```
┌─────────────────────────────────────────────────────────────┐
│                 PRE-COMPUTED CONTEXT CACHE                  │
│  - Project Repository Tree & Directory Map                  │
│  - Canonical Framework Contracts (Kernel / Flight / Medoo) │
│  - Active Knowledge Items Manifest                          │
└──────────────────────────────┬──────────────────────────────┘
                               │ Zero-Latency Warm Load (<10ms)
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                 ACTIVE INFERENCE ENGINE                     │
│  - Instant architectural grounding                          │
│  - Zero prompt initialization latency                       │
│  - Massive cost / token reduction                           │
└─────────────────────────────────────────────────────────────┘
```

---

## 🎯 Predictive Injection Triggers

When an agent interacts with specific workspace artifacts, predictive triggers automatically pull the relevant Knowledge Items:

| Code / File Artifact | Predictive Trigger Condition | Automatically Injected Context |
| :--- | :--- | :--- |
| `*.sql`, `migrations/`, `schema.sql` | Database schema creation / query write | MariaDB / PostgreSQL Indexing & Buffer Tuning KIs |
| `views/*.php`, `pages/*.tsx` | UI component modification | Neo-Brutalism & Arabic RTL CSS Engineering KIs |
| `exim.conf`, `csf.conf` | Server config modification | Mail.Baby SPF/DKIM & CSF Firewall Safety KIs |
| `campaigns/`, `copy/`, `ads/` | Marketing asset editing | SOSTAC & PAS Conversion Copywriting KIs |

---

## 🛡️ Anti-Context Bleed Filter

Before any predictive KI is injected:
1. Evaluate `Negative Constraint`.
2. If the active file path or task matches the negative constraint, **suppress injection immediately**.
3. Log suppression decision in debug telemetry.
