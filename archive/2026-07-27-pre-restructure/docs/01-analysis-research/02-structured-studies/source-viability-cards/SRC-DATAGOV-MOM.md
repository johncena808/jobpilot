---
id: SRC-DATAGOV-MOM
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: data.gov.sg MOM Vacancy Data

| Dimension | Assessment |
|---|---|
| Owner/type | Ministry of Manpower via data.gov.sg; official government open data |
| Intended use | Singapore vacancy and industry/occupation market context |
| Individual jobs | No |
| Access/cost | Free API; unauthenticated, development-key, and production-key tiers |
| Licence | Singapore Open Data Licence; dataset page provides citation text |
| Fields | Quarter, occupation/industry labels, vacancy counts, dataset metadata |
| Freshness | Explicit dataset update/history; quarterly rather than live |
| Rate limits | [Published](https://guide.data.gov.sg/developer-guide/api-overview/api-rate-limits) per 10 seconds; 429 on excess |
| Provenance | High: named agency, survey source, methodology notes, dataset ID and update date |
| Degradation | API 429/availability, schema/version changes, quarterly lag, aggregate data misread as individual availability |

## Classification

`market_analysis_only` and suitable for attributed market context. It cannot satisfy the live-job source gate.

## Implementation Constraint

Always display source agency, dataset title, retrieval/update date, unit, and methodology limitation. Cache only within the licence and freshness policy.
