---
id: RES-001
status: executed
owner: research-lead
last-reviewed: 2026-07-21
authority: plan
links:
  - ./problem-brief.md
  - ./00-research-operations/README.md
  - ./00-research-operations/research-repository-structure.md
  - ./00-research-operations/decision-gate-checklist.md
  - ./00-research-operations/initial-research-gaps.md
  - ./04-synthesis-and-decision-inputs/evidence-gaps.md
  - ./02-structured-studies/stakeholder-profiles/README.md
  - ./02-structured-studies/job-source-api-and-feed-review/README.md
  - ../00-governance/evidence-policy.md
  - ../00-governance/product-guardrails.md
  - ../00-governance/source-policy.md
  - ../00-governance/decision-register.md
---

# Desk Research Plan - Singapore Job-Seeking System

## Execution Result

Executed on 21 July 2026 within the stated Singaporean-citizen, public-web/repository, and no-interaction boundary. The completed [research synthesis](./04-synthesis-and-decision-inputs/research-synthesis.md) recommends `NARROW AND PROCEED TO IDEATION` for a source-independent, resume-free, non-AI comparison and application-planning concept, with parallel `RESEARCH-MORE` gates for live sources, direct user validation, resume/AI, legal, privacy, accessibility, security, and technical readiness.

Decision inputs `DEC-001` through `DEC-005` are ready for role-based governance review; they are not formally approved. No automated third-party live-listing source is currently `approved_launch`.

## Status and Use

This is JobPilot's research charter for the analysis phase. It defines the Singapore-only desk research needed before ideation, design, or build work can be treated as approved scope.

The target users for the application are Singaporean citizens seeking suitable work in Singapore. Other actors such as recruiters, employers, career coaches, source owners, ATS providers, AI providers, and governance stakeholders are research stakeholders because they shape the job-seeking system, not because they are the primary product users.

Use the linked research operations files for day-to-day execution, evidence coding, coverage tracking, source registration, repository structure, and known limitations.

This plan does not approve the HTML prototype, existing portal adapters, resume processing, AI assistance, or application automation as product requirements.

## Research Boundary

This research is limited to Singaporean citizen job-seeking contexts:

- Singapore citizens based in Singapore seeking roles located in Singapore;
- Singapore labour market, skills, industries, employers, portals, application journeys, and job-search support;
- Singapore-specific public career, recruitment, privacy, and employment material;
- repository portal-adapter evidence only where it supports Singapore use cases.

Do not use non-citizen, PR, work-pass, or overseas-candidate evidence as target-user evidence unless it is explicitly labelled as context, contrast, eligibility risk, or source limitation.

The method is public web and repository desk research only. Do not recruit, interview, survey, observe, message, or otherwise interact with job seekers, recruiters, hiring managers, employers, or portal operators during this phase.

## Research Model

Desk research can establish public market context, documented practices, portal structures, source constraints, technical feasibility, and hypotheses. It cannot prove individual pain severity, willingness to use JobPilot, hidden recruiter behaviour, internal employer policy, or product-market fit.

Every conclusion must carry one evidence label:

| Evidence label | Meaning |
|---|---|
| `verified_public_fact` | Directly supported by a current primary Singapore source, public portal, official employer page, or reproducible technical observation. |
| `documented_practice` | Publicly described by a relevant Singapore stakeholder, with source context and limitations. |
| `cross_source_pattern` | Consistent across several independent current public sources, but not direct behavioural proof. |
| `hypothesis` | Plausible question to carry into later concept testing or future direct research. |
| `unverified_claim` | Anecdotal, conflicting, out of date, non-Singapore, or vendor-promotional. It cannot drive scope. |

Detailed coding rules live in [evidence-coding-guide.md](./00-research-operations/evidence-coding-guide.md).

## Research Goal

Produce a defensible, Singapore-specific view of the job-seeking system: market context, portal information structure, application and recruiter workflow, resume and ATS practices, interview processes, time and effort claims, and technical and safety constraints.

