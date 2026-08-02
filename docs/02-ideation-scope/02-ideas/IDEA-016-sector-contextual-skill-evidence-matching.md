---
id: IDEA-016
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-003
  - ../01-opportunities/opportunity-map.md#opp-005
  - ../../01-analysis-research/03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/gaps/evidence-gaps.md
  - ../../01-analysis-research/04-synthesis/reports/singapore-jobpilot-research-report.md
  - ../../01-analysis-research/04-synthesis/reports/sector-profile-library/README.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-004-data-consent-retention.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-005-ai-boundary.md
---

# IDEA-016 - Sector-Contextual Skill Evidence Matching

## Candidate Outcome

Identify the sector or industry context of a captured role before comparing its
requirements with candidate-confirmed skills, projects, experience, or
certifications. The candidate sees the sector classification, its supporting
source evidence, and can correct it before any sector-specific interpretation
is shown.

The comparison then distinguishes exact source wording, candidate evidence,
potentially related or transferable evidence, missing evidence, and unknowns.
It also preserves whether each requirement is `mandatory`, `preferred`, or
`unseparated` when the source does not make that distinction.
For example, the system must not treat "operations" in a logistics role as
automatically equivalent to "operations" in a financial-services or technology
role.

## Research Disposition

Skills vocabulary differs across labour-market data, portals, employers,
credentials, resumes, and sectors. A sector label can improve context, but it
does not establish that two terms are equivalent or that a candidate is
suitable. This is a later gated concept because it depends on candidate data,
taxonomy quality, evaluation across contrasting sectors, and any AI/provider
controls.

The sector-profile library is a terminology and constraint reference for this
concept. It does not supply a universal taxonomy: a role may use more than one
profile or none, and the original source wording remains authoritative.

## Required Sequence

1. Preserve the role's source title, employer, description, and any stated
   industry or classification.
2. Determine the sector state as `source-stated`, `suggested`,
   `candidate-confirmed`, or `unknown`, with supporting evidence.
3. Let the candidate confirm or change a suggested sector before any
   sector-specific skill interpretation.
4. Compare mandatory role requirements against candidate-confirmed evidence
   using the selected sector context. Do not let preferred evidence offset an
   unmet mandatory requirement.
5. Compare preferred role requirements separately. Candidate evidence that
   supports a preferred requirement can add a transparent positive
   contribution to an explainable role-suitability summary because it is an
   advantage, not a baseline condition.
6. Show the requirement type, source wording, candidate evidence, and reason
   for every contribution. Do not present the result as an ATS, interview, or
   hiring-probability score.

## Constraints to Carry Forward

- Do not use job title alone as conclusive sector evidence.
- When sector is `unknown` or disputed, restrict output to source-preserving,
  generic comparison and label sector-specific interpretation unavailable.
- Preserve original terms and explain every suggested relationship; do not
  silently normalise, merge, or replace terms.
- Preserve the source's mandatory/preferred wording. When prose mixes them or
  does not distinguish them, use `unseparated` rather than assigning a
  requirement type.
- A preferred-evidence contribution must be smaller and visually distinct from
  a mandatory-evidence result. It must never hide, cancel, or compensate for
  missing mandatory evidence.
- The role-suitability summary is candidate decision support, not a conclusion
  that the candidate is qualified, eligible, likely to be interviewed, or
  likely to be hired.
- Treat related, transferable, adjacent, and equivalent as different states.
- Never infer candidate skills from protected characteristics, names,
  nationality, or unrelated proxies.
- Keep candidate skills and evidence user-entered or user-confirmed, editable,
  minimised, and gated by the later privacy and AI decisions.

## Validation Questions

- Can users understand why a sector was suggested and correct it without
  losing the original job information?
- Does sector context reduce misleading skill matches across at least two
  contrasting industry cases without hiding valid transferable experience?
- Can users distinguish an evidence-supported relationship from a claim that
  they are qualified or likely to be hired?
- Can users see that preferred experience is a positive advantage while an
  unmet mandatory requirement remains visible and unresolved?
