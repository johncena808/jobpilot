---
id: EVID-PORTAL-001
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../research-plan.md
  - ../../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md
  - ../../02-structured-studies/source-viability-cards/README.md
  - ../../04-synthesis-and-decision-inputs/dec-002-source-policy.md
---

# Singapore Portal Access and Terms Review

## Research Question

Which Singapore job sources can JobPilot legitimately use for public research, live product discovery, application handoff, or labour-market analysis?

This is a product research record, not legal advice. Terms and access conditions can change; recheck them at contracting and release gates.

## Access Verdicts as of 21 July 2026

| Source path | Public human browsing | Open candidate-side search API | Official access evidence | Launch classification for live listing ingestion | Reason |
|---|---:|---:|---|---|---|
| MyCareersFuture website | Yes; its [current FAQ](https://static.mycareersfuture.gov.sg/docs/mycareersfuture_sg_user_faqs.pdf) says job browsing/search is open without Singpass. | No public API was found in targeted official-domain searches. | [MyCareersFuture terms](https://employer.mycareersfuture.gov.sg/terms-of-use) restrict reproduction, caching, linking/framing, and other use without permission. | `unavailable` | Public browsing supports research and direct user navigation, but it does not establish product ingestion or redistribution permission. |
| Careers@Gov website | Yes. | No public listing-search API was found. | [Careers@Gov terms](https://www.careers.gov.sg/terms-of-use) prohibit reproduction/distribution and require prior permission for linking, framing, or similar activities. | `unavailable` | An official portal is not automatically open data. Obtain written permission or a documented partner/API route. |
| JobStreet website | Yes, for individual candidate use. | No open public search API. | [JobStreet terms](https://sg.jobstreet.com/terms) state that the service is designed for individual human use and prohibit automated access, querying, search, collection, mining, or harvesting unless JobStreet supplies a technical interface. | `scraper_prohibited` | Direct automation or a third-party scraper cannot be a JobPilot launch source. |
| SEEK API for JobStreet Singapore | Documentation and mock playground after onboarding. | Not an open arbitrary-listing search API. | [SEEK developer introduction](https://developer.seek.com/introduction) requires an integration request, playground credentials, approval, and live partner credentials; Singapore is served under JobStreet. | `partner_gated` | Legitimate but designed for recruitment-software job posting, apply, application export, and hirer integrations. |
| Indeed Singapore website | Yes, for human use. | No open public candidate-side search API found. | [Indeed Singapore terms](https://sg.indeed.com/legal?hl=en_SG) prohibit bots, scrapers, spiders, AI/agentic automated access, data mining, and content extraction without express written permission. | `scraper_prohibited` | Existing browser automation is technical evidence only and cannot be treated as a permitted launch feed. |
| Indeed Job Sync | Not applicable. | No; it sends and manages an ATS partner's jobs. | [Job Sync terms](https://docs.indeed.com/legal-terms/job-sync) limit use to the documented integration and require near-real-time create/update/expire parity with the ATS source. | `partner_gated` | Posting/management path, not live search inventory. |
| Indeed Hiring Lab API | Not applicable. | No; returns indices and labour-market measures. | [Hiring Lab API](https://docs.indeed.com/hiring-lab-api/) exposes postings indices, remote-work, wage-growth, and AI-job data with public/private access levels. | `market_analysis_only` | Useful only if Singapore appears in the API's country coverage query. It does not return individual jobs. |
| LinkedIn website | Limited public visibility; login may be required. | No open public jobs-search API. | [LinkedIn prohibited software guidance](https://www.linkedin.com/help/linkedin/answer/a1341387/prohibited-software-and-extensions) disallows crawlers, bots, extensions, scraping, and automated website activity. | `scraper_prohibited` | Do not use browser automation or scraper vendors for LinkedIn listing ingestion. |
| LinkedIn Talent APIs | Partner documentation. | No; published job APIs create/manage partner jobs and apply flows. | [LinkedIn Job Posting API](https://learn.microsoft.com/en-us/linkedin/talent/job-postings/api/sync-job-postings) requires Talent Solutions partner access and OAuth credentials. | `partner_gated` | Legitimate integration path for approved ATS/talent partners, not open job discovery. |
| Adzuna API | API-key registration. | Yes, the documented search endpoint retrieves Adzuna job advertisements. | [API search docs](https://developer.adzuna.com/docs/search) and [terms](https://developer.adzuna.com/docs/terms_of_service). | `experimental` | Default quotas exist, but organisational use is limited to a 14-day validation period unless written consent/licensing is obtained; Singapore coverage remains unverified. |
| Jooble REST API | Key request/registration. | Yes, keyword/location search. | [Jooble API docs](https://help.jooble.org/en/support/solutions/articles/60001448238-rest-api-documentation) return title, location, snippet, salary, source, type, link, company, updated time, and ID. | `experimental` | Public pricing, rate limits, retention, attribution, and Singapore source quality are not clear enough for launch approval. |
| data.gov.sg MOM vacancy datasets | Yes, including unauthenticated API access at lower limits. | No individual jobs. | [MOM vacancy dataset](https://data.gov.sg/datasets/d_86dffa3d28e4c3ee085c3f99abad6e9f/view) is published under the Singapore Open Data Licence; [API limits](https://guide.data.gov.sg/developer-guide/api-overview/api-rate-limits) are documented. | `market_analysis_only` | Legitimate, attributable, free market context, not job discovery. |
| Google Indexing API | Site-owner API. | No; it only notifies Google about the caller's job pages. | [Indexing API quickstart](https://developers.google.com/search/apis/indexing-api/v3/quickstart) requires URL ownership, provides a test quota, and supports update/delete notifications. | `research_only` | Posting/indexing infrastructure, not a feed from which JobPilot can search Google Jobs. |
| Third-party portal scraper APIs | Vendor-dependent. | They may technically return listings. | The underlying source terms above still apply; a scraper vendor cannot confer source-owner permission. | `scraper_prohibited` | Exclude when the source prohibits automation or provenance and retention rights cannot be demonstrated. |

## Repository Technical Evidence

The repository benchmark reports generated on 19 July 2026 show that browser adapters can return data, but also demonstrate why an exit-code pass is insufficient:

- MyCareersFuture, Indeed, JobStreet, and Careers@Gov adapters returned search results and detail fields in that run.
- JobStreet's three detail probes all resolved to the same unrelated Class 4 Driver listing despite three different search bundles.
- Careers@Gov's three detail probes all resolved to the same business-process role despite three different search bundles.
- These are reproducible relevance/identity defects, not proof that the source itself lacks relevant jobs.
- The benchmark does not provide source-owner permission, content-retention rights, or launch approval.

Repository evidence: `job-portals/<source>/performance_report.json`.

## Cross-Source Pattern

`cross_source_pattern`: Major commercial portals provide human-facing search, while their legitimate APIs focus on employers, ATS partners, job posting, apply, and analytics. Open candidate-side aggregation is the exception, not the default.

## Product Constraint

Until a source is approved for the exact use, JobPilot may:

- let the candidate open a source's canonical website directly;
- let the candidate enter a job URL and their own notes;
- retain only candidate-entered data and the minimum reference metadata needed for personal tracking;
- use openly licensed market datasets for context with attribution.

It must not ingest or republish portal content through an unapproved adapter, third-party scraper, or hidden endpoint.

## Evidence Gaps

- No public MyCareersFuture or Careers@Gov listing-search API was found; this is an evidence-of-search result, not proof that no private partner route exists.
- Adzuna Singapore inventory, provenance, and canonical-source behaviour need a permitted keyed evaluation.
- Jooble Singapore coverage, price, rate limits, attribution, retention, and source-owner permissions need written confirmation.
- SEEK, Indeed, and LinkedIn partnership eligibility and commercial terms require direct business engagement, which is outside this desk-research phase.