The output should identify evidence-backed opportunities, explicit evidence gaps, and stop conditions before any MVP scope decision.

## Decisions This Research Must Inform

| Decision | Question | Required research inputs |
|---|---|---|
| `DEC-001` - initial segment and problem | Which Singaporean-citizen job-seeking contexts have documented workflow friction, and which remain hypotheses? | Market evidence map, industry comparison, public stakeholder-lens findings, gap register. |
| `DEC-002` - approved launch sources | Which Singapore sources are public, policy-compatible, attributable, fresh enough, and technically viable? | Source register, source viability cards, portal access notes, provenance constraints. |
| `DEC-003` - MVP boundary | What narrow, human-controlled outcome is supported by the evidence, and what must be deferred? | Portal field matrix, application workflow map, resume/ATS catalogue, interview map, findings. |
| `DEC-004` - data, consent, and retention | What personal data is genuinely needed, and what can be avoided first? | Data provenance notes, privacy constraints, safety guardrails, synthetic-data plan. |
| `DEC-005` - AI boundary | Which AI propositions are safe hypotheses, and which claims are unsupported or unacceptable? | AI claim ledger, review burden notes, factual-support risks, human-control constraints. |

Decision input drafts live under [04-synthesis-and-decision-inputs](./04-synthesis-and-decision-inputs/README.md).

## Starting Context - Not Requirements

- Singapore's labour market remained active in 1Q 2026, with employers still expected to be cautious amid external uncertainty. JobPilot should investigate search and decision burden; it must not promise an employment outcome. [MOM Labour Market Report, 1Q 2026](https://www.mom.gov.sg/newsroom/press-releases/2026/0615-lmr-1q-2026)
- Singapore's 2025 vacancy evidence points to changing skills demand across industries. It supports multi-industry analysis, not an IT-only product assumption. [MOM Job Vacancies 2025](https://www.mom.gov.sg/newsroom/press-releases/2026/0320-job-vacancies-report-2025)
- Existing portal adapters are candidate technical capabilities only. They are not proof of permission, freshness, relevance, or user value.
- Existing guardrails remain active: JobPilot must not submit an external application, send a message, change a resume, or record an application without deliberate user confirmation.

## Stakeholder Lenses

Research stakeholders through public material only. Stakeholders are metadata lenses, not folder categories.

