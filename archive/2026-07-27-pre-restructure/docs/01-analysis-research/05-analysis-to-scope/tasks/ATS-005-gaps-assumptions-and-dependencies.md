---
id: ATS-005
status: ready-for-human-review
owner: product-research-owner
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-002-evidence-to-insight-analysis.md
  - ../../04-synthesis-and-decision-inputs/evidence-gaps.md
  - ../workpapers/assumption-and-gap-register.md
---

# ATS-005 - Gaps, Assumptions, and Dependencies

## Objective

Make uncertainty actionable by classifying what blocks scope, what must be tested later, what can be accepted temporarily, and what is outside the selected outcome.

## Decision Supported

Whether concept and scope work can proceed without misrepresenting unresolved evidence.

## Inputs

Evidence-gaps record, methodology limitations, coverage matrix, decision stop conditions, insight ledger, and constraint register.

## Analysis Procedure

1. Deduplicate and restate each gap as a decision risk.
2. Classify it as blocking, validation-required, non-blocking, accepted assumption, or out-of-scope.
3. Record the affected opportunity, concept, decision, and claim.
4. Assign owner, next evidence method, trigger, and completion evidence.
5. Define expiry or review trigger for accepted assumptions.
6. Ensure later work does not market an unresolved hypothesis as a result.

## Required Participants and Reviewers

Product/research owner and the owner of each affected domain. AI agents may identify omissions but cannot accept risk on behalf of a domain owner.

## Deliverables

- [`assumption-and-gap-register.md`](../workpapers/assumption-and-gap-register.md)

## Dependencies

`ATS-002` complete and `ATS-004` available before final classification.

## Risks and Stop Conditions

Stop if a critical gap affects the essential outcome and no source-independent, data-minimised, human-controlled alternative exists.

## Completion Evidence

Each material gap has classification, affected decision, owner, treatment, trigger, and explicit effect on scope claims.

## Human Approval

Only named humans may accept an assumption or risk. AI-agent recommendations remain provisional.
