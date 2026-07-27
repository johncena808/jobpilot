---
id: ATS-INDEX
status: active
owner: product-research-owner
last-reviewed: 2026-07-21
authority: plan
human-approval-required: true
links:
  - ../04-synthesis-and-decision-inputs/singapore-jobpilot-research-report.md
  - ../../02-ideation-scope/README.md
  - ../../00-governance/ai-agent-governance.md
---

# 05 - Analysis to Scope

## Purpose

This area converts the completed Singapore desk-research package into comparable opportunities, concepts, a recommended vertical outcome, measurable boundaries, and a governed handoff to ideation and scope.

It is a transition workspace. Nothing here approves product scope. Intermediate analysis remains `plan`, `synthesis`, or `record` authority. Authoritative scope belongs in [`02-ideation-scope`](../../02-ideation-scope/README.md) and becomes binding only through a human-approved decision recorded in the [Decision Register](../../00-governance/decision-register.md).

## Operating Boundary

- Population: Singaporean citizens seeking work in Singapore.
- Evidence boundary: completed public desk research and repository evidence; no interviews, surveys, outreach, or implied stakeholder participation.
- First direction under analysis: source-independent, resume-free, non-AI role comparison and candidate-controlled planning.
- AI agents may execute and review analysis but cannot approve decisions, waive gaps, or represent agent consensus as user validation.
- Any source, personal-data, AI, external-action, legal, or release expansion remains separately gated.

## Ordered Execution

| Order | Task | Purpose | Principal output | Gate |
|---:|---|---|---|---|
| 1 | [`ATS-001`](./tasks/ATS-001-research-readiness-review.md) | Confirm the evidence package is fit for bounded scope analysis. | Research-readiness review | Gate A |
| 2 | [`ATS-002`](./tasks/ATS-002-evidence-to-insight-analysis.md) | Translate findings into traceable candidate consequences and implications. | Evidence-to-insight ledger | Gate A |
| 3 | [`ATS-003`](./tasks/ATS-003-problem-and-opportunity-framing.md) | Frame problems and opportunities without prematurely selecting features. | Problem-opportunity map | Gate B input |
| 4 | [`ATS-004`](./tasks/ATS-004-constraints-and-guardrails.md) | Extract mandatory source, data, AI, safety, accessibility, and operational boundaries. | Constraint register | Gate B input |
| 5 | [`ATS-005`](./tasks/ATS-005-gaps-assumptions-and-dependencies.md) | Classify blockers, assumptions, dependencies, and later research. | Assumption-and-gap register | Gate B input |
| 6 | [`ATS-006`](./tasks/ATS-006-concept-generation-and-comparison.md) | Generate and compare multiple concepts using common criteria. | Concept cards and scorecard | Gate B |
| 7 | [`ATS-007`](./tasks/ATS-007-mvp-boundary-recommendation.md) | Recommend the smallest complete vertical user outcome. | Scope traceability and MVP boundary draft | Gate C input |
| 8 | [`ATS-008`](./tasks/ATS-008-success-and-validation-measures.md) | Define task-level success, guardrails, and validation evidence. | Success-measure draft | Gate C input |
| 9 | [`ATS-009`](./tasks/ATS-009-governance-and-scope-handoff.md) | Complete cross-functional review and human decision handoff. | Scope-readiness and handoff records | Gate C |

Tasks 3, 4, and 5 may run in parallel after task 2. All must complete before task 6. Tasks 7 and 8 require the same selected concept and are reviewed together before task 9.

## Gates

### Gate A - Evidence Ready

The research package is traceable, principal findings have limitations and confidence, blocking gaps are explicit, and the analysis is not claiming direct-user validation.

### Gate B - Concept Ready

At least three materially different concepts have been compared against the same opportunity, constraint, evidence, dependency, and testability criteria. Rejected and deferred options retain their rationale.

### Gate C - Scope Ready for Human Decision

The selected concept has a golden-path outcome, exception states, Now/Next/Later/Never boundary, success and guardrail measures, dependencies, stop conditions, evidence traceability, named accountable owner, and required human approvers. Passing Gate C means ready for a human decision, not approved.

## Working Records

- [`task-register.md`](./task-register.md)
- [`analysis-method.md`](./analysis-method.md)
- [`workpapers/`](./workpapers/README.md)
- [`reviews/`](./reviews/README.md)

## AI-Agent Enforcement

All agents must follow the root [`AGENTS.md`](../../../AGENTS.md) and [AI-Agent Governance](../../00-governance/ai-agent-governance.md). Before a completion claim, run `scripts/validate-analysis-to-scope.ps1` and `git diff --check`. Automated success establishes structural consistency only.
