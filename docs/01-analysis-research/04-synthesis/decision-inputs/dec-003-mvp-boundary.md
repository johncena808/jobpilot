---
id: DEC-003
status: ready-for-governance-review
owner: product-owner
last-reviewed: 2026-07-22
authority: decision-input
links:
  - ../../research-plan.md
  - ../matrices/portal-field-matrix.md
  - ../reports/research-synthesis.md
  - ../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md
  - ../../02-structured-studies/resume-and-ats-catalogue/resume-and-ats-practice-catalogue.md
  - ./dec-002-source-policy.md
  - ./dec-004-data-consent-retention.md
  - ./dec-005-ai-boundary.md
  - ../../00-research-operations/coverage-matrix.md
  - ../gaps/evidence-gaps.md
---

# DEC-003 - MVP Boundary

## Decision Question

What narrow, human-controlled outcome is supported by the evidence, and what must be deferred?

## Evidence Inputs

| Input | Status | Notes |
|---|---|---|
| Portal field matrix | Complete for limited claims | Common, variable, rare-critical, unknown, provenance, and freshness fields mapped from 36 purposively sampled, non-representative surfaces. |
| Application workflow map | Complete for limited claims | Flexible, repeatable candidate-visible stages and channel handoffs. |
| Resume/ATS catalogue | Complete for limited claims | Truthful tailoring practices separated from configurable vendor behaviour and ATS myths. |
| Interview map | Complete for limited claims | Cross-sector stage variation documented; frontline/SME detail remains a gap. |
| Findings | Complete for desk research | Market, source, application, resume/ATS, interview, AI, privacy, accessibility, scam, and operations findings linked. |

## Decision Evidence Map

| Evidence role | Direct records | Boundary effect |
|---|---|---|
| Listing structure and source limits | [`FIND-PORTAL-001`](../../03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md); [`FIND-PORTAL-002`](../../03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md); [`portal-field-matrix.md`](../matrices/portal-field-matrix.md) | Candidate-entered references, visible unknowns, and no assumed live source. |
| Candidate application control | [`FIND-application-route-fragmentation`](../../03-findings/application-resume-and-recruiter-workflow/FIND-application-route-fragmentation.md); [`application-and-interview-map.md`](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md) | Flexible plan and candidate-confirmed action state. |
| Resume and AI boundary | [`FIND-resume-and-ats-boundary`](../../03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md); [`FIND-ai-effectiveness-remains-unproven`](../../03-findings/ai-time-effort-and-trust/FIND-ai-effectiveness-remains-unproven.md) | Resume-free, non-AI first slice and no outcome prediction. |
| Safety, accessibility, and technical readiness | [`FIND-source-legitimacy-and-anti-scam`](../../03-findings/privacy-accessibility-and-operations/FIND-source-legitimacy-and-anti-scam.md); [`FIND-accessibility-fairness-and-degradation`](../../03-findings/privacy-accessibility-and-operations/FIND-accessibility-fairness-and-degradation.md); [`technical-readiness-and-evaluation.md`](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) | Human checkpoints, degradation, accessibility, synthetic evaluation, and no reliance on current adapters. |
| Coverage and unresolved evidence | [`coverage-matrix.md`](../../00-research-operations/coverage-matrix.md); [`evidence-gaps.md`](../gaps/evidence-gaps.md) | Requires multi-industry evaluation and keeps direct-user/source/legal evidence as later gates. |

## Boundary Draft

| Now | Next | Later | Never or explicitly excluded |
|---|---|---|---|
| User manual copy and paste of job text, source label, source URL as reference text, and minimal decision fields. Parsed fields are candidate-visible suggestions with evidence spans, provenance, unknown reasons, and user correction before reuse. | Authorised source integration and clickable navigation only after `DEC-002`; flexible application plan with channel, deadline, artefact, assessment, interview, and acknowledgement states. | User-confirmed experience evidence, resume import, versioned/diffed tailoring, interview preparation, candidate profiles, and optional AI only after `DEC-004`/`DEC-005` and evaluation. | Scraping prohibited sources; autonomous apply/messages; portal credential capture in first scope; hidden resume change; inferred `Applied`; universal ATS score; hiring/interview/offer odds; protected-characteristic scoring; fabricated qualifications. |
| Side-by-side comparison of candidate-entered or source-permitted facts and explicit `unknown` values, with retrieval/user-confirmation metadata where available. | Accessibility-tested comparison and tracker flows; source/provider degraded modes; anti-scam verification guidance. | Partner APIs, employer/ATS integrations, and consented research only after contract, licensing, and source approval. | Silent stale data, silent source substitution, or model-filled missing facts. |
| A non-AI, resume-free workflow that works with synthetic fixtures for build/test and at least two contrasting industry contexts. | Measured task completion, comparison effort, error/correction rate, citation completeness, freshness accuracy, accessibility defects, and safe degradation. | Outcome research such as interview or offer impact only under a separate longitudinal and ethical design. | Employment outcome guarantees, course/certification hiring promises, or claims that JobPilot verifies a recruiter/listing as safe. |

## Safe Early Success Measures

- completion of a candidate-controlled comparison and next-step plan;
- source/provenance and citation completeness;
- correct handling of missing, stale, closed, duplicate, or contradictory facts;
- comparison time and correction effort relative to a manual baseline;
- user-confirmed action integrity, including zero false `Applied` events;
- semantic extraction/error rate and rare-critical-field recall;
- keyboard, screen-reader, zoom/reflow, status, and error-recovery accessibility;
- successful non-AI and source/provider degraded-mode completion.

Do not use interview rate, offer rate, ATS pass rate, or employment outcome as an MVP success claim.

## Stop Conditions

- Essential value requires an automated source that is not `approved_launch`.
- The first slice requires resume, identity, sensitive data, AI, or stored portal credentials.
- A click, save, redirect, or model output can create `Applied` or another external-action state.
- Unknowns or source/model boundaries cannot be shown.
- The product cannot complete the essential task when AI or a source is unavailable.
- Singapore employment-agency licensing, source terms, privacy, accessibility, or security gates are unresolved for the proposed action.

## Downstream Validation

Ideation must validate the information hierarchy and essential outcome with synthetic cases. Later direct user research must test usefulness and burden. Design must produce source, data, accessibility, threat, failure, and evaluation contracts before build approval.

## Recommendation

`Narrow and proceed to ideation`: define a source-independent, candidate-controlled role comparison and application-planning MVP. Build against synthetic fixtures first. Treat automated discovery, resume processing, AI, and application execution as separately gated later capabilities.
