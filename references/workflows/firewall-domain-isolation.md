# Workflow: Contextual Firewalls & Domain Mode Isolation

Step-by-step procedure for enforcing strict boundaries between divergent disciplines (e.g. Software Engineering vs. Digital Marketing) to eliminate context bleed.

---

## 📋 Step-by-Step Procedure

### Step 1: Mode Identification
Identify the active discipline based on explicit prompt tag or task intent:
- **`[Dev Mode]`**: Backend, Frontend, Databases, Linux Daemons, APIs, Refactoring.
- **`[Marketing Mode]`**: Copywriting, Funnels, Paid Ads, Social Media, SOSTAC, Email Sequences.
- **`[Design Mode]`**: Visual design tokens, Layout Archetypes, RTL Typography, CSS Foundations.
- **`[DevOps Mode]`**: CSF Firewalls, Exim Mail, SSL, Backup PITR, Performance tuning.

### Step 2: Contextual Firewall Suppression Rules
Apply the corresponding suppression rules:
1. **Under `[Dev Mode]`**:
   - Suppress all marketing frameworks (AIDA, PAS, FAB).
   - Enforce pure technical precision, code comments, type safety, and clean architecture.
2. **Under `[Marketing Mode]`**:
   - Suppress implementation details (SQL queries, PHP functions, Dockerfiles).
   - Enforce conversion hooks, persuasion architecture, audience targeting, and analytics.

### Step 3: Directory Routing Verification
Verify that Knowledge Items are loaded exclusively from the isolated domain path:
- Dev KIs: `knowledge/tech/` and `knowledge/global/dev/`
- Marketing KIs: `knowledge/marketing/` ONLY
- Design KIs: `knowledge/design/` ONLY

### Step 4: Hybrid Request Handling
For hybrid tasks (e.g. "Build a SaaS landing page and configure its Stripe webhook"):
1. Split into two discrete phases:
   - **Phase 1 `[Design & Copy]`**: Construct visual hierarchy and messaging.
   - **Phase 2 `[Dev Mode]`**: Write backend endpoint, Stripe signature verification, and DB models.

---

## 🧪 Validation Checklist

- [ ] Active mode tag identified and respected.
- [ ] No marketing terminology present in code files, docstrings, or system scripts.
- [ ] No raw code implementation snippets present in marketing campaign copy.
- [ ] Directory routing loaded only domain-specific KIs.
