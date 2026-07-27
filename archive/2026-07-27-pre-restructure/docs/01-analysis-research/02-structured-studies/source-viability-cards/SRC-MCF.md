---
id: SRC-MCF
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: MyCareersFuture

| Dimension | Assessment |
|---|---|
| Owner/type | Skills & Workforce Development Agency; official Singapore government job portal |
| Singapore relevance | High; current public material describes it as a service for Singapore Citizens and PRs, with open job browsing/search |
| Intended use | Direct candidate navigation and desk research; proposed live listing discovery |
| Public access | Human browsing/search without Singpass per the [current FAQ](https://static.mycareersfuture.gov.sg/docs/mycareersfuture_sg_user_faqs.pdf); login needed for some candidate services |
| API/feed | No public listing-search API found in targeted official-domain searches |
| Terms | [Terms](https://employer.mycareersfuture.gov.sg/terms-of-use) restrict reproduction, caching, linking/framing, and content reuse without permission |
| Attribution/retention | No authorised product terms found; do not infer from public visibility |
| Fields | Rich cards/details include title, company, region, type, salary, posted age, seniority/category, application count, and detail content |
| Identity/freshness | Public URLs include IDs and listing state, but reuse permission and authorised freshness contract are absent |
| Technical evidence | Repository adapter passed three query-relevant searches/details on 19 July 2026; this is not permission |
| Failure/degradation | Dynamic rendering, expiry pages, login-gated actions, changing terms, and no service contract |

## Classification

- Public desk research/direct user navigation: `research_only`.
- Automated live listing ingestion: `unavailable` until written permission or an authorised API/feed is documented.

## Follow-Up Gate

Obtain source-owner confirmation covering access method, linking, retained fields, attribution, caching, freshness, deletion/expiry, rate limits, and production use.