| Stakeholder lens | Public evidence to review | What it can tell us | What it cannot prove |
|---|---|---|---|
| Singaporean citizen job seekers by industry and life stage | Government support material, public guides, public community content, aggregated surveys, published job-search diaries, job listings, and career-centre resources. | Publicly documented problems, language, constraints, search patterns, and preparation needs for the target users. | Frequency, severity, willingness to use JobPilot, or private lived experience. |
| Singaporean citizen job seekers with constraints | Public accessibility, caregiver, mature-worker, return-to-work, disability, employment-support, and eligibility guidance. | Constraints JobPilot should not ignore, such as accessibility, scheduling, eligibility, confidence, and support needs. | Individual needs, protected characteristics, or private personal circumstances. |
| Recruiters and talent-acquisition specialists | Public recruiter guidance, employer careers sites, hiring-process pages, ATS/vendor documentation, professional publications. | Described screening, application, assessment, communication, and interview practices. | Universal recruiter rules, hidden decision weights, or internal employer policy. |
| Employers and hiring managers | Singapore employer career sites, job descriptions, application forms, assessment and interview guidance, salary/work-arrangement disclosures. | Role requirements, public application routes, skills in demand, candidate information requests, and stated hiring criteria. | Internal selection criteria, actual hiring probability, or unstated team preferences. |
| Career coaches and employment-support advisors | WSG, SkillsFuture, school career-office material, career coaching guidance, outplacement resources, resume/interview support material. | Public advice patterns, readiness signals, coaching workflow, ethical boundaries, and common preparation needs. | Private coaching judgement or effectiveness of advice. |
| Training providers and upskilling institutions | Public course catalogues, skills frameworks, certification pathways, placement-support pages, graduate employment material. | Skills-development paths, credential signals, transition support, and possible job-seeker preparation needs. | Whether a course improves hiring outcomes for a specific person. |
| Universities, polytechnics, ITE, and career offices | Public career-office guidance, internship/employment resources, graduate-support pages, employer-engagement material. | Early-career job-search patterns, graduate preparation support, and school-to-work transition signals. | Individual graduate experience or placement likelihood. |
| Mentors, professional associations, and industry communities | Public association pages, mentoring programme pages, industry communities, professional bodies, event/career resources. | Informal support channels, industry norms, networking signals, and professional-development expectations. | Private network effects or individual referral outcomes. |
| Job portal operators and job-source owners | Public listing pages, help centres, authorised APIs, terms, privacy and attribution pages, accessibility material. | Listing structure, public features, source constraints, application handoff, and API/feed boundaries. | Permission to automate or persist content without policy review. |
| Job-source API and aggregator providers | API documentation, developer terms, pricing/free-tier pages, attribution rules, rate limits, support pages. | Whether legitimate, free, partner-gated, or paid source access may exist for Singapore job postings. | Production suitability without source viability review and permitted testing. |
| ATS and recruitment platform providers | Public ATS, recruitment-platform, application-form, job-posting, screening, apply, and integration documentation. | Technical workflow patterns, available fields, integration constraints, and recruiter tooling claims. | What a specific employer configures or how a specific candidate is evaluated. |
| AI providers and AI tooling vendors | Public model/API documentation, safety guidance, pricing, data-use policies, evaluation guidance, resume/job-search product claims. | AI capability boundaries, privacy risks, review burden, data-handling constraints, and evaluation requirements. | Correctness for a user's resume, hiring outcomes, or safe automation without testing. |
| Privacy, accessibility, security, legal, and compliance stakeholders | PDPC, accessibility standards, security guidance, employment-related legal/public-policy material, internal governance needs. | Data-minimisation, consent, retention, accessibility, security, and human-control constraints. | Legal advice or complete compliance approval. |
| Product operations, support, QA, CI/CD, and SRE stakeholders | Public operational standards, internal quality expectations, testing practices, monitoring/degradation patterns, support-policy research. | Reliability, support, evaluation, failure-mode, and release-readiness needs. | User value or source permission by itself. |

The research must also produce explicit stakeholder profiles. These are not fictional personas and must not pretend to represent direct interviews. Each profile should cite public evidence, state the industry or role context, and separate observed public facts from hypotheses.

Required stakeholder profile groups:

