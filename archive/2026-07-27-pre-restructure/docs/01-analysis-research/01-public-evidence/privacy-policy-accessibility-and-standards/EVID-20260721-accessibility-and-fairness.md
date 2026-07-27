---
id: EVID-GOV-003
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
source_url: https://info.standards.tech.gov.sg/control-catalog/dss/
published_or_retrieved_date: 2026-07-21
method: official-government-standards review
stakeholder_lens: job seekers with access needs, employers, accessibility and compliance stakeholders
streams: accessibility, inclusion, fair employment
industries: cross-industry
evidence_label: verified_public_fact
confidence: high
limitations: Government digital-service standards are a relevant benchmark, not automatically a legal requirement for a private JobPilot product.
links:
  - ../../research-plan.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/quality-safety-accessibility-controls.md
---

# Evidence Note: Accessibility and Fair-Employment Baseline

## Question

Which current Singapore public standards and employment principles should shape inclusive JobPilot behaviour?

## Method and Sources

- [Singapore Digital Service Standards](https://info.standards.tech.gov.sg/control-catalog/dss/), updated 26 March 2026;
- [MOM Fair Consideration Framework](https://www.mom.gov.sg/employment-practices/fair-consideration-framework), retrieved 2026-07-21;
- [MOM fair employment practices](https://www.mom.gov.sg/employment-practices/good-work-practices/fair-employment-practices), retrieved 2026-07-21;
- [MOM Workplace Fairness Dispute Resolution Bill announcement](https://www.mom.gov.sg/newsroom/press-releases/2025/workplace-fairness--dispute-resolution----bill-press-release), 4 November 2025.

## Observations

1. The Digital Service Standards use WCAG Levels A and AA as the Singapore Government baseline and organise accessibility around perceivable, operable, understandable, and robust services.
2. MOM's Fair Consideration Framework says candidates should be considered fairly and not discriminated against on non-job-related characteristics.
3. MOM's fair-employment guidance says recruitment should be merit-based, including skills, experience, and ability to perform the job.
4. The Workplace Fairness Act has been passed, but MOM's November 2025 announcement targets end-2027 commencement. It should be tracked as an upcoming legal change, not described as already in force in July 2026.

## Interpretation

Accessibility and merit-based comparison should be design inputs from the start. A matching tool should not request or score protected characteristics, guess disability or health status, or convert absence of information into a negative candidate inference.

## Confidence and Limitations

High confidence in the official sources. Legal applicability and the Workplace Fairness Act commencement date must be refreshed before design freeze and launch.

## Implication and Follow-Up

- Adopt WCAG 2.x Level AA as the provisional product baseline and test keyboard, screen-reader, zoom, contrast, status messaging, error recovery, and plain-language behaviour.
- Allow unknown or not-disclosed values without penalty.
- Explain match reasoning using job-related evidence and permit correction.
- Never estimate hiring likelihood from age, race, sex, marital or pregnancy status, caregiving responsibilities, religion, disability, mental health, or inferred proxies.
