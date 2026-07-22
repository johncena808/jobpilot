---
id: ATS-WP-005
status: ready-for-human-review
owner: product-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-006-concept-generation-and-comparison.md
  - ../analysis-method.md
  - ./problem-opportunity-map.md
  - ./constraint-register.md
  - ./assumption-and-gap-register.md
---

# Concept Scorecard

## Candidate Concepts

| Concept | Complete candidate outcome | Research-informed initial disposition |
|---|---|---|
| `CPT-001` Provenance-first role comparison | Enter known roles, compare decision fields, and see explicit provenance, unknown, stale, and contradictory states. | Advance |
| `CPT-002` Candidate-controlled application planner | Plan artefacts, deadlines, assessments, interviews, acknowledgements, and personally confirmed status. | Advance; assess combination with `CPT-001` |
| `CPT-003` Truthful experience evidence map | Connect requirements to editable, candidate-confirmed evidence without universal ATS or hiring scores. | Defer from first scope; revisit as a later evidence workflow after data gates |
| `CPT-004` Automated live job discovery | Search and ingest live third-party jobs across sources. | Do not advance until source approval and semantic-quality vetoes are cleared |
| `CPT-005` AI-driven job matcher & detail extractor | Use AI for job-text extraction, candidate profile management, inspectable suitability matching, and workflow help. | Do not advance to `Now`; hold as a gated experiment after non-AI baseline |

## Provisional Comparative Scoring

Scores use the 0-to-4 method in [`analysis-method.md`](../analysis-method.md). They are an analyst starting point, not the human concept decision.

| Criterion | CPT-001 | CPT-002 | CPT-003 | CPT-004 | CPT-005 |
|---|---:|---:|---:|---:|---:|
| Evidence fit | 3 | 3 | 2 | 2 | 2 |
| Candidate outcome | 3 | 3 | 3 | 3 | 3 |
| Cross-industry coverage | 3 | 3 | 3 | 3 | 3 |
| Source independence | 4 | 4 | 4 | 0 | 3 |
| Human control | 4 | 4 | 3 | 2 | 2 |
| Data minimisation | 4 | 4 | 1 | 3 | 2 |
| Accessibility/degradation | 3 | 3 | 3 | 2 | 2 |
| Safety/fairness | 3 | 3 | 2 | 1 | 1 |
| Technical testability | 4 | 4 | 3 | 2 | 2 |
| Learning/reversibility | 4 | 4 | 2 | 1 | 2 |
| **Total / 40** | **35** | **35** | **26** | **19** | **22** |
| **Veto** | None identified | None if candidate-confirmed | First-scope personal-data dependency | Unapproved live source | AI-essential value and unresolved gates |

## Initial Recommendation for Challenge Review

Evaluate a bounded combination of `CPT-001` and the planning portion of `CPT-002`: candidate-entered known roles, explicit information state, comparison, and candidate-controlled next steps. Preserve `CPT-003` for later evidence work; do not advance `CPT-004` or `CPT-005` until their vetoes are cleared through separate decisions.

## Required Challenge Review

- [ ] Career/domain: contrasting industries and non-office contexts
- [ ] Product/research: value hypothesis and manual burden
- [ ] Source/privacy/legal: source, linking, data, and employment-agency boundary
- [ ] Technical/data/AI: identity, provenance, fixtures, provider, and degraded mode
- [ ] Accessibility/security/quality/operations: failure, harm, support, and measurable acceptance
- [ ] Named human concept disposition and rationale
