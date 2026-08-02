---
id: FIND-GAP-004
status: researched
owner: research-team
last-reviewed: 2026-08-02
authority: finding
human-approval-required: true
links:
  - ../../04-synthesis/gaps/pending-research/GAP-004-sector-profile-library-and-terminology-research.md
  - ../../04-synthesis/reports/sector-profile-library/README.md
  - ../../04-synthesis/reports/singapore-industry-comparison.md
  - ../../05-analysis-to-scope/workpapers/assumption-and-gap-register.md
  - ../../../02-ideation-scope/02-ideas/IDEA-016-sector-contextual-skill-evidence-matching.md
---

# FIND-GAP-004 - Sector Profiles Establish a Design Handover, Not Cross-Sector Validation

## Observation

The sector-profile library now contains six focused desk-research profiles:
technology and digital; finance and professional services; public-sector and
regulated roles; healthcare, education, and social services; culinary,
hospitality, and customer operations; and aviation, engineering, and
operations. Each profile separates sourced terminology from hypotheses,
preserves source-stated constraints, records cross-sector ambiguity, and
defines a candidate-controlled design boundary.

## Interpretation

A shared JobPilot workflow can retain a common core of candidate-entered
evidence, source-stated job facts, explicit requirement status, provenance,
unknowns, and manual review. It cannot use one universal industry vocabulary.
Terms such as `operations`, `service`, `security`, `engineer`, `licence`,
`crew`, `compliance`, and `support` require sector and role context before
they can be used in a comparison explanation.

The profiles therefore support a reviewable sector classification before a
role-specific explanation. They also demonstrate why work conditions,
registration or licence language, location, schedule, site, assessment, and
accessibility information must remain source-stated and optional extensions,
not an office-job default or inferred candidate characteristic.

## Design and Ideation Consequence

- `IDEA-011` and `IDEA-012` should preserve common fields plus source-stated
  sector extensions and explicit `not stated` or `not assessed` states.
- `IDEA-016` may use the library as a terminology context only after the
  candidate can review or correct the sector classification. It must not
  convert terminology into skill equivalence, eligibility, or a hiring score.
- `IDEA-017` can expose a bounded explanation of source-stated sector terms
  before matching, but only from a versioned, attributable registry with an
  explicit `unknown` state for terms that lack sufficient context.
- Every candidate flow must remain usable when no sector profile applies, a
  role crosses multiple profiles, or required context is unknown.
- Concept evaluation must use contrasting contexts, including operational or
  non-PMET and specialised, regulated, or PMET scenarios.

## Limitation

This is a desk-research handover, not direct evidence that every profile fits
candidate behaviour, all sectors, or all life-stage/accessibility combinations.
No profile has accountable domain approval, and no direct-user scenario study
has occurred. The underlying `GAP-004` remains open until those checks are
completed; this finding does not approve a sector taxonomy, matching rule,
regulated interpretation, data collection, feature, or release.
