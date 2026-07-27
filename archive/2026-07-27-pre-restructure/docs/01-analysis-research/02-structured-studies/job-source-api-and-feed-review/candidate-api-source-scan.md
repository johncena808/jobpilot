---
id: API-SCAN-001
status: researched
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../research-plan.md
  - ../../00-research-operations/source-register.md
  - ../source-viability-cards/README.md
  - ../../04-synthesis-and-decision-inputs/dec-002-source-policy.md
---

# Candidate API and Feed Scan - Singapore Job Postings

## Bottom Line

No free, open, ongoing production API for candidate-side search of legitimate Singapore job postings was confirmed.

The strongest legitimate API candidates require additional gates:

- Adzuna provides a documented search API and default quota, but organisational evaluation is limited to 14 days unless written consent/licensing is obtained; Singapore inventory remains unverified.
- Jooble provides a key-based search API intended for portals/search engines, but public documentation does not establish production price, rate limits, retention, attribution, or Singapore source quality.
- SEEK/JobStreet, Indeed, and LinkedIn provide legitimate partner APIs, but the reviewed interfaces are mainly for job posting, apply, application export, and employer/ATS operations rather than arbitrary candidate-side listing search.
- data.gov.sg and Indeed Hiring Lab can support market analysis, not individual job discovery.
- Google Indexing API is free but lets site owners notify Google about their own job pages; it is not a Google Jobs search API.

No candidate is `approved_launch` for automated live listing discovery.

## Candidate Matrix

| Candidate path | Owner/source type | Individual live search? | Singapore coverage | Free/access signal | Key fields or output | Terms, attribution, and freshness | Classification | Verdict |
|---|---|---:|---|---|---|---|---|---|
| MyCareersFuture public website | Singapore government portal | Human search only | High | Free browsing; no Singpass required for search per current FAQ | Rich listing cards/details, source URLs and IDs visible to users | Terms restrict reproduction, caching, linking/framing, and reuse without permission; no public API found | `unavailable` | Research and direct user navigation only until written/API permission exists. |
| Careers@Gov public website | Singapore government portal | Human search only | High for public service | Public browsing | Agency, contract type, closing date, responsibilities, requirements, apply | Terms prohibit reproduction/distribution and require permission for links/framing; no public search API found | `unavailable` | Do not infer open-data status from the `.gov.sg` domain. |
| SEEK API / JobStreet Singapore | Source-owner partner marketplace API | No open arbitrary search path found | Explicit SG market under JobStreet | Integration request, mock playground, approval, partner credentials | Job ads, questionnaires, apply, application export, hirer identifiers, events | Partner terms and launch coordination; test ads do not appear in search | `partner_gated` | Legitimate strategic path if JobPilot qualifies as a recruitment-software partner. |
| Indeed Job Sync API | Source-owner partner API | No; posting/lifecycle management | Global; SG availability subject to partnership | Partner agreement, OAuth; documentation is public | Create/update/expire partner jobs, status, Indeed Apply/Disposition Sync | Near-real-time parity expected; changed jobs should be sent within 15 minutes; use restricted to documented purpose | `partner_gated` | Not a candidate job-search source. |
| Indeed Hiring Lab API | Source-owner analytics API | No individual jobs | Country coverage must be queried; SG not assumed | Public/private API access with API key for authenticated scope | Posting indices, remote share, wages, AI share, country/sector metadata | Indeed attribution and CC BY 4.0 apply; daily/monthly datasets | `market_analysis_only` | Useful only if the country-coverage endpoint confirms Singapore. |
| LinkedIn Job Posting / Apply APIs | Source-owner partner APIs | No open arbitrary search path found | LinkedIn operates in Singapore; API coverage is partner/customer specific | Talent Solutions partner approval and OAuth | Create/update/renew/close jobs, apply workflows, status/webhooks | Data restrictions, API agreement, versioning, throttles, certification | `partner_gated` | Legitimate only for approved talent/ATS integration, not open discovery. |
| Adzuna Ads API | Aggregator API | Yes | Unverified; API country parameter exists but SG inventory was not proven without a key | Registration; default 25/min, 250/day, 1,000/week, 2,500/month | Job search results, descriptions, company, location, salary, dates, category, source/redirect | `Jobs by Adzuna` attribution; organisational use has a 14-day validation period and may require a licence; remove acquired data on termination | `experimental` | Best documented open evaluation candidate, not production-approved. |
| Jooble REST API | Aggregator/search API | Yes | Singapore Jooble site exists; result quality/coverage unverified | Key request form; public docs do not state price or rate limits | Title, location, snippet, salary, source, type, link, company, updated, ID | API is intended to display Jooble results on another site; third-party content accuracy and availability are disclaimed; retention/attribution terms remain unclear | `experimental` | Run only a permitted low-volume keyed evaluation after written policy clarification. |
| Jooble XML feed | Posting feed into Jooble | No; outbound employer feed | SG-specific feed specification exists | Partner/employer feed path | Employer-supplied jobs, URLs, locations and optional fields | Designed to send jobs to Jooble; not to retrieve its inventory | `research_only` | Posting-only direction. |
| Google Indexing API | Search-index notification API | No | Global | Free; default 200 publish requests/day; approval for more quota | URL updated/deleted notifications and notification metadata | Caller must own/verify the URL and use JobPosting markup | `research_only` | Useful only if JobPilot or an employer owns job pages; not Google Jobs retrieval. |
| data.gov.sg MOM vacancy datasets | Government open-data API | No individual jobs | High | Free unauthenticated tier; higher keyed tiers; Open Data Licence | Quarterly vacancy counts by occupation/industry and metadata | Explicit citation/licence; versioned dataset freshness; documented 429 limits | `market_analysis_only` | Strong legitimate market-context source. |
| Third-party scraper API for MCF, JobStreet, Indeed, LinkedIn, or Careers@Gov | Non-source-owner extraction service | Technically possible | Varies | Trial/paid | Vendor-dependent | Underlying source permission remains unresolved; several reviewed portals explicitly prohibit automated access/scraping | `scraper_prohibited` | Exclude from launch regardless of convenience. |

