---
id: OPS-RQ-001
status: draft
owner: unassigned
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ./coverage-matrix.md
  - ./initial-research-gaps.md
---

# Research Questions and Hypotheses

## Market and Industry Context

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-001 | What does current public Singapore evidence show about hiring demand, uncertainty, skills, experience, and occupational variation? | Job-seeking friction differs by industry and experience level. | Primary Singapore labour market and skills sources. |
| RQ-002 | Which public career-support services already address job-search needs? | Some needs are already served by WSG, SkillsFuture, portals, or employer resources. | Public service and career-resource review. |
| RQ-003 | Which industries have enough public evidence to compare responsibly? | Coverage will be uneven across sectors. | Coverage matrix by industry cluster and source type. |

## Stakeholder Profiles

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-019 | What public evidence can support Singaporean citizen job-seeker profiles across Singapore industry clusters, life stages, and constraints? | Singaporean citizen job seekers in different industries and situations face different document, portal, salary, credential, accessibility, urgency, and interview constraints. | Public career guidance, labour-market evidence, industry role listings, public job-search support material. |
| RQ-020 | How do recruiter and talent-acquisition workflows differ by agency, in-house, high-volume, specialist, and public-sector contexts? | Public recruiter guidance will reveal stated screening and communication needs, but hidden decision weights will remain unknown. | Recruiter guidance, employer hiring-process pages, ATS/vendor material, public professional articles. |
| RQ-021 | What employer and hiring-manager needs are visible from public evidence? | Employers differ by industry, size, regulation, role urgency, and skills demand. | Employer career pages, role descriptions, hiring process notes, salary/work-arrangement signals, skills-demand sources. |
| RQ-022 | What career-coach or employment-support advisor patterns are visible from public evidence? | Career coaches help job seekers translate experience into role fit, but public guidance may not expose one-to-one coaching judgement. | WSG/SkillsFuture guidance, school/career centre material, public career-coaching articles, transition-support resources. |
| RQ-023 | What public evidence can support profiles for training providers, career offices, mentors, professional communities, and support organisations? | These actors shape preparation, confidence, credentials, and transition pathways, but outcome claims may be weak. | Public course, career-office, mentoring, association, community, and transition-support material. |
| RQ-024 | What public evidence can support profiles for job portal operators, API/feed providers, ATS providers, recruitment platforms, and AI providers? | These actors shape source legitimacy, data flow, AI boundaries, integration feasibility, and user trust. | Developer docs, terms, pricing/free-tier pages, data-use policies, safety guidance, source cards, and API reviews. |
| RQ-025 | Which governance, compliance, accessibility, security, quality, and operations stakeholders affect first-scope constraints? | These stakeholders will define safety boundaries and release gates even when they are not primary users. | PDPC/accessibility/security guidance, source policy, product guardrails, QA/CI/CD/SRE/support research. |

## Portal and Listing Structure

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-004 | Which listing fields are common, variable, rare-but-critical, missing, ambiguous, or stale? | Singaporean citizen job seekers need help comparing incomplete and inconsistent listings. | 30-45 public Singapore listings across 3-5 sources. |
| RQ-005 | Which listing differences arise by portal, employer-direct page, agency listing, and industry? | Source type affects reliability, detail, and application route. | Listing taxonomy and source register. |
| RQ-006 | Which facts require source URL, retrieval time, availability state, or an explicit `unknown` label? | Provenance and freshness will matter as much as the extracted fields. | Listing taxonomy and provenance study. |
| RQ-017 | Which legitimate APIs, feeds, partner APIs, or public datasets can provide Singapore job-posting evidence? | Free or low-cost access may exist, but many APIs will be partner-gated, posting-only, analytics-only, or aggregator-based. | API/feed candidate matrix and source viability cards. |
| RQ-018 | Which source option is best for a first legitimate Singapore job source? | Official or clearly permissioned sources should outrank scraper APIs even when scrapers are easier to use. | Cost/access review, terms review, freshness check, sample response, and provenance assessment. |

## Application, Resume, ATS, and Recruiter Workflow

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-007 | What public evidence describes application forms, documents, screening, assessments, recruiter contact, and follow-up? | The application journey is fragmented across portals and employer sites. | Employer careers pages, recruiter guidance, and public process material. |
| RQ-008 | Which resume and ATS practices are documented, sector-specific, unproven, or unknown? | Many ATS claims are overgeneralised and should not become product rules. | Singapore career guidance, employer/recruiter material, and ATS documentation. |
| RQ-009 | What do public recruiter or employer sources say candidates should make clear? | Candidate clarity needs vary by role family and industry. | Public recruiter, employer, and career-service sources. |

## Interview Processes

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-010 | Which interview stages, assessments, scheduling steps, and information needs are publicly documented? | Interviews differ enough by industry that JobPilot should avoid one universal workflow. | Employer pages, recruiter guidance, public career material. |
| RQ-011 | Which stages appear common, sector-specific, or unknown? | Common stages can support general preparation; sector-specific stages need labels. | Interview-stage catalogue. |

## Time, Effort, and AI

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-012 | What public evidence exists on time spent researching roles, tailoring resumes, filling forms, preparing for interviews, and following up? | Useful time claims may be scarce or non-Singapore. | Time/effort claim ledger with source quality labels. |
| RQ-013 | What public evidence exists on AI-assisted job seeking, review burden, factual risk, trust, and candidate control? | AI may reduce drafting time but increase verification burden. | Public studies, tool documentation, and risk guidance. |
| RQ-014 | Which AI or time-saving claims are unsupported? | Vendor claims will need strict separation from evidence-backed findings. | Claim ledger and gap register. |

## Technical, Privacy, Quality, and Safety

| ID | Research question | Starting hypothesis | Required evidence |
|---|---|---|---|
| RQ-015 | Which Singapore sources are permitted, attributable, fresh enough, and technically viable? | Some existing adapters may be useful technically but not approved as sources. | `SRC-` cards and source policy review. |
| RQ-016 | What privacy, provenance, accessibility, security, AI, and failure requirements follow from the evidence? | Human control and provenance should shape the first scope. | Data/provenance notes, guardrail review, and safety studies. |
