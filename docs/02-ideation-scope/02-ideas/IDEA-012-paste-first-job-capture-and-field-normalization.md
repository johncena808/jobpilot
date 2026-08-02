---
id: IDEA-012
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-004
  - ../01-opportunities/opportunity-map.md#opp-005
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/matrices/portal-field-matrix.md
  - ../../01-analysis-research/04-synthesis/reports/sector-profile-library/README.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-002-source-policy.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-004-data-consent-retention.md
---

# IDEA-012 - Paste-First Job Capture and Field Normalization

## Candidate Outcome

Let a candidate paste a job posting, require the job URL as the source
reference, and see a structured job record with raw source text, extracted
fields, missing fields, and AI-assisted suggestions for skills, experience,
work arrangement, benefits, tools, certifications, culture, pay, and
closing/expiry date. The extraction should examine both structured page fields
and the full supplied job-description text, so information embedded in prose
can be surfaced alongside information shown as a page field.

Where explicitly stated, the structured record should also capture location,
work arrangement, shift or schedule pattern, employment and contract type,
fixed-term duration, renewal wording, licence or registration requirements,
career-stage signals, and role accessibility or accommodation information.

No decision field is compulsory for a job to be captured. Each field must show
whether it was found in a structured field, found in the description text, not
stated in the supplied content, or not assessed because the candidate supplied
only a partial listing or snippet.

## Research Disposition

The analysis supports a paste-first capture layer, but this remains a later
gated concept until source permission, provenance, freshness, AI review,
field-level missingness, and retention controls are defined. AI may suggest
structure, but it must not silently fill unknown salary, work arrangement,
benefits, or expiry-date fields as if they were present in the source.
It may extract an explicit statement from description prose, but absence from
that text is not evidence that the employer does not offer or require it.

## Constraints to Carry Forward

- Require a source URL for every captured posting.
- Preserve the pasted job text and source metadata as the raw record.
- Attach every extracted value to an evidence span and label whether it came
  from a structured field or description text.
- Show each field as `structured`, `description`, `candidate-supplied`, `not
  stated`, or `not assessed`; retain `inferred` and `unverified` as distinct
  states when applicable.
- Do not block capture or comparison because salary, work arrangement,
  location, benefits, eligibility, shifts, closing date, or another field is
  absent. Let the candidate note or ask the employer about material unknowns.
- Extract role constraints from both structured page fields and description
  text: location, work arrangement, shift or schedule pattern, employment and
  contract type, fixed-term duration, renewal wording, licence or registration
  requirements, career-stage signals, and source-stated accessibility or
  accommodation information. Attach evidence spans and preserve raw wording.
- Do not infer contract duration, renewability, licence equivalence, work
  arrangement, accessibility, or a candidate's accessibility needs when the
  source does not explicitly state them.
- Preserve whether a stated skill or experience requirement is `mandatory`,
  `preferred`, or `unseparated`, with its evidence span. Do not turn
  `preferred` into mandatory, or infer a category where the source is vague.
- Surface mandatory, preferred, useful, and optional fields separately so the
  user can see what is present and what still needs confirmation.
- Keep AI output reviewable and editable, not authoritative.
- Keep raw text, URL capture, and manual field entry or correction usable when
  AI extraction is unavailable, fails, or is not selected. Display the AI
  state as unavailable or not run; do not block the candidate from saving the
  record.
- Use a sector profile only to label source-stated terminology and capture
  relevant extensions. It must never fill a missing licence, registration,
  clearance, shift, physical, language, or accessibility field by inference.
