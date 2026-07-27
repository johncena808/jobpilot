---
id: ATS-006
status: ready-for-human-review
owner: product-owner
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-003-problem-and-opportunity-framing.md
  - ./ATS-004-constraints-and-guardrails.md
  - ./ATS-005-gaps-assumptions-and-dependencies.md
  - ../workpapers/concept-scorecard.md
  - ../workpapers/rejected-options-register.md
  - ../../../02-ideation-scope/02-ideas/README.md
---

# ATS-006 - Concept Generation and Comparison

## Objective

Generate several materially different ways to address selected opportunities and compare them using a common evidence, value, risk, dependency, and testability method.

## Decision Supported

Which concept, if any, should advance to an MVP-boundary recommendation.

## Inputs

Accepted opportunity set, constraint register, gap register, analysis method, and idea-card template.

## Analysis Procedure

1. Create at least three concepts, including a source-independent/manual baseline.
2. Describe complete candidate outcomes, not component feature lists.
3. State assumptions, inputs, outputs, human checkpoints, degraded mode, and exclusions.
4. Apply each veto condition before scoring.
5. Score all surviving concepts using the same 0-to-4 criteria and written evidence.
6. Conduct cross-functional challenge review.
7. Recommend select, combine, defer, reject, research more, or stop.

## Required Participants and Reviewers

Product, career/domain, frontend, backend, architecture, data, AI, source, privacy/legal, security, accessibility, quality, and operations lenses. Agent reviews are labelled and do not count as human sign-off.

## Deliverables

- Idea cards under [`02-ideation-scope/02-ideas`](../../../02-ideation-scope/02-ideas/README.md)
- [`concept-scorecard.md`](../workpapers/concept-scorecard.md)
- [`rejected-options-register.md`](../workpapers/rejected-options-register.md)

## Dependencies

`ATS-003`, `ATS-004`, and `ATS-005` complete and reviewed.

## Risks and Stop Conditions

Do not select by total score when a veto condition is present. Stop if all concepts require blocked dependencies or none offers a complete candidate outcome.

## Completion Evidence

Comparable cards, documented scores, veto results, challenge-review findings, recommendation, rejected-option rationale, and named human concept decision.

## Human Approval

The product owner selects the concept after required consultation. AI consensus cannot make the selection.
