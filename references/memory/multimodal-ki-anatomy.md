# Multimodal Knowledge Item (KI) Anatomy

<!-- last-verified: 2026-12-22 -->

Specification for defining Text, Visual, and Audio Knowledge Items inspired by Google DeepMind's Project Astra and Gemini Multimodal architectures.

---

## 📐 1. Standard Atomic Schema (Text / Code)

Every text-based Knowledge Item MUST declare the following frontmatter and sections:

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
Precise condition under which this KI is loaded (e.g. "User requests PostgreSQL indexing or query tuning").

## Rule
Actionable, concrete engineering rules:
- Always enforce Composite Index on (tenant_id, created_at).
- Use EXPLAIN (ANALYZE, BUFFERS) before proposing schema modifications.

## Negative Constraint (CRITICAL)
Scenarios where this rule MUST be suppressed:
- Do NOT apply PostgreSQL tuning rules to SQLite or MariaDB database tasks.
```

---

## 🎨 2. Visual KI Schema (Project Astra UI Grounding)

Used to ground visual design invariants, layout rules, and prevent UI regressions:

```markdown
---
id: Visual-KI-RTL-Card-Alignment
domain: Design
scope: global
modality: visual
image_ref: "assets/visual_kis/rtl_card_sample.png"
created_at: YYYY-MM-DD
last_verified: YYYY-MM-DD
---

# Visual Card Alignment in RTL Mode

## Visual Trigger Context
Generating or refactoring card components in Arabic RTL viewports.

## Visual Tokens & Coordinates
- Image Anchor: Start-aligned (Right side in RTL) `ms-0 me-4`.
- Text Anchor: Text aligns to right `text-start`.
- Icon Orientation: Directional arrows (`lucide:arrow-right`) MUST be flipped via `rtl:rotate-180`.

## Negative Constraint
- Do NOT apply RTL flip transforms to symmetrical icons (e.g. search, close, settings).
```

---

## 🎙️ 3. Audio KI Schema (Meeting & Strategy Ingestion)

Used to encapsulate verbal strategic briefings and client constraints:

```markdown
---
id: Audio-KI-Q4-SaaS-Launch-Scope
domain: Strategy
scope: project
modality: audio
audio_source: "meetings/2026-08-30_sprint_brief.mp3"
created_at: YYYY-MM-DD
last_verified: YYYY-MM-DD
---

# Q4 SaaS Launch Constraints

## Audio Ingestion Context
Extracted from executive launch strategy session.

## Core Directives
- Launch MVP strictly with Stripe Checkout (exclude PayPal for v1).
- Free tier limited to 3 workspace projects.

## Negative Constraint
- Do NOT modify existing enterprise pricing contracts.
```
