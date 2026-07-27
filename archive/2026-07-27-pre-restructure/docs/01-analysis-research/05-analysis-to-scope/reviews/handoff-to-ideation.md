---
id: ATS-REV-004
status: planned
owner: governance-owner
last-reviewed: 2026-07-21
authority: record
human-approval-required: true
links:
  - ../tasks/ATS-009-governance-and-scope-handoff.md
  - ../task-register.md
  - ../../../02-ideation-scope/README.md
  - ../../../00-governance/decision-register.md
---

# Handoff to Ideation and Scope

## Handoff Rule

Complete this record only after the accountable humans dispose of Gate C. A handoff transfers accepted decisions and bounded work; it does not transfer unresolved recommendations as requirements.

## Package

| Artefact | Required state | Authority at handoff | Version/commit | Accepted by |
|---|---|---|---|---|
| Opportunity map | Reviewed | Plan |  |  |
| Selected and rejected idea cards | Reviewed | Plan/record |  |  |
| Concept scorecard | Reviewed | Synthesis |  |  |
| `DEC-001` through `DEC-005` | Recorded human disposition | Decision or decision-input as applicable |  |  |
| MVP scope | Human-approved or explicitly deferred | Decision |  |  |
| Success measures | Human-approved proposal | Decision |  |  |
| Story map | Planned from accepted scope | Plan |  |  |
| Scope traceability matrix | Reviewed and complete | Synthesis |  |  |
| Constraint and gap registers | Reviewed with owners | Synthesis |  |  |
| Cross-functional review | No unresolved veto for accepted scope | Record |  |  |

## Open Items Carried Forward

| Item | Classification | Owner | Due/review trigger | Effect on design or build |
|---|---|---|---|---|
| Named human approvals | Blocking | Governance/product owners | Before Gate C closure | No authoritative scope handoff |
| Direct-user value validation | Validation-required | Product/research | Before candidate-facing pilot | Claims remain hypotheses |
| Live source approval | Blocking for source integration | Source owner | Before source-dependent design | Source-independent core only |
| Resume/personal-data approval | Blocking for resume features | Privacy/legal/product | Before sensitive-data design | Resume-free first scope |
| AI boundary and provider approval | Blocking for AI feature | Product/AI/privacy/security/quality | Before AI design or pilot | Non-AI essential path |

## Receiving-Stage Commitments

The receiving team must preserve the accepted boundary, provenance and candidate-control rules, open gaps, stop conditions, and review triggers. Design may refine how an accepted outcome works but may not expand scope or reactivate rejected options without a new decision.

Until Gate C is disposed by named humans, receiving-stage work is limited to non-authoritative design preparation for the source-independent baseline: pasted job text, explicit unknowns, field provenance, manual correction, flexible milestones, and candidate-confirmed `Applied`. AI, resume, profile, live-source, scraping, safety-classification, and external-action features remain out of handoff scope unless a new decision records their re-entry.

## Human Handoff Record

| Role | Name | Date | Accepted package | Conditions |
|---|---|---|---|---|
| Accountable product owner | Unassigned |  | No |  |
| Governance owner | Unassigned |  | No |  |
| Receiving design owner | Unassigned |  | No |  |

**Current state: not handed off.**
