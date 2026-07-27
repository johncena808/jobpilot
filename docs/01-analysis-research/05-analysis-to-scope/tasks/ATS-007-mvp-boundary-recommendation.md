---
id: ATS-007
status: ready-for-human-review
owner: product-owner
last-reviewed: 2026-07-22
authority: plan
human-approval-required: true
links:
  - ./ATS-006-concept-generation-and-comparison.md
  - ../../04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../workpapers/scope-traceability-matrix.md
  - ../../../02-ideation-scope/04-scope-draft/mvp-scope.md
---

# ATS-007 - MVP Boundary Recommendation

## Objective

Define the smallest complete vertical candidate outcome for the selected concept and make every included, deferred, and prohibited capability explicit.

## Decision Supported

`DEC-003` MVP boundary, with dependencies on `DEC-001`, `DEC-002`, `DEC-004`, and `DEC-005`.

## Inputs

Selected concept, scorecard, opportunity map, constraint and gap registers, rejected options, and decision inputs.

## Analysis Procedure

1. Write one golden-path outcome in candidate language.
2. Define inputs, activities, outputs, human confirmations, exception states, and degraded completion.
3. Build Now/Next/Later/Never boundaries at capability level.
4. Trace every `Now` item to evidence, opportunity, decision, constraint, and measure.
5. Confirm source-independent, resume-free, non-AI completion.
6. Record dependencies, risks, blockers, and review triggers.
7. Draft the authoritative scope artefact without changing it to approved.

## Required Participants and Reviewers

Product owner with research, career/domain, source, privacy/legal, technical/architecture, accessibility, security, quality, and operations consultation.

## Deliverables

- [`scope-traceability-matrix.md`](../workpapers/scope-traceability-matrix.md)
- Draft update to [`mvp-scope.md`](../../../02-ideation-scope/04-scope-draft/mvp-scope.md)

## Dependencies

Human-selected concept from `ATS-006` and current disposition of all five decision inputs.

## Risks and Stop Conditions

Stop if the essential path requires an unapproved source, clickable link, resume, AI, personal data, credential, external action, or hides unknown, stale, contradictory, synthetic, or model-produced information.

## Completion Evidence

Traceable boundary, golden path, exception and degraded paths, dependencies, exclusions, stop conditions, and named owner/reviewer disposition.

## Human Approval

Only the accountable product owner and required approvers can approve `DEC-003` and the downstream MVP scope.
