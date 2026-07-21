---
id: OPS-SRC-REG-001
status: draft
owner: unassigned
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ../../00-governance/source-policy.md
---

# Source Register

Use this register to track every public source considered for Singapore desk research. A source can inform research before it is approved for product use, but that distinction must stay visible.

| Source ID | Source name | URL | Source type | Singapore relevance | Intended use | Status | Owner | Notes |
|---|---|---|---|---|---|---|---|---|
| SRC-001 | MOM Labour Market Report 1Q 2026 | https://www.mom.gov.sg/newsroom/press-releases/2026/0615-lmr-1q-2026 | Government | High | Market context | Candidate | Unassigned | Primary Singapore market source. |
| SRC-002 | MOM Job Vacancies 2025 | https://www.mom.gov.sg/newsroom/press-releases/2026/0320-job-vacancies-report-2025 | Government | High | Industry and skills context | Candidate | Unassigned | Use for context, not scope by itself. |
| SRC-003 | MOM Job Vacancy Data | https://stats.mom.gov.sg/SL/Pages/Job-Vacancy-Data-and-Other-Resources.aspx?Flag=87&PageNo=1&TRMID=650 | Government data | High | Coverage planning | Candidate | Unassigned | Use to guide industry coverage. |
| SRC-004 | MySkillsFuture resume guidance | https://www.myskillsfuture.gov.sg/content/student/en/preu/education-guide/courses/article-listing/dos-and-donts-when-writing-a-resume.html | Public career guidance | Medium | Resume practice context | Candidate | Unassigned | Guidance source, not recruiter proof. |
| SRC-API-001 | MyCareersFuture | https://www.mycareersfuture.gov.sg/ | Government job portal | High | Job-source API/feed investigation | Candidate | Unassigned | Official portal; open browsing exists, but official public job-search API must be verified. |
| SRC-API-002 | Careers@Gov | https://jobs.careers.gov.sg/ | Government job portal | High for public-sector roles | Job-source API/feed investigation | Candidate | Unassigned | Official portal; public endpoint usage needs official terms and permission review. |
| SRC-API-003 | Adzuna API | https://developer.adzuna.com/ | Job aggregator API | Medium | Job-search API candidate | Candidate | Unassigned | REST API with app credentials; verify Singapore endpoint, free quota, attribution, commercial terms, and source freshness. |
| SRC-API-004 | Jooble REST API | https://jooble.org/api/about | Job aggregator API | Unknown until checked | Job-search API candidate | Candidate | Unassigned | Requires key request; verify Singapore coverage, cost/free tier, terms, and attribution. |
| SRC-API-005 | SEEK / JobStreet API | https://developer.seek.com/ | Partner marketplace API | High if approved | Partner API candidate | Candidate | Unassigned | Requires SEEK approval; likely partner integration rather than open public job-search API. |
| SRC-API-006 | Indeed Job Sync and Hiring Lab APIs | https://docs.indeed.com/ | Partner posting and labour-market APIs | Unknown for Singapore postings | API boundary review | Candidate | Unassigned | Job Sync is posting/management for partners; Hiring Lab is labour-market analytics, not live listing search. |
| SRC-API-007 | LinkedIn Talent APIs | https://developer.linkedin.com/product-catalog/talent | Partner talent APIs | High market presence, restricted API fit | API boundary review | Candidate | Unassigned | Official API appears partner-gated and posting/apply oriented, not open free search. |

## Status Values

| Status | Meaning |
|---|---|
| Candidate | Identified but not fully reviewed. |
| Research-only | Suitable for context or hypothesis generation, not product source use. |
| Approved | Policy-compatible, attributable, fresh enough, and technically viable for the stated use. |
| Experimental | May be tested under controlled conditions; not approved for launch scope. |
| Unavailable | Cannot be used under current access, policy, or technical constraints. |
| Retired | Previously considered but no longer current or suitable. |

## Launch Classification Values

Use these values when a source moves from research inventory into a decision input:

| Classification | Meaning |
|---|---|
| `approved_launch` | Approved for the stated launch use after policy, attribution, freshness, access, and operational review. |
| `research_only` | Useful for context, hypotheses, or market understanding, but not as a live product source. |
| `partner_gated` | Legitimate path exists but requires partnership, onboarding, commercial approval, or account access. |
| `market_analysis_only` | Useful for labour-market analytics, not live job discovery. |
| `scraper_prohibited` | Not usable through scraping or scraping-like access under current policy/terms/controls. |
| `experimental` | May be tested under controlled conditions; not approved for launch scope. |
| `unavailable` | Cannot be used under current access, policy, cost, or technical constraints. |
| `retired` | Previously considered but no longer current or suitable. |
