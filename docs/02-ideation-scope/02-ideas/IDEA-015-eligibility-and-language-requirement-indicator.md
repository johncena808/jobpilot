---
id: IDEA-015
status: gated
owner: product-owner
last-reviewed: 2026-08-01
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-006
  - ../../01-analysis-research/03-findings/application-resume-and-recruiter-workflow/FIND-application-route-fragmentation.md
  - ../../01-analysis-research/03-findings/application-resume-and-recruiter-workflow/FIND-fair-candidate-information-boundary.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-004-data-consent-retention.md
---

# IDEA-015 - Eligibility and Language Requirement Indicator

## Candidate Outcome

When a candidate supplies job-posting text or pastes an application-stage
question they encountered themselves, flag explicit language, citizenship,
work-authorisation, sponsorship, licence, or similar eligibility requirements.
Show the original wording, whether it says `required`, `preferred`,
`advantage`, or is ambiguous, and tell the candidate what remains unassessed.

If the candidate has deliberately recorded a language capability, the
indicator may say that the supplied requirement is not reflected in that
candidate-entered record. It must use neutral language such as "not currently
recorded" rather than declaring the candidate ineligible.

## Research Disposition

Application routes can reveal extra questions only after a candidate enters a
portal or Easy Apply flow. JobPilot must not open, navigate through, answer,
or submit those flows on the candidate's behalf. This idea therefore relies on
candidate-supplied listing text and candidate-pasted application questions;
absence from those inputs means `not assessed`, not "no requirement".

## Constraints to Carry Forward

- Preserve the source wording and mark it as listing-stage or
  candidate-supplied application-stage content.
- Use visible states: `requirement detected`, `ambiguous`, `not currently
  recorded`, and `not assessed`.
- Do not infer languages, eligibility, citizenship, work-authorisation, or
  licence status from a name, nationality, education, experience, or any other
  proxy.
- Do not decide eligibility, discourage application, or promise that a role is
  suitable or unsuitable.
- Do not enter external application flows, click Easy Apply, answer questions,
  collect credentials, or create an `Applied` state.
- Keep candidate language data optional, editable, purpose-limited, and
  subject to the later profile and privacy gates.

## Validation Questions

- Can candidates understand the difference between an explicit requirement,
  an ambiguous statement, and a requirement JobPilot has not assessed?
- Does preserving the qualifier and source wording prevent the indicator from
  being mistaken for a rejection or legal eligibility decision?
- Can the workflow work fully when the candidate chooses not to record any
  language capability?
