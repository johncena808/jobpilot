---
id: SRC-LINKEDIN
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/candidate-api-source-scan.md
---

# Source Viability Card: LinkedIn

| Dimension | Assessment |
|---|---|
| Singapore relevance | High market presence, but public listing visibility and login requirements vary |
| Website automation | [Prohibited software guidance](https://www.linkedin.com/help/linkedin/answer/a1341387/prohibited-software-and-extensions) disallows crawlers, bots, browser extensions, scraping, copying, and automated website activity |
| Official APIs | [Job Posting API](https://learn.microsoft.com/en-us/linkedin/talent/job-postings/api/sync-job-postings) creates/manages jobs for approved Talent Solutions partners; Apply Connect and status/webhook APIs support partner workflows |
| Open job search | No public arbitrary-listing search API was found |
| Access/cost | Partner approval, OAuth, certification, versioning, signed data restrictions, and commercial relationship |
| Freshness/identity | Partner APIs support external IDs and lifecycle events for jobs the partner manages, not general marketplace search |
| Failure/degradation | Login walls, anti-automation controls, API version changes, partner eligibility, and content/reporting rules |

## Classification

- Website ingestion: `scraper_prohibited`.
- Talent APIs: `partner_gated` for their documented posting/apply uses.

## Follow-Up Gate

Exclude LinkedIn from first-scope live discovery unless LinkedIn approves a specific partner integration whose use matches JobPilot.
