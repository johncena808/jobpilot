---
id: OPS-COV-001
status: reviewed
owner: research-lead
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
| Financial services, business, and professional services | Adequate for limited claim | Adequate for limited claim | Adequate for limited claim | Adequate for limited claim | Market, listing, DBS, ATS, resume, and interview evidence exists; SME and professional-services variation remains. |
| Healthcare, education, and social services | Adequate for limited claim | Adequate for limited claim | Partial | Partial | Demand, credentials, MOE and SingHealth routing are covered; clinical/social-service and support-role stages remain gaps. |
| Retail, hospitality, food services, and customer operations | Adequate for limited claim | Adequate for limited claim | Partial | Gap | Market/listing and one aviation walk-in route are covered; retail, F&B, hotel, contact-centre, and SME process detail is weak. |
| Transport, logistics, manufacturing, and built environment | Adequate for limited claim | Adequate for limited claim | Gap | Gap | Market/listing evidence exists; licence, shift, site, assessment, and employer-process evidence remains weak. |
| Technology and digital roles | Adequate for limited claim | Adequate for limited claim | Adequate for limited claim | Adequate for limited claim | OGP and public/employer evidence adds depth; do not generalise this better-documented cluster to other sectors. |
| Public-sector, community-facing, and regulated roles | Adequate for limited claim | Adequate for limited claim | Adequate for limited claim | Partial | Public Service, MOE, Careers@Gov, competency and route evidence exists; agency/security/regulatory variation remains. |

## Stakeholder-Lens Coverage

| Stakeholder lens | Public evidence target | Status | Notes |
|---|---|---|---|
| Singaporean citizen job seekers | Public guides, support resources, public accounts, aggregated studies, career-office resources, and industry listings. | Adequate for limited claim | Six industry and eight life-stage/constraint profiles; no direct user evidence. |
| Recruiters and hiring managers | Public recruiter guidance, employer hiring pages, public professional material. | Partial | Public workflows and fair-hiring/ATS evidence; hidden criteria, SME, agency, and frontline practice remain unknown. |
| Employers | Careers pages, job descriptions, application instructions, public process notes. | Adequate for limited claim | Multi-sector employer sample; not representative of all employers. |
| Job portals | Listing pages, help centres, terms, attribution, APIs where authorised. | Adequate for limited claim | Nine viability cards, 36 listing surfaces, API/terms review; no launch-approved automated listing source. |
| Government and public bodies | MOM, WSG, SkillsFuture, PDPC, and related public data. | Adequate for limited claim | Current primary Singapore sources dominate the evidence base. |
| Training providers, career offices, mentors, and professional communities | Course catalogues, career-office material, mentoring programmes, professional associations, and industry communities. | Partial | Public support pathways covered; hiring value and private mentoring/community practice remain unproven. |
| Technical providers | ATS, recruitment platform, API/feed, AI, accessibility, security, and observability documentation. | Adequate for limited claim | Official vendor documentation treated as capability/constraint evidence, not employer practice. |
| Governance and operations stakeholders | Privacy, legal, accessibility, security, QA, CI/CD, SRE, support, and product-operations evidence. | Adequate for limited claim | PDPA, AI governance, security, accessibility, source quality, and evaluation controls covered; legal and launch review remain. |

## Stakeholder Profile Coverage