## Free Does Not Mean Production-Usable

| Source | What is free | What is not established by “free” |
|---|---|---|
| MyCareersFuture | Candidate browsing/search. | Permission to ingest, cache, reproduce, link, or republish listings. |
| Adzuna | Default API quota and personal research; 14-day organisational validation. | Ongoing commercial production use, Singapore quality, retention after termination. |
| Jooble | A key can be requested from the public form. | Pricing, rate limits, retention, attribution, production approval, Singapore provenance. |
| Google Indexing API | API calls within quota. | Retrieval of Google Jobs results or third-party postings. |
| data.gov.sg | Open-data API access. | Individual job listings. |
| SEEK playground | Read-only mock data after onboarding. | Live marketplace access or searchable test ads. |

## Field and Provenance Comparison

| Capability | Adzuna | Jooble | SEEK/JobStreet partner | Indeed Job Sync | LinkedIn Job Posting | data.gov.sg |
|---|---|---|---|---|---|---|
| Search individual jobs | Yes | Yes | No open path found | No | No | No |
| Singapore inventory verified | No | No | Market supported; arbitrary search not available | Partner-specific | Partner-specific | Yes, aggregate only |
| Stable job ID | Documented result object | Yes | Partner object IDs | Partner job IDs | `externalJobPostingId` | Dataset/row identity |
| Canonical/redirect URL | Result URL/redirect expected | `link` | Partner/customer flows | Employer landing URL | `companyApplyUrl` | Dataset URL |
| Updated/freshness field | Result dates documented | `updated` | Lifecycle/events | Immediate lifecycle sync expected | Lifecycle/status/webhooks | Dataset update date |
| Salary | May be present/estimated | May be present | Schema support | Partner input | Schema input | Aggregate measures only |
| Attribution obligation | Explicit `Jobs by Adzuna` | Needs clarification | Brand/UX terms | Indeed status/branding terms | LinkedIn branding/API terms | Dataset citation |
| Public production rate limit | Default quotas published; licence gate | Not found | Contract-specific | Contract-specific | Documented partner throttles | Published by tier |

## Permitted Next Probes

1. Register one organisational Adzuna evaluation key only after accepting the 14-day test boundary; make a small Singapore query set and record result count, canonical-source behaviour, duplication, closure, and attribution.
2. Ask Jooble in writing for Singapore coverage, pricing, rate limits, retention, attribution, canonical-source URLs, source-owner permission, and production rights before requesting or using a key.
3. Ask SWDA/MyCareersFuture and PSD/Careers@Gov whether an authorised partner feed or outbound-link permission exists. This is future external coordination, not part of desk research.
4. Evaluate SEEK partnership eligibility separately; do not assume its partner API exposes marketplace search.
5. Query Indeed Hiring Lab's country-coverage metadata before using it for Singapore market analysis.

## Stop Conditions

Stop an evaluation when terms are unclear, the source prohibits automation, a key is obtained through an unauthorised route, canonical provenance cannot be retained, closed jobs cannot be detected, or the source requires redistribution/retention that conflicts with its terms.

## Source Links

- [MyCareersFuture terms](https://employer.mycareersfuture.gov.sg/terms-of-use)
- [Careers@Gov terms](https://www.careers.gov.sg/terms-of-use)
- [JobStreet terms](https://sg.jobstreet.com/terms)
- [SEEK integration process and Singapore support](https://developer.seek.com/introduction)
- [Indeed Singapore terms](https://sg.indeed.com/legal?hl=en_SG)
- [Indeed Job Sync terms](https://docs.indeed.com/legal-terms/job-sync)
- [Indeed Hiring Lab API](https://docs.indeed.com/hiring-lab-api/)
- [LinkedIn Job Posting API](https://learn.microsoft.com/en-us/linkedin/talent/job-postings/api/sync-job-postings)
- [LinkedIn prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387/prohibited-software-and-extensions)
- [Adzuna search API](https://developer.adzuna.com/docs/search)
- [Adzuna terms](https://developer.adzuna.com/docs/terms_of_service)
- [Jooble REST API](https://help.jooble.org/en/support/solutions/articles/60001448238-rest-api-documentation)
- [Jooble API access page](https://jooble.org/api/about)
- [Jooble terms](https://jooble.org/info/terms)
- [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
- [data.gov.sg API limits](https://guide.data.gov.sg/developer-guide/api-overview/api-rate-limits)
- [MOM vacancy dataset](https://data.gov.sg/datasets/d_86dffa3d28e4c3ee085c3f99abad6e9f/view)
