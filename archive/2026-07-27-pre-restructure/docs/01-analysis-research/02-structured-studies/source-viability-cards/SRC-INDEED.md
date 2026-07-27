---
id: SRC-INDEED
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: Indeed

| Path | Assessment | Classification |
|---|---|---|
| Indeed Singapore website | Human job search is public; [terms](https://sg.indeed.com/legal?hl=en_SG) prohibit bots, scrapers, spiders, AI/agentic automated access, data mining, extraction, and content reuse without written permission. | `scraper_prohibited` |
| Job Sync API | Partner/ATS API to send, update, expire, and manage a partner's jobs; terms require near-real-time parity and restrict use to the documented purpose. | `partner_gated` |
| Hiring Lab API | Posting indices, remote-work share, wages, AI-job measures, and coverage metadata; not individual listings. | `market_analysis_only` |

## Data and Quality

- Public cards/details vary in salary, work arrangement, posted date, employment type, and application handoff.
- Direct detail URLs include a stable `jk` value, but JobPilot has no permission to ingest or retain it as a feed key.
- The repository adapter's successful benchmark proves technical reachability only.
- Search indexes and click/redirect URLs can become stale or lead to external ATS pages.

## Follow-Up Gate

Use Hiring Lab only after its country-coverage query confirms Singapore and attribution requirements are implemented. Any job-search or content access requires a specific written Indeed agreement.
