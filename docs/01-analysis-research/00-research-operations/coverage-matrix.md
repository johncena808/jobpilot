---
id: OPS-COV-001
status: draft
owner: unassigned
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ./source-register.md
---

# Coverage Matrix

Use this matrix to prevent accidental overclaiming. A finding should state which industries, stakeholder lenses, and source types were covered and which remain gaps.

## Industry Coverage

| Industry cluster | Market evidence | Portal listings | Employer/application evidence | Resume/ATS/interview evidence | Notes |
|---|---|---|---|---|---|
| Financial services, business, and professional services | Not started | Not started | Not started | Not started |  |
| Healthcare, education, and social services | Not started | Not started | Not started | Not started |  |
| Retail, hospitality, food services, and customer operations | Not started | Not started | Not started | Not started |  |
| Transport, logistics, manufacturing, and built environment | Not started | Not started | Not started | Not started |  |
| Technology and digital roles | Not started | Not started | Not started | Not started | Avoid IT-only bias. |
| Public-sector, community-facing, and regulated roles | Not started | Not started | Not started | Not started |  |

## Stakeholder-Lens Coverage

| Stakeholder lens | Public evidence target | Status | Notes |
|---|---|---|---|
| Singaporean citizen job seekers | Public guides, support resources, public accounts, aggregated studies, career-office resources, and industry listings. | Not started | Target users; no direct interviews in this phase. |
| Recruiters and hiring managers | Public recruiter guidance, employer hiring pages, public professional material. | Not started | Hidden screening rules remain unknown. |
| Employers | Careers pages, job descriptions, application instructions, public process notes. | Not started | Internal criteria remain unknown. |
| Job portals | Listing pages, help centres, terms, attribution, APIs where authorised. | Not started | Source policy review required. |
| Government and public bodies | MOM, WSG, SkillsFuture, PDPC, and related public data. | Not started | Prefer current primary sources. |
| Training providers, career offices, mentors, and professional communities | Course catalogues, career-office material, mentoring programmes, professional associations, and industry communities. | Not started | Outcome claims require evidence labels. |
| Technical providers | ATS, recruitment platform, API/feed, AI, accessibility, security, and observability documentation. | Not started | Vendor claims must be labelled. |
| Governance and operations stakeholders | Privacy, legal, accessibility, security, QA, CI/CD, SRE, support, and product-operations evidence. | Not started | These shape constraints, not user value by themselves. |

## Stakeholder Profile Coverage

| Profile group | Required coverage | Status | Notes |
|---|---|---|---|
| Singaporean citizen job seekers - financial, business, and professional services | Goals, constraints, skills signals, application workflow, resume/interview needs, trust concerns. | Not started |  |
| Singaporean citizen job seekers - healthcare, education, and social services | Goals, constraints, credentials, application workflow, interview/assessment needs. | Not started |  |
| Singaporean citizen job seekers - retail, hospitality, food services, and customer operations | Goals, scheduling/pay constraints, application workflow, communication needs. | Not started |  |
| Singaporean citizen job seekers - transport, logistics, manufacturing, and built environment | Goals, licences/certifications, shift/location constraints, application workflow. | Not started |  |
| Singaporean citizen job seekers - technology and digital roles | Goals, portfolio/skills signals, technical assessment workflow, resume tailoring needs. | Not started | Avoid making this the default for all sectors. |
| Singaporean citizen job seekers - public-sector, community-facing, and regulated roles | Goals, eligibility, process constraints, documentation, interview/assessment patterns. | Not started |  |
| Singaporean citizen job seekers - life stage and constraints | Fresh graduate, mid-career switcher, unemployed, passive seeker, return-to-work, caregiver, mature-worker, accessibility needs, and citizen eligibility-sensitive cases. | Not started | Create separate profiles only when evidence supports distinction. |
| Recruiters and talent-acquisition specialists | Screening workflow, candidate signals, communication constraints, ATS/tool claims, volume pressure. | Not started | Hidden decision weights remain unknown. |
| Employers and hiring managers | Skills in demand, stated criteria, role-definition needs, assessment/interview patterns. | Not started | Separate employer public claims from internal practice. |
| Career coaches and employment-support advisors | Advice patterns, readiness signals, coaching workflow, ethical boundaries, unsupported claims. | Not started | No direct coaching interviews in this phase. |
| Training providers, career offices, mentors, and professional communities | Upskilling pathways, transition support, credential signals, employability guidance, networking channels. | Not started | Do not infer placement outcomes without evidence. |
| Job portal, API, and source owners | Source legitimacy, access model, fields, attribution, free/paid/partner status, freshness, rate limits. | Not started | Feeds `DEC-002`. |
| ATS and recruitment platform providers | Candidate data flow, recruiter tooling, integration constraints, apply/status concepts, screening claims. | Not started | Employer-specific configuration remains unknown. |
| AI providers and AI tooling vendors | Model/API boundaries, data-use policies, pricing, privacy, prompt/output risks, factual-support and evaluation requirements. | Not started | Feeds `DEC-005`; vendor claims must be labelled. |
| Governance, compliance, accessibility, security, quality, and operations stakeholders | Data minimisation, consent, retention, accessible behaviour, failure/degradation, monitoring, support, release evidence. | Not started | Feeds `DEC-004` and quality gates. |

## Coverage Status Values

Use `Not started`, `Partial`, `Adequate for limited claim`, `Contradictory`, `Gap`, or `Out of scope`.

## API and Feed Coverage

| Source category | Candidate sources | Access status | Cost/free status | Singapore posting coverage | Notes |
|---|---|---|---|---|---|
| Official Singapore portals | MyCareersFuture, Careers@Gov | Not started | Unknown | Likely high, pending evidence | Verify official API/feed availability before any implementation assumption. |
| Aggregator APIs | Adzuna, Jooble | Not started | Unknown | Unknown until endpoint/key test | Verify source attribution, freshness, free tier, and commercial terms. |
| Partner posting APIs | SEEK/JobStreet, Indeed Job Sync, LinkedIn Job Posting | Not started | Partner-gated or unknown | Not a general search assumption | May support posting/apply workflows rather than candidate job discovery. |
| Labour-market analytics APIs | Indeed Hiring Lab and similar | Not started | Key or approval required | Dataset-dependent | Useful for market signals, not live job postings unless proven otherwise. |
| Third-party scraper APIs | Apify actors and scraping vendors | Not started | Often paid after trial | Source-dependent | Treat as experimental unless source-owner permission, terms, and provenance are clear. |
