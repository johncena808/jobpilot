---
id: ATS-009
status: ready-for-human-review
owner: governance-owner
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-007-mvp-boundary-recommendation.md
  - ./ATS-008-success-and-validation-measures.md
  - ../../../00-governance/decision-register.md
  - ../reviews/cross-functional-analysis-review.md
  - ../reviews/scope-readiness-checklist.md
  - ../reviews/handoff-to-ideation.md
---

# ATS-009 - Governance and Scope Handoff

## Objective

Assemble the evidence required for named humans to approve, narrow, defer, research more, or stop the proposed scope and then hand accepted scope into design preparation.

## Decision Supported

Gate C and the recorded disposition of `DEC-001` through `DEC-005`.

## Inputs

All preceding task outputs, drafted ideation/scope artefacts, decision records, governance policies, and validation results.

## Analysis Procedure

1. Run structural and link validation.
2. Conduct cross-functional challenge review by named lens.
3. Verify traceability, boundary, exclusions, measures, dependencies, stop conditions, and unresolved gaps.
4. Confirm every required human owner and approver is named.
5. Record disposition and rationale for each decision.
6. Update the Decision Register only after explicit human approval.
7. Record the exact artefacts handed to ideation/design and their authority.

## Required Participants and Reviewers

Accountable product owner plus all source, privacy/legal, technical, AI, security, accessibility, quality, data, career/domain, research, and operations reviewers required by the affected decisions. AI-agent review cannot occupy a human slot.

## Deliverables

- [`cross-functional-analysis-review.md`](../reviews/cross-functional-analysis-review.md)
- [`scope-readiness-checklist.md`](../reviews/scope-readiness-checklist.md)
- [`handoff-to-ideation.md`](../reviews/handoff-to-ideation.md)
- Human-approved decision and register updates, if approval is granted

## Dependencies

`ATS-007` and `ATS-008` ready for human review; blockers and required volatile-fact refreshes resolved or explicitly accepted by authorised humans.

## Risks and Stop Conditions

Stop the handoff if an approver is unnamed, a veto remains, an essential dependency is unapproved, scope lacks a measure, or agent output is represented as human/user validation.

## Completion Evidence

Signed or otherwise attributable human dispositions, dates, rationale, updated register, clean validator result, and an enumerated handoff package.

## Human Approval

Mandatory. Agents may prepare the package and record a supplied decision but may not make or fabricate it.