| Profile group | Required profile coverage | What to capture |
|---|---|---|
| Singaporean citizen job seekers across industries | At least one profile lens for each selected Singapore industry cluster. Include entry-level, mid-career, career-switching, and experienced Singaporean citizens where public evidence supports the distinction. | Goals, constraints, job-search workflow, information needs, resume/application burden, interview-preparation needs, trust concerns, accessibility needs, likely decision points, and evidence gaps. |
| Singaporean citizen job seekers by life stage and constraint | Fresh graduates, mid-career switchers, unemployed job seekers, currently employed passive seekers, return-to-work candidates, caregivers, mature workers, and job seekers with accessibility needs where public evidence supports the distinction. | Job-search constraints, urgency, confidence, eligibility needs, accessibility needs, support channels, document burden, and evidence gaps. |
| Recruiters and talent-acquisition specialists | Agency recruiters, in-house recruiters, and public-sector or high-volume recruiting where public evidence supports separate treatment. | Screening workflow, candidate information needs, common rejection/shortlisting signals, communication constraints, volume pressure, ATS/tool usage claims, and what cannot be inferred. |
| Employers and hiring managers | Employers by industry cluster, including SMEs, large employers, regulated employers, and public-sector employers where evidence exists. | Skills in demand, role-definition needs, hiring criteria stated publicly, application-route expectations, assessment/interview patterns, salary or work-arrangement signals, and constraints. |
| Career coaches and employment-support advisors | Public career coaches, WSG/SkillsFuture-style support, school/career centres, outplacement or transition-support guidance where public evidence exists. | Advice patterns, resume and interview guidance, candidate-readiness signals, coaching workflow, escalation points, ethical boundaries, and unsupported claims. |
| Training providers, career offices, mentors, and professional communities | Public upskilling, graduate career, mentoring, professional association, and industry-community resources. | Skills-development pathways, transition support, credential signals, employability guidance, networking channels, and unsupported outcome claims. |
| Job portal, API, and source owners | Public portal/operator documentation, API docs, pricing, terms, help centres, and attribution guidance. | Source legitimacy, data fields, access model, free/paid/partner status, freshness, attribution, rate limits, and operational constraints. |
| ATS and recruitment platform providers | Public platform documentation, integration docs, application-form docs, screening/tooling material, and vendor claims. | Candidate data flow, recruiter tooling, integration constraints, application status concepts, and claims that need independent validation. |
| AI providers and AI tooling vendors | Public model/API documentation, pricing, privacy/data-use policies, safety guidance, evaluation methods, and product claims. | AI boundary, data-handling constraints, prompt/output risks, review burden, model evaluation needs, and unacceptable automation claims. |
| Governance, compliance, accessibility, security, quality, and operations stakeholders | Public policy/standards material plus internal governance needs for privacy, accessibility, security, QA, CI/CD, support, and reliability. | Data-minimisation, consent, retention, accessible behaviour, failure/degradation, monitoring, release evidence, and support constraints. |

## Industry Coverage

Use these provisional Singapore industry clusters for comparison:

1. Financial services, business, and professional services.
2. Healthcare, education, and social services.
3. Retail, hospitality, food services, and customer operations.
4. Transport, logistics, manufacturing, and the built environment.
5. Technology and digital roles.
6. Public-sector, community-facing, and other regulated roles.

