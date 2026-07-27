---
id: OPS-RQ-001
status: executed
owner: research-lead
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

## Execution Outcome Matrix

| Research question | Primary answer or artifact | Outcome |
|---|---|---|
| RQ-001 | [Singapore market evidence map](../01-public-evidence/market-and-industry/singapore-market-evidence-map.md) | Current demand coexists with uncertainty, restructuring, experience variation and sector differences; no hiring prediction is supported. |
| RQ-002 | Market map and [stakeholder profiles](../02-structured-studies/stakeholder-profiles/README.md) | WSG, SkillsFuture, e2i, career centres, Jobs and Skills Centres, Careers@Gov, SG Enable and other public supports already address parts of the workflow. |
| RQ-003 | [Coverage matrix](./coverage-matrix.md) | All six clusters have adequate market and purposive listing context; workflow depth is uneven. |
| RQ-004 | [Portal field matrix](../04-synthesis-and-decision-inputs/portal-field-matrix.md) | Common, variable and rare-critical fields are identified from 36 surfaces; missingness must stay visible. |
| RQ-005 | [36-listing sample](../02-structured-studies/listing-taxonomy/listing-sample-36.md) | Source type changes field detail, identity, freshness and application route; sample is purposive. |
| RQ-006 | Portal field matrix and [freshness/identity finding](../03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md) | Source, URL/ID, retrieval, availability and explicit unknown are required product concepts. |
| RQ-007 | [Application and interview map](../02-structured-studies/application-and-interview-maps/application-and-interview-map.md) | Application routes fragment and hiring stages are optional/repeatable; only user/verified receipt confirms submission. |
| RQ-008 | [Resume and ATS catalogue](../02-structured-studies/resume-and-ats-catalogue/resume-and-ats-practice-catalogue.md) | Truthful/relevant tailoring is documented; universal ATS scores, thresholds and file rules are unsupported. |
| RQ-009 | Resume/ATS catalogue and public fair-recruitment evidence | Job-related skills, experience, clarity and truthful evidence matter publicly; hidden recruiter weights remain unknown. |
| RQ-010 | Application/interview map | Screening, assessments, interviews, checks and document needs vary by role, employer and sector. |
| RQ-011 | [Interview-stage finding](../03-findings/interview-processes/FIND-interview-stage-variation.md) | A common vocabulary is possible, but no universal sequence is supported. |
| RQ-012 | [Time and effort ledger](../02-structured-studies/time-and-effort-claim-ledger/time-and-effort-claim-ledger.md) | No defensible Singapore average for tailoring, form entry, preparation or AI correction was found. |
| RQ-013 | [Singapore AI evidence](../01-public-evidence/ai-and-job-seeking/EVID-20260721-singapore-ai-job-search.md) and [provider review](../02-structured-studies/data-provenance-quality-and-safety/ai-provider-review.md) | AI assistance use cases exist, but benefit, trust and net review burden remain unproven. |
| RQ-014 | [AI effectiveness finding](../03-findings/ai-time-effort-and-trust/FIND-ai-effectiveness-remains-unproven.md) | Time-saving, ATS-passing and employment-outcome claims are unsupported. |
| RQ-015 | [DEC-002](../04-synthesis-and-decision-inputs/dec-002-source-policy.md) and [technical readiness](../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) | No automated third-party live-listing source is `approved_launch`; executable adapters are not launch readiness. |
| RQ-016 | [Data, provenance, quality and safety studies](../02-structured-studies/data-provenance-quality-and-safety/README.md) | Minimal data, provenance states, human checkpoints, WCAG, security, semantic validation and visible degradation bound the first scope. |
| RQ-017 | [Candidate API/feed scan](../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md) | Search APIs are experimental or unverified; major legitimate APIs are partner/posting/analytics paths. |
| RQ-018 | DEC-002 | Candidate-entered references, synthetic fixtures, and attributed aggregate data are the proposed first-scope paths pending governance review; source acquisition needs more research or authorised coordination. |
| RQ-019 | [Industry](../02-structured-studies/stakeholder-profiles/job-seekers-by-industry.md) and [life-stage](../02-structured-studies/stakeholder-profiles/job-seekers-by-life-stage-and-constraint.md) profiles | Six industry and eight life-stage/constraint public-evidence profiles are complete as hypotheses. |
| RQ-020 | [Hiring and support stakeholders](../02-structured-studies/stakeholder-profiles/hiring-and-career-support-stakeholders.md) | Public recruiter workflows vary; agency/in-house/high-volume/private decision weights remain incomplete. |
| RQ-021 | Hiring/support profiles and employer application evidence | Public criteria, skills and processes are visible across several sectors; internal employer practice is not. |
| RQ-022 | Hiring/support profiles | WSG/SkillsFuture-style coaching/advice workflows are documented; private coaching judgement and effectiveness remain unknown. |
| RQ-023 | Hiring/support profiles | Training, career-office, mentoring and community roles are mapped; placement and credential-outcome claims remain weak. |
| RQ-024 | [Platform, AI and governance stakeholders](../02-structured-studies/stakeholder-profiles/platform-ai-and-governance-stakeholders.md) | Source, ATS and AI actors shape data/technical boundaries; provider claims do not prove employer practice or user value. |
| RQ-025 | Platform/governance profiles and safety studies | Privacy, legal, accessibility, security, quality and operations requirements are explicit design and release gates. |
