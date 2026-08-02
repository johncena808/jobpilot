---
id: IDEA-017
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-003
  - ../01-opportunities/opportunity-map.md#opp-006
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/reports/sector-profile-library/README.md
  - ../../01-analysis-research/04-synthesis/gaps/pending-research/GAP-004-sector-profile-library-and-terminology-research.md
  - ./IDEA-012-paste-first-job-capture-and-field-normalization.md
  - ./IDEA-016-sector-contextual-skill-evidence-matching.md
---

# IDEA-017 - Sector Terminology and Job-Language Explainer

## Candidate Outcome

When a candidate captures a job posting, let them select a source-stated
sector term, acronym, role phrase, or regulatory expression and understand it
before creating a profile or receiving a suitability comparison. The explainer
shows the exact source term and evidence span, a bounded plain-language
context, the applicable sector or role context, possible cross-sector
ambiguity, related source-stated constraints, and an official reference where
one exists.

The candidate can save a private note or add a clarification question. If
JobPilot lacks sufficient source-backed context, it says `not explained` or
`not assessed`; it does not guess.

## Research Disposition

The sector-profile library shows that terms such as `operations`, `security`,
`engineer`, `licence`, `service`, `crew`, and `support` can have materially
different meanings by role and sector. `IDEA-012` can capture the original
term, and `IDEA-016` can use it in a later sector-aware comparison, but neither
gives the candidate a source-grounded explanation before matching.

This is a later, gated concept. The design must first establish a versioned
terminology registry, accountable source review, and a safe unknown path. The
library is a design input; it is not a complete universal taxonomy.

## Candidate Flow

1. `IDEA-012` captures supplied job text, source fields, and evidence spans.
2. The explainer highlights only a registry-matched term or a candidate-selected
   phrase; it never hides the original job wording.
3. The candidate opens an explanation that shows the term's source context,
   sector scope, plain-language explanation, ambiguity note, linked source,
   and related stated requirement if applicable.
4. The candidate may save a private note, mark the term for follow-up, or add
   a clarification question. These actions do not change the source record,
   application status, or candidate profile.
5. If the candidate later chooses `IDEA-016`, the candidate reviews the sector
   classification before any sector-specific evidence comparison is shown.

## Design Prerequisite: Terminology Registry Governance

Design must create a versioned registry rather than use an unbounded glossary
or model memory. Each term record requires:

| Registry field | Required record |
| --- | --- |
| Identity | Stable term ID, canonical label, source spellings, abbreviations, and locale. |
| Scope | Applicable sector profiles, role families, jurisdiction, and explicit exclusions. |
| Explanation | Bounded plain-language context, including what the term does not establish. |
| Source hierarchy | Authority type, source URL, source title, publication/update date, retrieval date, and source excerpt or context. |
| Ambiguity | Cross-sector meanings, disambiguation cues, and conditions for showing `not explained`. |
| Constraint relationship | Related source-stated licence, registration, schedule, site, safety, or assessment term, without inferring candidate status. |
| Inference boundary | Prohibited conclusions, such as equivalence, professional standing, eligibility, capability, or employer fit. |
| Review control | Accountable content owner, required sector reviewer, approval state, version, effective date, and refresh trigger. |

Use this authority hierarchy for the meaning of a term:

1. The supplied job posting is authoritative only for how the term is used in
   that specific role; preserve its wording and evidence span.
2. A statutory regulator, professional board, or named government authority is
   preferred for a regulated licence, registration, authorisation, or defined
   legal requirement.
3. An official government or sector-skills framework is preferred for an
   occupation, role-family, or sector-vocabulary definition.
4. An accountable standards or professional body may be used where it is the
   recognised authority for the specific technical term.
5. Employer pages, training-provider claims, community glossaries, model
   output, and candidate text can provide context only. They cannot become the
   authoritative definition without accountable review and a higher-authority
   source where one is available.

If sources conflict, are stale, do not apply to the role's jurisdiction, or do
not define the term in sufficient context, the registry must return `not
explained` or `context incomplete`, not a blended answer.

## Constraints to Carry Forward

- Present source wording before any explanation and visibly distinguish job
  source fact, registry context, candidate note, and unknown.
- Do not infer that a candidate has a skill, licence, registration,
  authorisation, clearance, language ability, physical ability, eligibility,
  or professional standing because a term appears in a job or profile.
- Do not turn a term into a requirement unless the supplied source explicitly
  states it as such; preserve `mandatory`, `preferred`, or `unseparated`.
- Do not collect or request licence numbers, credential documents, employer
  records, health information, or other sensitive evidence for explanation.
- Preserve multi-sector and disputed contexts; do not force every role into a
  single profile.
- New terms, aliases, or changed meanings require accountable review before
  they appear as source-backed explanations. Candidate text must not train or
  silently expand the registry.
- A model may later rephrase an already approved, retrieved registry record,
  but cannot supply a new definition, choose authority, or remove uncertainty.
  That path remains subject to `IDEA-005` evaluation and provider gates.

## Validation Questions

- Can candidates distinguish original job wording, a registry explanation,
  and a candidate note?
- Can they understand a term's bounded context without mistaking it for a
  suitability, licence, or eligibility conclusion?
- Do the `not explained` and cross-sector-ambiguity states prevent misleading
  interpretation better than a generic glossary?
- Can the registry remain current with practical review ownership and refresh
  triggers across the initial sector profiles?
