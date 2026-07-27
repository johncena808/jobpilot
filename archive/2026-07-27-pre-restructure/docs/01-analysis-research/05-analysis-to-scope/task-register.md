---
id: ATS-REGISTER-001
status: active
owner: product-research-owner
last-reviewed: 2026-07-21
authority: record
human-approval-required: true
links:
  - ./README.md
  - ./analysis-method.md
---

# Analysis-to-Scope Task Register

## Status Rules

AI agents may set `planned`, `in-progress`, `ready-for-human-review`, `blocked`, or `deferred`. Only a named human owner may record `accepted`, and acceptance does not approve downstream scope unless the linked decision is also human-approved and entered in the Decision Register.

## Register

| ID | Task | Status | Owner | Dependencies | Primary deliverable | Human acceptance required |
|---|---|---|---|---|---|---|
| `ATS-001` | Research readiness review | ready-for-human-review | product-research-owner | Completed research report | `reviews/research-readiness-review.md` | Yes |
| `ATS-002` | Evidence-to-insight analysis | ready-for-human-review | analysis-owner | `ATS-001` | `workpapers/evidence-to-insight-ledger.md` | Yes |
| `ATS-003` | Problem and opportunity framing | ready-for-human-review | product-owner | `ATS-002` | `workpapers/problem-opportunity-map.md` | Yes |
| `ATS-004` | Constraints and guardrails | ready-for-human-review | governance-owner | `ATS-002` | `workpapers/constraint-register.md` | Yes |
| `ATS-005` | Gaps, assumptions, and dependencies | ready-for-human-review | product-research-owner | `ATS-002` | `workpapers/assumption-and-gap-register.md` | Yes |
| `ATS-006` | Concept generation and comparison | ready-for-human-review | product-owner | `ATS-003` through `ATS-005` | `workpapers/concept-scorecard.md`; idea cards | Yes |
| `ATS-007` | MVP boundary recommendation | ready-for-human-review | product-owner | `ATS-006` | `workpapers/scope-traceability-matrix.md`; MVP draft | Yes |
| `ATS-008` | Success and validation measures | ready-for-human-review | product-and-quality-owners | `ATS-006`; selected concept | Success-measure draft | Yes |
| `ATS-009` | Governance and scope handoff | ready-for-human-review | governance-owner | `ATS-007`; `ATS-008` | Scope-readiness and handoff records | Yes |

## Current Decision Boundary

`DEC-001` through `DEC-005` are ready for governance review, not approved. No task status may be used to imply their approval. Named humans and dispositions must be recorded before the scope gate can close.

## Change Log

| Date | Change | Actor | Authority effect |
|---|---|---|---|
| 2026-07-21 | Initial ordered register created. | AI-assisted draft for user review | None; plan only |
