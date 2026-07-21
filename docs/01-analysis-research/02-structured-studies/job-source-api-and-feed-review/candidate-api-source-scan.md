---
id: API-SCAN-001
status: draft
owner: unassigned
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../research-plan.md
  - ../../00-research-operations/source-register.md
  - ../source-viability-cards/README.md
---

# Candidate API Source Scan - Singapore Job Postings

This is an initial desk-research scan. No source is approved for product use until a `SRC-` source viability card confirms terms, attribution, freshness, access controls, cost, and operational limits.

## Initial Read

| Candidate | What it appears to offer | Free/access signal | Singapore fit | Initial classification | Follow-up |
|---|---|---|---|---|---|
| MyCareersFuture | Official Singapore government job portal with large public job-posting inventory. | Public browsing is available; official public job-search API not yet confirmed. | High if official API/feed exists. | `experimental` | Verify whether WSG/GovTech offers an authorised API, feed, or partner path for listings. |
| Careers@Gov | Official Singapore public-sector job portal. | Public portal exists; public endpoint usage needs official terms review. | High for public-sector roles only. | `experimental` | Verify official endpoint/terms; do not rely on unofficial endpoint discovery alone. |
| Adzuna API | REST API for job ads, employment data, categories, and salary/vacancy trends. | Requires app ID/key; free quota and Singapore endpoint must be verified. | Medium if `sg` endpoint, attribution, freshness, and terms pass. | `experimental` | Register/test legally, verify Singapore coverage and commercial constraints. |
| Jooble REST API | REST API for job search results on external sites. | Requires API key request form; free/commercial terms need review. | Unknown until Singapore coverage is tested. | `experimental` | Request/review API terms, verify Singapore coverage and source attribution. |
| SEEK / JobStreet API | Partner API for SEEK marketplace integrations across APAC. | Requires SEEK approval; test data available after access. | Potentially high, but partner-gated. | `partner_path` | Assess whether JobPilot qualifies for partner integration; not a free open search assumption. |
| Indeed Job Sync API | Partner API to create/manage postings on Indeed. | Calls are documented as free, but partner OAuth access is required. | Not a candidate job-search source by itself. | `research_only` | Treat as posting/management API, not live search API, unless separate listing access is approved. |
| Indeed Hiring Lab API | Labour-market analytics API for job posting trends and related datasets. | API key by request for partners/researchers. | Useful if Singapore coverage exists. | `research_only` | Check country coverage; use for market context, not live jobs. |
| LinkedIn Talent APIs | Partner APIs for job posting, apply, and talent workflows. | Restricted to approved partners; current docs state new Job Posting API partnerships are not being accepted. | High market presence, low open-access fit. | `partner_path` | Do not treat as free or open job-search API. |
| Third-party scraper APIs | Scraper actors/vendors for MyCareersFuture, LinkedIn, Indeed, and other portals. | Often trial or pay-per-result; not source-owner APIs. | Varies by actor. | `experimental` or `unavailable` | Use only after terms, source-owner permission, attribution, and provenance are clear. |

## Current Evidence Pointers

- MyCareersFuture is described by GovTech as a Singapore government online career portal with more than 80,000 job postings and job seeker/employer usage: https://www.tech.gov.sg/products-and-services/for-citizens/employment/mycareersfuture/
- Adzuna documents a REST API, search endpoints for job ads, employment-data endpoints, and app credentials: https://developer.adzuna.com/
- Jooble documents a REST API that requires filling a form to obtain a key: https://jooble.org/api/about
- SEEK states that API access requires approval and is aimed at recruitment software integrations: https://developer.seek.com/
- Indeed Job Sync creates and manages postings for partners; calls are documented as free, but partner authentication is required: https://docs.indeed.com/job-sync-api/job-sync-api-guide
- Indeed Hiring Lab API is for labour-market data, not necessarily live listing search, and requires an API key by request: https://docs.indeed.com/hiring-lab-api/
- LinkedIn Job Posting API is restricted to approved developers and current docs say new partnerships are not being accepted for that API path: https://learn.microsoft.com/en-us/linkedin/talent/job-postings/api/overview

## Decision Use

This scan should inform `DEC-002` only after candidate sources are converted into source viability cards. The first viable source should be legitimate before it is convenient: official or permissioned access, clear attribution, clear freshness, stable identifiers, and a safe fallback matter more than raw result count.
