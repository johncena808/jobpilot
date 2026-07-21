---
id: SRC-GOOGLE-INDEXING
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: Google Indexing API

| Dimension | Assessment |
|---|---|
| Owner/type | Google; search-index notification API |
| Intended use | Notify Google when a site owner's JobPosting pages are added, changed, or removed |
| Live job retrieval | No |
| Access/cost | Free; service account, Search Console ownership verification, and API enablement required |
| Default quota | 200 publish requests/day, 180 metadata requests/minute, 380 total requests/minute; approval for more |
| Fields | URL updated/deleted notification and last notification metadata |
| Singapore coverage | Global mechanism, but no jobs-search inventory |
| Provenance | Caller must own/verify the URL; this is strong for publishing but irrelevant to third-party retrieval |
| Failure/degradation | Spam controls, quota, ownership failures, indexing delay; successful notification does not guarantee indexing |

## Classification

`research_only` for future employer/publisher integration design. It is not a JobPilot job-source API.

Official documentation: [Indexing API quickstart](https://developers.google.com/search/apis/indexing-api/v3/quickstart).
