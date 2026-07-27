---
id: ATS-004
status: ready-for-human-review
owner: governance-owner
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-002-evidence-to-insight-analysis.md
  - ../../../00-governance/product-guardrails.md
  - ../../../00-governance/source-policy.md
  - ../../../00-governance/ai-agent-governance.md
  - ../workpapers/constraint-register.md
---

# ATS-004 - Constraints and Guardrails

## Objective

Turn evidence-backed source, data, AI, safety, accessibility, fairness, technical, quality, and operational concerns into explicit concept and scope controls.

## Decision Supported

Which concepts are permissible to explore and what veto conditions apply.

## Inputs

Governance policies, `DEC-002` through `DEC-005`, relevant findings, source cards, data studies, technical-readiness study, and evidence gaps.

## Analysis Procedure

1. Extract each mandatory constraint and its authority.
2. Identify affected action, data, source, user state, interface, or dependency.
3. Define compliant behaviour, visible degraded behaviour, and prohibited behaviour.
4. Assign required owner and reviewer.
5. Classify the control as first-scope, later-gated, or prohibited.
6. Define a measurable acceptance or review test where possible.

## Required Participants and Reviewers

Governance owner plus source, privacy/legal, security, accessibility, quality, architecture, data, AI, and operations reviewers as applicable. Agents cannot provide legal or compliance approval.

## Deliverables

- [`constraint-register.md`](../workpapers/constraint-register.md)

## Dependencies

`ATS-002` complete; current governance and volatile source/provider terms refreshed when a dependent capability is considered.

## Risks and Stop Conditions

Stop any concept whose essential outcome requires an unapproved source, personal data, AI, credentials, external action, inaccessible interaction, hidden uncertainty, or unreviewed legal boundary.

## Completion Evidence

Every concept criterion and stop condition traces to a policy, decision input, finding, or explicitly identified precautionary boundary.

## Human Approval

Named reviewers must accept their constraint areas before Gate C; agent review cannot waive a control.
