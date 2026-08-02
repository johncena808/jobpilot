---
id: IDEA-011
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-003
  - ../../01-analysis-research/03-findings/application-resume-and-recruiter-workflow/FIND-fair-candidate-information-boundary.md
  - ../../01-analysis-research/03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/reports/sector-profile-library/README.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-004-data-consent-retention.md
---

# IDEA-011 - Structured Candidate Registration and Profile Builder

## Candidate Outcome

Let a candidate register a structured profile with contact details, work
experience, skills, skill categories, projects, and certifications with URLs,
then map which skills were used in which job or project.

Each certification record should retain the certificate name, issuer, URL, and
an optional candidate-supplied PDF reference or attachment. JobPilot presents
this evidence for the candidate to use; employer verification and acceptance
remain the employer's responsibility.

## Research Disposition

The analysis supports this only as a later candidate-data foundation. It is
useful for evidence organisation and future AI assistance, but it remains
gated until purpose, consent, retention, correction, deletion, and field-level
provenance controls are approved.

## Constraints to Carry Forward

- Keep contact details, experience, skills, categories, projects, and
  certifications user-entered or user-confirmed.
- Let the candidate tag skills to jobs and projects, but keep the mapping
  editable and reviewable.
- Prefer URLs for certifications and evidence references rather than copying
  opaque files when a link is available.
- When a certificate PDF is retained, make it an optional candidate-controlled
  attachment with edit and deletion controls under the later data-retention
  gate.
- Do not share profile, certification, contact, experience, project, or skill
  data with employers, recruiters, employment agencies, job portals, or other
  third parties.
- Do not assess credential credibility, recommend courses, or claim that a
  certificate will satisfy a role requirement or improve hiring outcomes.
- Do not treat this as a first-scope resume ingestion or sensitive-data
  capture flow.
- Use sector-profile terminology only as optional, candidate-reviewable context.
  It must not trigger collection or inference of licences, registration,
  clearance, health, physical ability, language ability, or eligibility.
