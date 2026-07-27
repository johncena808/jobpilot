---
id: SYN-PORTAL-FIELDS-001
status: researched
owner: research-source-lane
last-reviewed: 2026-07-21
authority: synthesis
links:
  - ../../research-plan.md
  - ../../02-structured-studies/listing-taxonomy/listing-sample-36.md
  - ../../03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../decision-inputs/dec-002-source-policy.md
---

# Portal Field Matrix

## Evidence Base

The matrix synthesizes the 36-listing public-surface sample across MyCareersFuture, Careers@Gov, JobStreet, and Indeed. Counts refer to the captured card or detail surface, not the entire portal schema.

| Field | Observed presence | Commonality | Quality pattern | User decision risk | Normalization rule |
|---|---:|---|---|---|---|
| Role title | 36/36 | Common | Prominent but may include seniority, contract, salary, or recruiter tags in free text | Title similarity can overstate role fit | Preserve source title; derive normalized title separately with confidence |
| Employer or agency | 36/36 | Common | Agency/recruiter can be shown instead of end employer; public sector uses agency | Scam, conflict, and duplicate risk when true employer is unclear | Separate `advertised_by`, `employer`, and `agency`; never invent end employer |
| Location | 27/36 | Common/variable | Region, locality, postal address, or generic Singapore; absent as structured field on sampled public-sector pages | Commute/site constraints can be hidden | Preserve raw location and optional normalized region; no distance inference without coordinates/source |
| Work arrangement | 5/36 | Rare but critical | Remote, hybrid, on-site, flexi-hours, or benefits prose; frequency usually absent | Candidate may misread occasional flexibility as remote work | Controlled enum plus raw text and `unknown`; require source evidence |
| Employment type | 31/36 | Common/variable | Permanent, full-time, fixed term, contract, contract/temp, internship; combinations occur | Contract duration and benefits assumptions | Multi-value controlled vocabulary; retain raw label and duration separately |
| Seniority/experience | About 17/36 | Variable | Portal level, years, title wording, or absent; source taxonomies disagree | Matching can reject viable transitions or promote over-senior roles | Store source level and years separately; normalized band remains uncertain |
| Salary/pay range | 13/36 | Variable | Complete on sampled MCF cards, partial elsewhere, absent in sampled Careers@Gov pages; monthly/annual and estimates can mix | Time wasted and misleading comparisons | Amount min/max, currency, period, source/estimate flag, components/exclusions, `unknown` |
| Responsibilities/role summary | 27/36 | Common/variable | Full detail sections versus short search-card snippets | Snippet-only matching can miss role substance | Mark `snippet` versus `full`; do not present snippet as complete description |
| Mandatory requirements | 16/36 | Variable | Frequently merged with preferred qualifications or free prose | False hard filters and unjustified match scores | Extract as candidate claims only with exact evidence span; otherwise `unseparated` |
| Preferred requirements | Fewer than 10/36 | Rare | Often words such as preferred/advantageous embedded in prose | Optional skills can be mislabelled mandatory | Preserve modality and source text; no promotion to mandatory |
| Licence/registration/eligibility | 1/36 explicit | Rare but critical | SNB registration appeared explicitly; citizenship/security and programme eligibility can be implicit or absent | Applying may be impossible or harmful | Separate legal/licence/eligibility fields; default `unknown`, never infer citizenship |
| Shift/schedule/travel | Fewer than 6/36 | Rare but critical | Shift system, holidays, on-site, travel, or absent | Accessibility/caregiving conflict | Separate schedule/travel constraints; surface unknowns before fit recommendation |
| Application route | About 18/36 visible | Variable | Portal apply, account gate, external employer site, or generic apply action | User may think JobPilot submitted or track the wrong state | Store `route_type`, canonical target, login gate; user confirmation required before `Applied` |
| Published/listed date | 25/36 | Common/variable | Relative age, absolute posting date, or absent | Relative values become stale | Store raw value, interpreted timestamp, retrieval timestamp, and interpretation confidence |
| Updated date | Rare | Rare | Jooble API offers `updated`; public cards seldom distinguish update from publish | Old content may appear fresh after repost/update | Keep published/updated/retrieved distinct; never overwrite source dates |
| Closing/expiry date | 10/36 | Rare/source-specific | Strong on Careers@Gov; badge/countdown/absent elsewhere | Candidate may prepare for a closed job | Store exact/relative closing plus availability check; warning as deadline approaches |
| Availability state | Variable | Variable | Open, closing soon, closed, expired page, redirect, or unknown | Stale recommendations waste time and erode trust | State machine with reason, checked time, and source evidence; unknown is first-class |
| Source posting ID/canonical URL | 12/36 captured | Variable | Direct pages expose IDs; card evidence did not always expose individual links | Duplicate/redirect and provenance failures | Use only where terms permit; keep source, ID, canonical URL, redirect lineage |
| Application count/reply signal | MCF cards only in this sample | Rare/source-specific | Application count and typical reply time may be source-derived or delayed | Creates unjustified competition/hiring-probability inference | Treat as volatile source metadata; never convert into odds |
| Benefits | Variable | Variable | Structured chips or prose; may be generic employer copy | Candidate may assume every benefit applies | Store as source claims with scope/uncertainty; do not infer compensation value |

## Minimum Product-Safe Record

For any approved source, the product record must carry:

```text
source_owner
source_brand
source_classification
source_posting_id (nullable)
canonical_url
advertised_by
employer (nullable)
title_raw
location_raw (nullable)
employment_type_raw (nullable)
salary_raw (nullable)
description_scope = snippet | full | unknown
published_at_source (nullable)
updated_at_source (nullable)
closes_at_source (nullable)
retrieved_at
last_availability_check_at
availability_state
availability_reason
attribution_text
field_missingness[]
```

Derived normalized fields must never replace the raw source evidence. Each derived value needs a transformation version and confidence.

## Design Implications

- Unknown and unavailable values must be visible, not filled by AI.
- Filter UI must distinguish required filters from preferences and warn about missing source data.
- Comparisons should prioritize rare decision-critical constraints before similarity scores.
- Source, retrieval time, closing state, and direct-link action must remain visible on every job card/detail.
- Candidate confirmation is required before changing status to `Applied`.
