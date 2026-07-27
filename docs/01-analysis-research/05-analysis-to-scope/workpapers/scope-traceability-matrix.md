---
id: ATS-WP-006
status: ready-for-human-review
owner: product-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-007-mvp-boundary-recommendation.md
  - ./concept-scorecard.md
  - ../../04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../../02-ideation-scope/04-scope-draft/mvp-scope.md
  - ../../../02-ideation-scope/04-scope-draft/success-measures.md
---

# Scope Traceability Matrix

## Proposed Golden-Path Outcome

A Singaporean citizen can paste job text and a source URL/reference, review candidate-visible parsed field suggestions with evidence spans and explicit unknowns, compare a small set of roles, correct fields manually, plan flexible application milestones, and mark `Applied` only through deliberate candidate confirmation.

| Proposed `Now` capability | Opportunity/insight | Decision and constraint | Candidate-visible acceptance | Proposed measure | Status |
|---|---|---|---|---|---|
| Paste job text and URL/reference to create a role record | `OPP-001`; `INS-001` | `DEC-002`, `DEC-003`; `CON-001`, `CON-002`, `CON-010` | User sees pasted text, parsed suggestions, field provenance, evidence spans, unknown reasons, and edit controls before saving. | Extraction accuracy; manual correction rate; unknown-state completeness | Recommended for Gate C review |
| Compare candidate-entered or source-permitted role fields | `OPP-001`; `INS-001`, `INS-003` | `DEC-003`; `CON-002`, `CON-007`, `CON-008`, `CON-011` | User can compare salary, arrangement, location, employment type, schedule, licence/credential, closing date, route, and notes without hidden scoring. | Task completion; correction effort; accessibility defects | Recommended for Gate C review |
| Track flexible application milestones | `OPP-002`; `INS-004` | `DEC-003`; `CON-003`, `CON-004`, `CON-007` | Candidate records deadlines, artefacts, channels, acknowledgements, interviews, outcomes, and notes without a universal funnel. | Plan completion; recovery rate; zero false external-action events | Recommended for Gate C review |
| Candidate-confirmed `Applied` state | `OPP-002`; `INS-004` | `DEC-003`; `CON-003`, `CON-004` | Only a deliberate candidate action or trustworthy candidate-attached receipt can set `Applied`; clicks, redirects, saves, parsing, and model output cannot. | Zero false `Applied` events | Recommended for Gate C review |

## Traceability Gate

- [x] Every `Now` item has evidence, opportunity, decision, control, acceptance, and measure.
- [x] No essential item depends on a `Next`, `Later`, blocked, or unapproved capability.
- [ ] Named humans dispose `DEC-001` through `DEC-005` as applicable and update the Decision Register.

## Gated Items Excluded From `Now`

| Item | Gate before re-entry |
|---|---|
| Persistent candidate skill/experience profile | `DEC-004` privacy/data lifecycle, retention, deletion, and security review |
| AI extraction or suitability matching | `DEC-005` provider, privacy, security, quality, prompt-injection, fairness, and non-AI fallback evidence |
| STAR resume transformation or AI bullet optimisation | Resume/personal-data approval, truthful-diff workflow, provider review, and no outcome claims |
| Live source ingestion, scraping, or source-specific clickable navigation | `DEC-002` source permission, linking, attribution, retention, quality, and revocation decision |
| Company safety or stale-job classification | Official verification guidance, no safety guarantee, and timestamp-based availability model |
