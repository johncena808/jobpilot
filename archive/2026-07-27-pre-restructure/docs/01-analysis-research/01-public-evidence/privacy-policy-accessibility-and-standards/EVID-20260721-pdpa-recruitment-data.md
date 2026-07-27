---
id: EVID-GOV-001
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
source_url: https://www.pdpc.gov.sg/data-protection-obligations
published_or_retrieved_date: 2026-07-21
method: official-regulatory-guidance review
stakeholder_lens: job seekers, recruiters, privacy and compliance stakeholders
streams: privacy, recruitment, data governance
industries: cross-industry
evidence_label: verified_public_fact
confidence: high
limitations: This is product research, not legal advice; exceptions and final processing arrangements require specialist review.
links:
  - ../../research-plan.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/data-boundary-provenance-and-retention.md
---

# Evidence Note: PDPA and Recruitment Data

## Question

What Singapore personal-data constraints are directly relevant to a job-search assistant?

## Method and Sources

Official PDPC material retrieved 2026-07-21:

- [Data Protection Obligations](https://www.pdpc.gov.sg/data-protection-obligations);
- [Advisory Guidelines on the PDPA for Selected Topics, revised May 2024](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/ag-on-selected-topics/advisory-guidelines-on-the-pdpa-for-selected-topics-%28revised-may-2024%29.pdf);
- [PDPC guidance for individuals at work](https://www.pdpc.gov.sg/individual/individual-components/work);
- [Advisory Guidelines on use of Personal Data in AI Recommendation and Decision Systems](https://www.pdpc.gov.sg/organisations/regulations-decisions/regulatory-guidance/advisory-guidelines-on-use-of-personal-data-in-ai-recommendation-and-decision-systems).

## Observations

1. The PDPC lists accountability, notification, consent, purpose limitation, accuracy, protection, retention limitation, transfer limitation, access and correction, and breach-notification obligations.
2. The employment guidance says a person who voluntarily submits an application may be deemed to consent to use of the supplied data to assess that application. A new or broader purpose may require notification and consent unless an exception applies.
3. Recruitment agencies remain subject to PDPA obligations, with a narrower obligation set possible when acting as a data intermediary under a written contract.
4. PDPC's individual guidance says an NRIC number generally is not needed at the job-application stage unless required by law.
5. PDPC's AI guidance addresses personal data used to develop, test, monitor, and deploy AI recommendation and decision systems. It does not make a model-generated inference automatically accurate, necessary, or fair.

## Interpretation

JobPilot cannot treat a resume as generic text. It is purpose-bound personal data. Consent to use it for one user-requested analysis does not establish permission for persistent profiling, provider training, unrelated recommendations, recruiter disclosure, or indefinite retention.

## Confidence and Limitations

High confidence in the regulatory source. Applicability depends on the final controller/intermediary roles, hosting, contracts, exceptions, and exact data flow. Legal review is needed before launch.

## Implication and Follow-Up

- The first product slice should work without NRIC, date of birth, photograph, full address, health data, family status, or other protected/sensitive information.
- Make purpose, recipient/provider, retention, deletion, and user control visible before processing a resume.
- Separate public job facts, user-entered facts, inferred matches, and model-generated text.
- Support correction and deletion; avoid retaining provider prompts and outputs by default.
