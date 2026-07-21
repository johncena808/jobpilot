---
id: SRC-JOOBLE
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: Jooble REST API

| Dimension | Assessment |
|---|---|
| Owner/type | Jooble; global aggregator/search API |
| Live search | Yes; keyword, location, radius, salary, pagination, and company-search parameters |
| Singapore coverage | Singapore-local Jooble site exists, but API result coverage and quality were not verified |
| Access | Public [key request form](https://jooble.org/api/about); key required |
| Cost/rate limits | Not stated in reviewed public API documentation |
| Intended API use | Webmasters/portals may display Jooble search results in their own design |
| Fields | Title, location, snippet, salary, source, type, link, company, updated timestamp, and ID |
| Terms/provenance | [General terms](https://jooble.org/info/terms) disclaim third-party content accuracy/availability and require compliance with third-party terms; API-specific retention/attribution details remain unclear |
| Freshness | `updated` exists, but whether it is source-published, Jooble-ingested, or reindexed time needs confirmation |
| Failure/degradation | Unknown quotas, mixed source permissions, redirects, duplication, stale third-party content, key revocation |

## Classification

`experimental`; not launch-approved.

## Follow-Up Gate

Get written answers on Singapore coverage, pricing, rate limits, attribution, retention/deletion, canonical source URLs, source-owner permissions, closure detection, and production use before making any request.
