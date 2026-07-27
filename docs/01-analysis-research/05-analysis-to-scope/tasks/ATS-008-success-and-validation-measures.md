---
id: ATS-008
status: ready-for-human-review
owner: product-and-quality-owners
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-006-concept-generation-and-comparison.md
  - ../../04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../../02-ideation-scope/04-scope-draft/success-measures.md
---

# ATS-008 - Success and Validation Measures

## Objective

Define measurable task outcomes, quality thresholds, harm guardrails, data treatment, and decision rules before delivery work begins.

## Decision Supported

Whether the selected MVP can produce credible evidence of usefulness and safety without employment-outcome claims.

## Inputs

Selected concept and boundary, safe early measures in `DEC-003`, constraint register, evidence gaps, and evaluation limitations.

## Analysis Procedure

1. Define candidate outcome, baseline, measure, unit, segment, method, threshold owner, and review cadence.
2. Separate success measures from non-negotiable guardrails.
3. Include task completion, comparison/correction effort, provenance completeness, semantic accuracy, unknown/freshness handling, accessibility, degraded mode, and candidate-action integrity.
4. Define synthetic multi-industry cases and later consented-user validation separately.
5. Specify privacy-safe collection and retention for any future telemetry.
6. Record thresholds as proposed until human quality and product approval.

## Required Participants and Reviewers

Product, quality/test, research, accessibility, privacy, security, data, technical, and operations owners; AI owner only where an AI experiment is separately proposed.

## Deliverables

- Draft update to [`success-measures.md`](../../../02-ideation-scope/04-scope-draft/success-measures.md)
- Measure links in the scope traceability matrix

## Dependencies

Same selected concept used by `ATS-007`; no measure may require a capability outside the proposed boundary.

## Risks and Stop Conditions

Do not use ATS pass, recruiter interest, interview, offer, employment, stress reduction, or time-saving claims without a suitable approved study. Stop if measurement requires unnecessary personal data.

## Completion Evidence

Every `Now` outcome has a measure and every critical harm has a guardrail, owner, evidence method, proposed threshold, and decision response.

## Human Approval

Product and quality owners approve thresholds; privacy and relevant domain owners approve data treatment. Agents may calculate but not accept thresholds.
