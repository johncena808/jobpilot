---
id: SRC-JOBSTREET-SEEK
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: JobStreet and SEEK API

| Dimension | Website | SEEK partner API |
|---|---|---|
| Intended use | Candidate search and direct navigation | Recruitment-software integration for hirers, ads, apply, applications, and events |
| Singapore coverage | High | Explicit `SG` market under JobStreet |
| Access | Individual human use | Integration request, dashboard, mock playground, approval, live partner credentials |
| Terms | [JobStreet terms](https://sg.jobstreet.com/terms) prohibit automated access/search/copy/collection/mining unless a supplied interface permits it | [Developer introduction](https://developer.seek.com/introduction) requires staged partner onboarding and release coordination |
| Search inventory | Public website search | No open arbitrary marketplace-search use found |
| Fields | Cards show title, employer, region, type, salary when present, classification, age, benefits/snippet | Partner job, questionnaire, application, hirer, and event objects |
| Freshness | Listed age/expiring markers; no product contract | Lifecycle and event patterns within authorised partner relationships |
| Technical quality | Repository adapter returned the same irrelevant Class 4 Driver detail for three different queries despite pass exit codes | Playground is read-only mock data; test ads are not searchable |

## Classification

- Website automation: `scraper_prohibited`.
- SEEK API: `partner_gated`.

## Follow-Up Gate

Ask whether JobPilot qualifies for a candidate-facing partnership and whether any authorised discovery/search interface exists. Do not use the existing website adapter for launch.
