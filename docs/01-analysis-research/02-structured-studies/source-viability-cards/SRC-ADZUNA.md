---
id: SRC-ADZUNA
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: Adzuna Ads API

| Dimension | Assessment |
|---|---|
| Owner/type | Adzuna; job-ad aggregator API |
| Live search | Yes; [search endpoint](https://developer.adzuna.com/docs/search) retrieves job advertisements by keyword/location/country |
| Singapore coverage | Not verified without a key; do not assume the `sg` country parameter has adequate inventory |
| Access | Registration for `app_id` and `app_key` |
| Default limits | 25/minute, 250/day, 1,000/week, 2,500/month |
| Cost/use | Personal research permitted; organisational commercial/government/academic use has a 14-day validation period unless consent/licensing is obtained |
| Attribution | Displayed ads require `Jobs by Adzuna` branding/linking; research publications must acknowledge the Adzuna API |
| Retention | [Terms](https://developer.adzuna.com/docs/terms_of_service) require removal of acquired data on termination and restrict ongoing aggregation without consent |
| Fields | Result objects can include title/description, company, location, salary, category, dates, source/redirect URL, and geo fields |
| Freshness/provenance | Advertiser/aggregator timestamps and redirects need validation against canonical employers; source-owner rights are not inferred |
| Failure/degradation | Quota exhaustion, duplicate/stale ads, redirect changes, incomplete salary/identity, licence expiry |

## Classification

`experimental` for a bounded 14-day evaluation; not `approved_launch`.

## Evaluation Exit Criteria

Confirm Singapore result volume across six clusters, canonical employer/source URLs, stable IDs, duplicates, salary provenance, closure detection, terms for retained fields, production pricing, and required attribution. Obtain a written licence before ongoing launch use.
