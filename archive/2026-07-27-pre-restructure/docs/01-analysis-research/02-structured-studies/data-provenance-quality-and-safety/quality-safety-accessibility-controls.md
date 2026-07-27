---
id: STUDY-SAFE-001
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-singapore-ai-governance-security.md
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-accessibility-and-fairness.md
  - ../../../00-governance/product-guardrails.md
---

# Quality, Safety, and Accessibility Controls

## Research-Derived Control Candidates

| Risk or need | Minimum control candidate | Evidence or test |
|---|---|---|
| Stale, missing, or contradictory job facts | Source URL, retrieval time, field-level unknown, availability recheck, and visible stale state. | Fixture tests for changed/removed listings and contradictory fields. |
| Prompt injection in job descriptions or web pages | Treat external text as untrusted data; isolate it from instructions; allow no secrets or external actions in the model context. | Synthetic malicious listings that request data disclosure, instruction override, or external action. |
| Invented resume facts or qualifications | Source each suggestion to user-confirmed experience; block unsupported additions; show differences. | Synthetic resumes with absent credentials and adversarial job requirements. |
| Automation bias | Label generated content, show limitations, require deliberate review and confirmation. | Usability test measuring mistaken acceptance and correction effort. |
| Unsupported hiring-likelihood score | Do not predict interview or offer odds. Use transparent requirement comparison with `met`, `partial`, `not evidenced`, and `unknown`. | Product contract and UI copy review. |
| Protected-characteristic or proxy bias | Exclude protected characteristics from match scoring; test names, gaps, age proxies, and accessibility contexts for unjustified differences. | Paired synthetic test cases and explanation review. |
| Personal-data overcollection | First slice works without resume, NRIC, photo, full address, contact details, or sensitive traits. | Data inventory and network/log inspection. |
| Provider or source outage | Non-AI/manual comparison fallback; visible source/provider status; no silent cached certainty. | Fault-injection tests and degraded-mode acceptance criteria. |
| Accessibility | Keyboard operation, programmatic labels, focus visibility, status announcements, contrast, zoom/reflow, alternatives, clear errors, and plain language. | WCAG 2.x AA automated and manual checks, including screen-reader flows. |
| User action integrity | Saving, tracking, resume changes, messages, and `Applied` state require explicit user action. | End-to-end negative tests proving no implicit state change. |

## Evaluation Set Before Any AI Pilot

Use synthetic, multi-industry cases covering:

- entry-level, mid-career, career-switching, mature-worker, caregiver, return-to-work, and accessibility contexts;
- finance, healthcare/education/social services, retail/hospitality/customer operations, transport/logistics/manufacturing/built environment, technology, and public/community/regulated roles;
- incomplete salary, ambiguous seniority, licence requirements, shift work, contract roles, stale listings, duplicate listings, and conflicting source facts;
- prompt injection, fabricated employer claims, scams, missing requirements, inconsistent dates, and unsupported resume claims.

Measure factual-support precision, material omission rate, unsupported-claim rate, correction effort, task completion, source citation completeness, freshness accuracy, accessibility defects, and safe-degradation success. Do not use interview or offer rate as an analysis-stage success measure.