For each study, record which clusters are covered, absent, or not comparable. MOM vacancy data can guide coverage, but it does not decide product scope. [MOM job-vacancy data](https://stats.mom.gov.sg/SL/Pages/Job-Vacancy-Data-and-Other-Resources.aspx?Flag=87&PageNo=1&TRMID=650)

## Core Research Questions

1. What does current public Singapore evidence show about hiring demand, uncertainty, skills, experience, and occupational variation?
2. Which public job-search problems, support services, and workflow frictions are documented across Singapore sources?
3. What public evidence can support detailed stakeholder profiles for Singaporean citizen job seekers across industries and life stages, recruiters, employers, career coaches, source owners, ATS/recruitment platforms, AI providers, training/support bodies, and governance/operations stakeholders?
4. How do stakeholder goals, constraints, skills-in-demand signals, decision points, data/safety responsibilities, and evidence gaps differ by industry, role context, and system role?
5. Which listing fields are common, variable, rare-but-critical, missing, ambiguous, or stale across public Singapore listings?
6. What public evidence describes the application journey: documents, forms, screening, assessments, recruiter contact, hiring-manager review, interviews, and follow-up?
7. Which resume, ATS, and recruiter practices are documented, sector-specific, unproven, or unknown?
8. What public evidence exists on the time and rework involved in role research, tailoring, applications, assessments, interview preparation, and follow-up?
9. What public evidence exists on AI-assisted job seeking, including review burden, factual risk, trust, and candidate control?
10. Which Singapore sources are permitted, attributable, fresh enough, technically viable, and safe enough for a first product scope?
11. Which legitimate Singapore job-posting APIs, feeds, partner APIs, or public datasets exist; which are free or low-cost for research; and which are suitable only for market analysis, posting, or source discovery rather than live job search?

Detailed questions and hypotheses live in [research-questions-and-hypotheses.md](./00-research-operations/research-questions-and-hypotheses.md).

## Workstreams

| Stream | Method | Required output |
|---|---|---|
| Market and industry scan | Review current MOM, WSG, SkillsFuture, and other primary Singapore sources by industry and occupation. | Market and industry evidence map; coverage and evidence-gap log. |
| Stakeholder profile study | Build public-evidence stakeholder profiles for Singaporean citizen job seekers by industry/life stage, recruiters, employers/hiring managers, career coaches, training/career-support bodies, portal/API/source owners, ATS/recruitment platforms, AI providers, and governance/operations stakeholders. | Stakeholder profile catalogue with goals, workflows, information needs, skills-in-demand signals, source/data responsibilities, constraints, and evidence gaps. |
| Portal and listing taxonomy | Policy-approved public review of 30-45 live or recently closed listings across 3-5 Singapore sources and the industry clusters. | Listing-field matrix. |
| Job source API and feed scan | Review official portal APIs, partner APIs, public datasets, aggregator APIs, and third-party scraper APIs for Singapore job postings. | API/feed candidate matrix with cost, access, legitimacy, coverage, terms, freshness, and fit classification. |
| Employer and application process scan | Review public employer careers pages, application instructions, assessment/interview information, and job descriptions. | Public application-process map; employer and industry variation log. |
| Resume, ATS, and recruiter scan | Review Singapore public career guidance, public recruiter/employer material, and public ATS documentation. | Resume and ATS practice catalogue. |
| Interview-process scan | Review public employer, recruiter, career-service, and professional guidance by industry. | Interview-stage and assessment map. |
| Time and AI evidence scan | Review public studies, tool documentation, and evidence-labelled public accounts; separate Singapore evidence from other material. | Time and effort claim ledger; AI risk and review-burden ledger. |
| Source, data, and technical audit | Review adapter evidence, public terms/API/help pages, policies, and controlled authorised probes. | Source viability cards; data/provenance model; quality, security, and degradation risk map. |

## Minimum Evidence Thresholds

Before a finding influences scope, it should satisfy the strongest feasible threshold below:

- Major Singapore market claim: at least 3 current Singapore public sources, with primary sources preferred.
- Cross-industry claim: coverage across at least 4 of the 6 industry clusters, or a clear limitation.
- Stakeholder profile claim: at least 2 public sources for each major profile assertion, with industry, role, source type, and limitation recorded.
- Job-seeker industry profile: coverage must distinguish Singaporean citizen target-user evidence, the industry cluster, and avoid assuming one job-seeker journey applies to every industry.
- Recruiter, employer, or career-coach profile: public guidance can describe stated practice, but hidden workflow, actual decision weighting, and individual judgement remain unknown.
- Work eligibility, licensing, and hiring-access claim: record whether the evidence applies to Singapore citizens, PRs, work-pass holders, or unspecified candidates; only citizen-relevant evidence can drive target-user scope.
- Salary, seniority, title, contract, and work-arrangement claim: record comparability limits and do not infer fit when public listings omit or use inconsistent labels.
- Skills taxonomy claim: map source vocabulary carefully across MOM/SkillsFuture frameworks, portal fields, employer wording, credentials, and resume language before using it for matching or explanations.
- Portal/listing claim: 30-45 sampled listings across 3-5 Singapore sources, with source, retrieval date, and availability status recorded.
- Resume, ATS, recruiter, or interview claim: at least 2 independent public sources, with vendor claims separated from career-service or employer evidence.
- Time/effort claim: method, population, country, date, and source type recorded; non-Singapore or vendor claims remain gaps unless supported by Singapore evidence.
- Feature idea: at least one `FIND-` record, one named limitation, and one relevant decision input.
- Source use: unclear terms, unclear attribution, unclear freshness, or unclear access controls means `experimental`, `unavailable`, or `retired`, not approved.
- API/feed use: a source must pass separate checks for legitimacy, Singapore coverage, job-posting access, cost/free tier, terms, attribution, freshness, rate limits, provenance, and whether it supports search, posting, analytics, or application handoff.

## Known Gaps to Track From Day One

The initial gap register is maintained in [initial-research-gaps.md](./00-research-operations/initial-research-gaps.md). Expected early gaps include:

- no direct interviews or surveys, so pain severity and willingness to use JobPilot cannot be proven;
- stakeholder profiles will be based on public evidence and may miss lived experience, private workflow, informal hiring practice, or actual coaching judgement;
- Singaporean citizen targeting may still be affected by public listings that use broad, ambiguous, or non-citizen eligibility language;
- public recruiter material may not match actual screening practice;
- ATS claims may be vendor-driven, outdated, or overgeneralised;
- time-to-apply evidence may be non-Singapore, anecdotal, or methodologically weak;
- portal access may be technically possible but not policy-approved;
- API access may be free for tests but restricted to partners, posting-only, analytics-only, or non-production usage;
- salary, seniority, title, contract type, and work arrangement may be missing or hard to compare across sources;
- skills demand may use incompatible vocabularies across labour-market data, portals, employers, credentials, and resumes;
- application channels may fragment across portal apply, employer ATS, agency recruiter, email, walk-in, public-sector portals, assessments, and messaging;
- upskilling, certification, and transition-programme claims may not prove hiring value;
- AI provider policies and model behaviour may create data-use, cross-border processing, logging, prompt-injection, and verification risks;
- decision ownership, evidence-to-decision traceability, source classification, and safe MVP success measures need explicit governance;
- industry coverage may be uneven because public evidence is not equally available.

## Not In Scope During Analysis

Do not use this phase to approve:

- final UX design;
- production architecture;
- resume-generation prompts;
- automated apply flows;
- user account or personal-data model;
- portal scraping implementation;
- hiring-likelihood scoring, interview-odds claims, or employment outcome promises;
- work-pass or non-citizen optimisation as a target-user path;
- success metrics such as "increase interview rate" without later validation.

These topics can be logged as hypotheses or later design questions only after the research gate is passed.

## Research-To-Scope Gate

Move into `02-ideation-scope` only when the team has:

1. current Singapore evidence coverage across selected industries, stakeholder lenses, and source types, with missing coverage visible;
2. stakeholder profiles for selected Singaporean citizen job-seeker industries/life stages, recruiters, employers/hiring managers, career coaches, source owners, ATS/recruitment platforms, AI providers, and governance/operations stakeholders, each labelled with evidence strength and gaps;
3. a bounded problem statement labelled with evidence strength and limitations;
4. a listing-field matrix and source-viability classification for at least one viable Singapore source path;
5. application, resume/ATS, and interview catalogues that separate documented practice from unverified claims;
6. a time/effort ledger that distinguishes Singapore-specific evidence from evidence gaps;
7. documented privacy, provenance, human-control, accessibility, AI, and failure/degradation constraints;
8. completed decision-gate checklists for `DEC-001` through `DEC-005`, including owner, evidence links, limitations, stop conditions, and safe success measures;
9. a decision to proceed, narrow, conduct further web research, or stop.

Do not advance a direction when source terms are unclear, provenance cannot be shown, evidence is only anecdotal or non-Singapore, a public claim is being mistaken for a universal rule, or the proposed capability could mislead, expose personal data, or act externally without user confirmation.

## Expected Artefacts

- Research operations files and templates ready for use.
- Singapore market and industry evidence map.
- Stakeholder profile catalogue for Singaporean citizen job seekers across selected industries/life stages, recruiters, employers/hiring managers, career coaches, training/career-support bodies, source owners, ATS/recruitment platforms, AI providers, and governance/operations stakeholders.
- Source register, source viability cards, and portal listing-field matrix.
- Job source API and feed candidate matrix.
- Public application, recruiter, resume/ATS, and interview process catalogues.
- Time-and-effort and AI claim ledgers with evidence-quality labels.
- Data/provenance, privacy, accessibility, security, quality, and degradation research records.
- Cross-industry synthesis, evidence-gap register, and decision-input drafts for `DEC-001` through `DEC-005`.
- Decision-gate checklist records, source classification, and safe MVP success-measure candidates.
- Explicit proceed, narrow, research-more, or stop recommendation.
