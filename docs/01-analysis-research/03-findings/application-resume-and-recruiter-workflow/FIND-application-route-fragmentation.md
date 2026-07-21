---
id: FIND-APP-ROUTE-001
status: complete
owner: application-workflows
last-reviewed: 2026-07-21
authority: finding
evidence_label: cross_source_pattern
confidence: medium-high
links:
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-public-service-application-routing.md
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-employer-selection-flows.md
  - ../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md
---

# Application Routes Fragment After Discovery

## Finding

Singapore candidates can discover a role in one place but complete it through another portal, an employer ATS, an institution-specific careers page, an email/contact route, or a physical walk-in process. The final route may add authentication, repeated fields, document requirements, assessments, or in-person steps that are not visible at discovery.

## Evidence Strength and Limits

Careers@Gov explicitly documents redirection to relevant portals. SingHealth branches to institution-specific channels. SIA publishes a role-specific walk-in route, while DBS, OGP and MOE publish different assessment and interview structures. The sample spans multiple industries but is not representative of all Singapore hiring, especially SMEs and high-volume frontline recruitment.

## MVP Implication

Prioritise application planning and tracking over automated apply: preserve source URL, final channel, employer, closing date, required artefacts, redirect/login state, candidate-confirmed submission, acknowledgement, and expected follow-up. A button click or portal redirect must never create an `Applied` record by itself.

## Decision Link

Supports a narrow, human-controlled `DEC-003` candidate workflow. It does not approve credential storage, portal automation, or external submission.
