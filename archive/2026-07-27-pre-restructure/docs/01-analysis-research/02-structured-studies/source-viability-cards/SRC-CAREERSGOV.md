---
id: SRC-CAREERSGOV
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: Careers@Gov

| Dimension | Assessment |
|---|---|
| Owner/type | Public Service Division, Prime Minister's Office; official public-service job portal |
| Singapore relevance | High for public-sector and regulated roles; not cross-market coverage |
| Intended use | Desk research, direct candidate navigation, proposed public-service listing discovery |
| Public access | Human browsing and direct listing pages |
| API/feed | No public listing-search API found; public project reporting mentions internal HRP APIs, not public reuse rights |
| Terms | [Terms](https://www.careers.gov.sg/terms-of-use) prohibit reproduction/distribution without permission and require permission for linking/framing or similar activity |
| Fields | Agency, title, employment type, closing date/countdown, responsibilities, requirements, employer profile, apply action |
| Quality | Strong closing-state and application-process signals; salary and structured workplace location were absent in the sampled pages |
| Technical evidence | Repository adapter passed but returned the same unrelated detail result for three distinct query bundles on 19 July 2026 |
| Failure/degradation | Search-result identity/relevance defect, closed pages in indexes, no public permission or SLA |

## Classification

- Public desk research: `research_only`.
- Automated live listing ingestion or redistribution: `unavailable` pending written permission.

## Follow-Up Gate

Seek a documented PSD/portal integration route and written treatment of canonical links, retained metadata, expiry, attribution, and rate limits.