| Profile group | Required coverage | Status | Notes |
|---|---|---|---|
| Singaporean citizen job seekers - financial, business, and professional services | Goals, constraints, skills signals, application workflow, resume/interview needs, trust concerns. | Adequate for limited claim | Public-evidence profile; no citizen interview or behavioural frequency. |
| Singaporean citizen job seekers - healthcare, education, and social services | Goals, constraints, credentials, application workflow, interview/assessment needs. | Partial | Credential/work-condition needs are covered, but role-level workflow and assessment evidence is incomplete. |
| Singaporean citizen job seekers - retail, hospitality, food services, and customer operations | Goals, scheduling/pay constraints, application workflow, communication needs. | Partial | Market/listing context exists, but detailed hiring, communication, and assessment practice remains a gap. |
| Singaporean citizen job seekers - transport, logistics, manufacturing, and built environment | Goals, licences/certifications, shift/location constraints, application workflow. | Partial | Market/listing context exists, but detailed workflow, licence, shift, site, and assessment evidence remains a gap. |
| Singaporean citizen job seekers - technology and digital roles | Goals, portfolio/skills signals, technical assessment workflow, resume tailoring needs. | Adequate for limited claim | Better-documented cluster; explicitly not the default. |
| Singaporean citizen job seekers - public-sector, community-facing, and regulated roles | Goals, eligibility, process constraints, documentation, interview/assessment patterns. | Adequate for limited claim | Agency-specific eligibility and clearance remain unknown. |
| Singaporean citizen job seekers - life stage and constraints | Fresh graduate, mid-career switcher, unemployed, passive seeker, return-to-work, caregiver, mature-worker, accessibility needs, and citizen eligibility-sensitive cases. | Adequate for limited claim | Eight public-evidence profiles; differences require later direct validation. |
| Recruiters and talent-acquisition specialists | Screening workflow, candidate signals, communication constraints, ATS/tool claims, volume pressure. | Partial | Public profile only; hidden decision weights and volume practice remain unknown. |
| Employers and hiring managers | Skills in demand, stated criteria, role-definition needs, assessment/interview patterns. | Adequate for limited claim | Public evidence; internal criteria remain unknown. |
| Career coaches and employment-support advisors | Advice patterns, readiness signals, coaching workflow, ethical boundaries, unsupported claims. | Adequate for limited claim | WSG/SkillsFuture/public support evidence; one-to-one judgement unknown. |
| Training providers, career offices, mentors, and professional communities | Upskilling pathways, transition support, credential signals, employability guidance, networking channels. | Partial | Programme pathways covered; outcome and informal-community evidence weak. |
| Job portal, API, and source owners | Source legitimacy, access model, fields, attribution, free/paid/partner status, freshness, rate limits. | Adequate for limited claim | Nine viability cards; launch permission unresolved for automated live discovery. |
| ATS and recruitment platform providers | Candidate data flow, recruiter tooling, integration constraints, apply/status concepts, screening claims. | Adequate for limited claim | Official vendor docs; employer configurations unknown. |
| AI providers and AI tooling vendors | Model/API boundaries, data-use policies, pricing, privacy, prompt/output risks, factual-support and evaluation requirements. | Adequate for limited claim | Four provider paths reviewed; price/model/version and contract decisions remain volatile. |
| Governance, compliance, accessibility, security, quality, and operations stakeholders | Data minimisation, consent, retention, accessible behaviour, failure/degradation, monitoring, support, release evidence. | Adequate for limited claim | Research-derived controls exist; named launch approvers and implementation evidence remain. |

## Coverage Status Values

Use `Not started`, `Partial`, `Adequate for limited claim`, `Contradictory`, `Gap`, or `Out of scope`.

## API and Feed Coverage

| Source category | Candidate sources | Access status | Cost/free status | Singapore posting coverage | Notes |
|---|---|---|---|---|---|
| Official Singapore portals | MyCareersFuture, Careers@Gov | Public human browsing; automated ingestion `unavailable` pending permission | Free browsing; no public search API confirmed | High for their stated scopes | `research_only` for manual evidence/direct navigation; no automated launch use. |
| Aggregator APIs | Adzuna, Jooble | `experimental` | Adzuna has limited default quota/14-day organisational evaluation; Jooble pricing/limits unclear | Unverified | Permitted low-volume evaluation or written clarification required; not launch-approved. |
| Partner posting APIs | SEEK/JobStreet, Indeed Job Sync, LinkedIn Job Posting | `partner_gated` | Contract/approval dependent | Partner/use-case dependent | Primarily posting/apply/employer workflows, not open candidate-side search. |
| Labour-market analytics APIs | data.gov.sg MOM data, Indeed Hiring Lab | `market_analysis_only` | data.gov.sg open tier; other access varies | Aggregate, not individual postings | Useful for attributed market context only. |
| Third-party scraper APIs | Scraping vendors and portal automation | `scraper_prohibited` for reviewed restricted portals | Trial/paid is irrelevant to source-owner permission | Source-dependent and unapproved | Exclude from launch and procurement where source terms prohibit automation. |
