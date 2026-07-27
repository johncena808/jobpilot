---
id: SYN-REPORT-001
status: draft
content-status: populated-pending-review
owner: research-lead
last-reviewed: 2026-07-21
authority: synthesis
scope: Singaporean citizens seeking work in Singapore
method-boundary: public desk research only; no interviews, surveys, or stakeholder outreach
links:
  - ../../research-plan.md
  - ../../00-research-operations/research-questions-and-hypotheses.md
  - ../../00-research-operations/source-register.md
  - ../../00-research-operations/coverage-matrix.md
  - ./research-synthesis.md
  - ../gaps/evidence-gaps.md
---

# JobPilot Singapore Job-Seeking Research Report

> **Review status:** The report has been populated from the completed public desk-research package. Its findings and recommendations remain subject to cross-functional editorial review, and its linked decisions are not approved until the governance gate is completed.

## Report Control

| Field | Value |
|---|---|
| Report title | JobPilot Singapore Job-Seeking Research Report |
| Geographic scope | Singapore |
| Primary population | Singaporean citizens seeking work in Singapore |
| Research method | Public desk research only |
| Evidence cut-off date | 21 July 2026 |
| Report version | 0.2 |
| Report status | Populated draft pending cross-functional and governance review |
| Research owner | Research lead |
| Required reviewers | Product owner; Singapore career/domain reviewer; source owner; technical, data, AI, privacy/legal, accessibility, security, and quality reviewers. Named human assignees remain a governance action. |
| Decision authority | The product owner is accountable for the product decisions; source, privacy/legal, technical, AI, security, accessibility, and quality approvals are additionally required where specified by the [decision gate](../../00-research-operations/decision-gate-checklist.md). |

## Revision History

| Version | Date | Author or editor | Change | Review status |
|---|---|---|---|---|
| 0.1 | 2026-07-21 | Research lead | Created report structure and population placeholders. | Structure draft |
| 0.2 | 2026-07-21 | Research lead and cross-functional research agents | Populated the report from the executed research package. | Pending editorial and governance review |

## Intended Audience

The primary audience is the JobPilot product and governance group deciding whether and how the project should move from research into ideation. Product and career/domain reviewers should use the report to assess the proposed problem and cross-industry relevance. Source, privacy/legal, AI, accessibility, security, quality, data, architecture, frontend, backend, and operations reviewers should use the relevant evidence and decision sections to identify constraints that must travel into scope and design.

The secondary audience is the future delivery team. It should treat this report as research context and decision input, not as a final UX specification, technical architecture, source approval, or implementation backlog.

## Cross-Functional Editorial Review

| Review lane | Review scope | Outcome | Remaining boundary |
|---|---|---|---|
| Singapore market, industry, career, and stakeholder review | Citizen/resident labels, dated market claims, cross-industry coverage, stakeholder hypotheses, executive consistency | Pass after corrections | Direct stakeholder validation remains absent. |
| Job-seeker journey, portals, applications, resumes/ATS, interviews, and source-governance review | Listing counts and limitations, application state, source permissions, linking, source-fact/candidate-input separation | Pass after corrections | Source classifications remain recommendations pending governance. |
| Technical, data, AI, privacy, security, accessibility, legal-boundary, quality, and operations review | Repository counts, capability/readiness boundary, AI/data controls, governance authority, legal wording, safety and degradation | Pass after corrections | Named human approvers and implementation evidence remain outstanding. |

These were research-editorial reviews, not formal product, legal, source-owner, privacy, security, accessibility, quality, or release approvals.

## Reading Guide

The **Executive Summary** provides the decision-level result. **Parts I-II** establish scope, method, market context, and stakeholder hypotheses. **Parts III-IV** explain the job-seeker journey and employment-source ecosystem. **Part V** records technical, AI, privacy, safety, accessibility, and operational constraints. **Parts VI-VII** consolidate findings, recommendations, decision inputs, evidence gaps, and the next research gates. The appendices provide traceability to canonical research records.

## Population and Formatting Rules

Apply these rules when writing the report:

1. Link every material claim to an `EVID`, `SRC`, `FIND`, study, register, matrix, or official source.
2. Separate observations from interpretation, hypotheses, recommendations, and approved decisions.
3. Label the population and measurement period for every statistic, especially when a source covers residents rather than Singaporean citizens.
4. State evidence strength and limitations next to each principal finding.
5. Do not present the purposive listing sample as statistically representative.
6. Do not convert aggregate labour-market demand into an individual's hiring probability.
7. Do not treat the HTML prototype, an executable adapter, or a technical pass result as an approved product requirement or launch source.
8. Use `unknown`, `not observed`, `not applicable`, and `not established` precisely; do not fill evidence gaps with inference.
9. Keep recommendations clearly distinct from governance approval.
10. Use tables for repeated comparisons and diagrams only when they materially clarify a journey, ecosystem, decision flow, or evidence relationship.

Use the following labels consistently:

- **Evidence:** directly supported observation or sourced statement.
- **Interpretation:** reasoned meaning drawn from one or more evidence records.
- **Hypothesis:** proposition requiring future validation.
- **Recommendation:** proposed direction based on current evidence and constraints.
- **Decision required:** matter requiring an accountable owner and named approvers.
- **Limitation:** boundary affecting confidence, transferability, or completeness.

---

# Executive Summary

## Purpose

JobPilot began with an HTML prototype and a set of job-source adapters, but neither established a validated user problem, approved source model, safe data boundary, viable AI role, or production architecture. This research was conducted to create an evidence-backed foundation before ideation and design. It supports five governed decisions: the initial segment and problem, launch-source policy, MVP boundary and success measures, personal-data/consent/retention model, and AI capability boundary.

## Research Scope

The research focuses only on Singaporean citizens seeking work in Singapore. It covers six industry clusters and eight life-stage or constraint contexts without privileging technology roles. The method is public desk research: official Singapore sources, employer and portal material, public career guidance, vendor documentation, public listing observations, and read-only repository inspection. No interviews, surveys, direct observation, stakeholder recruitment, or outreach were conducted, so user priorities, pain severity, trust, adoption, and willingness to use JobPilot remain hypotheses.

## Principal Findings

| Finding | Evidence strength | Why it matters | Key limitation |
|---|---|---|---|
| The sampled surfaces indicate that job seekers may need to make decisions across incomplete and inconsistent listing fields. | Medium-high | Missing salary basis, work arrangement, closing date, eligibility, licences, shifts, and final application route can change whether a role is actionable. | The 36 surfaces were purposively observed and are not statistically representative; prevalence and perceived difficulty are unvalidated. |
| Discovery and application routes fragment across portals, employer systems, agencies, institutions, email, assessments, and walk-ins. | Medium-high | A product must support flexible stages and candidate-confirmed action state rather than one universal funnel. | Several frontline and SME workflows remain under-covered. |
| Public visibility and executable adapters do not create an approved, reliable launch source. | High for permission boundary; medium for technical quality | Automated discovery cannot be safely assumed from the current repository or public websites. | Final permission and partnership answers require authorised external coordination. |
| Resume tailoring can be truthful and evidence-based, but universal ATS rules and outcome scores are unsupported. | Medium | JobPilot should assist evidence comparison and preparation without promising ATS passage or hiring outcomes. | Hidden recruiter weights and employer configurations remain unknown. |
| AI-assisted job seeking is visible, but Singapore-specific effectiveness, trust, correction time, and outcome benefit are unproven. | Medium for use-case relevance; low for effectiveness | AI should not be required for the first slice and must remain grounded, reviewable, and optional. | No direct-user or controlled product evaluation was conducted. |
| Privacy, accessibility, fairness, source legitimacy, security, and visible degradation are first-scope constraints. | High for the existence of the obligations; medium for final implementation detail | These concerns shape the product boundary before sensitive data, AI, or external action is introduced. | Named legal, privacy, accessibility, security, and source approvers have not signed off. |

## Overall Recommendation

**`NARROW AND PROCEED TO IDEATION`, with parallel `RESEARCH-MORE` gates.** Proceed only with a source-independent, resume-free, non-AI concept that preserves candidate control and can be evaluated with synthetic fixtures. Do not approve automated live discovery, resume ingestion, AI drafting or matching, application processing, recruiter communication, or outcome claims until their separate evidence and governance conditions are met.

## Proposed First Product Direction

The proposed first workflow serves the hypothesis of Singaporean citizens who already possess one or more role references and choose to compare job facts, expose unknowns, and plan their own preparation and application steps. It should retain candidate-entered references and minimal decision fields, work without a resume or AI, and require the candidate or a verified receipt to establish that an application was submitted. The concept must be evaluated across at least one operational/non-PMET context and one specialised, regulated, or PMET context.

## Material Constraints

- No automated third-party live-listing source is established as `approved_launch`; source-specific permission, linking, attribution, retention, and quality review remain mandatory.
- Candidate and resume data must be minimised and bound to explicit purpose, consent, retention, deletion, and provider disclosure.
- AI cannot initiate applications or messages, hide resume changes, fill unknown source facts, or become the only usable path.
- Critical comparison, status, error, and degraded-mode tasks must meet the selected accessibility baseline and avoid protected-characteristic or industry-default ranking.
- The current adapters, reports, and prototype are experiments; the repository lacks the production data contract, CI/CD, backend, persistence, observability, and semantic-evaluation evidence required for launch.

## Decisions Requiring Approval

| Decision | Proposed disposition | Required approvers | Blocking condition |
|---|---|---|---|
| `DEC-001` - initial segment and problem | Narrow to the role-reference comparison and planning hypothesis; do not select a proven demographic or industry. | Product owner; career/domain consultation | Direct-user priority and segment validation remain absent. |
| `DEC-002` - source policy | Approve no automated third-party live source; consider candidate-entered references and synthetic fixtures only after governance review. | Product owner, source owner, privacy/legal reviewer | Permission, linking, attribution, retention, quality, and partnership conditions are unresolved. |
| `DEC-003` - MVP boundary | Use a source-independent, resume-free, non-AI, candidate-controlled comparison and planning slice. | Product owner; privacy/legal and technical consultation | Concept and usability benefit remain unvalidated. |
| `DEC-004` - data, consent, and retention | Minimise data and defer resume/identity/sensitive-data processing until a reviewed lifecycle exists. | Product owner and privacy/legal reviewer; security, data, and technical consultation | Final purposes, retention periods, providers, and implementation contracts are unapproved. |
| `DEC-005` - AI boundary | Keep AI out of the essential first path; permit only later bounded experiments with grounding, review, and evaluation. | Product owner; privacy, security, quality, and technical consultation, with accessibility review for candidate-facing use | Effectiveness, correction burden, fairness, and provider choices remain unproven. |

---

# Part I - Research Foundation

## 1. Introduction

### 1.1 JobPilot Background

JobPilot began as an exploratory single-file HTML interface accompanied by a repository of job-portal adapters, shared Python output classes, fixtures, tests, and historical benchmark reports. A read-only inspection on 21 July 2026 found 33 discoverable adapters and a small passing unit-test foothold, but no production backend, persistent application store, pinned dependency contract, CI/CD workflow, observability layer, or approved live-listing feed. The assets therefore demonstrate technical exploration, not a launch-ready product ([technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md)).

The project was restarted through a research-first, governed SDLC because the existing implementation did not establish a validated user problem, a permissioned source model, a safe personal-data boundary, an evidence-based AI role, or an approved architecture. The active sequence is analysis and research before ideation, design, delivery, quality/operations, and evaluation; research evidence informs later decisions but does not silently become a requirement ([research plan](../../research-plan.md), [documentation lifecycle](../../../README.md)).

### 1.2 Purpose of This Report

This report consolidates the executed Singapore desk research into one readable, traceable decision input. It explains what the public and repository evidence supports, where evidence is incomplete, which propositions remain hypotheses, and what conditions apply before JobPilot advances. Its immediate role is to support governance review of `DEC-001` through `DEC-005` and, if those gates are satisfied, bounded ideation—not to approve a design or build ([research synthesis](./research-synthesis.md), [decision-gate checklist](../../00-research-operations/decision-gate-checklist.md)).

The report is subordinate to the canonical evidence records, structured studies, findings, source cards, and decision inputs it links. If a summary statement loses a population, date, method, or limitation present in a canonical record, the canonical record governs.

### 1.3 Problem Context

The evidence does not show that Singapore lacks jobs or job-search services. It shows that a job seeker may need to decide across incomplete listing fields, sector-specific credentials and work conditions, fragmented application routes, uncertain freshness and recruiter practice, personal-data risk, and optional automation whose benefit is unproven. Aggregate demand can coexist with restructuring, unsuitable conditions, inaccessible processes, or a poor individual match ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md), [research synthesis](./research-synthesis.md)).

**Hypothesis:** JobPilot may reduce avoidable work and uncertainty for Singaporean citizens who already have one or more role references and want to compare candidate-entered or source-permitted job details and explicit unknowns, prepare truthful evidence, and plan their own next steps. Candidate-entered details remain user-confirmed or unverified rather than source-confirmed. Desk research supports this as a problem worth testing; it does not establish its frequency, severity, priority, adoption, or willingness to pay ([problem brief](../../problem-brief.md)).

### 1.4 Treatment of the HTML Prototype

`jobpilot.html` is treated as forensic interaction evidence and a source of questions. It combines UI, browser-side provider and portal calls, optional browser storage, and user-facing workflow ideas in one file. Its use of a browser-held AI-provider key and direct external calls is not an acceptable production secret or source boundary, and prototype behaviour does not demonstrate usefulness, accessibility, permission, persistence, or safe automation ([technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md), [launch-readiness finding](../../03-findings/privacy-accessibility-and-operations/FIND-repository-capability-is-not-launch-readiness.md)).

No prototype control, label, state transition, data field, AI action, or portal integration is an approved requirement. In particular, saving, tracking, opening, or preparing a role cannot establish `Applied`; that state requires deliberate candidate confirmation or a verified submission receipt ([product guardrails](../../../00-governance/product-guardrails.md)).

### 1.5 Decisions Informed by the Research

| Decision ID | Decision question | Evidence required | Current status |
|---|---|---|---|
| [`DEC-001`](../decision-inputs/dec-001-segment-and-problem.md) | Which Singaporean-citizen workflow context has enough documented friction to carry into ideation, and what remains a segment hypothesis? | Market evidence, six-cluster comparison, stakeholder profiles, coverage and gaps. | `ready-for-governance-review`; recommendation is to narrow to a workflow segment, not approve a demographic or industry as the proven first market. |
| [`DEC-002`](../decision-inputs/dec-002-source-policy.md) | Which source paths are permitted, attributable, fresh, semantically reliable, and operationally viable for the stated use? | Terms/access review, listing observations, nine source cards, API scan, repository quality evidence. | `ready-for-governance-review`; no automated third-party live-listing source is `approved_launch`. |
| [`DEC-003`](../decision-inputs/dec-003-mvp-boundary.md) | What narrow, candidate-controlled outcome may be explored, and which capabilities must be deferred or prohibited? | Portal-field matrix, workflow studies, technical readiness, privacy and AI boundaries. | `ready-for-governance-review`; proposed first slice is source-independent, resume-free, and non-AI. |
| [`DEC-004`](../decision-inputs/dec-004-data-consent-retention.md) | What candidate data is necessary, for what purpose, under what consent, retention, deletion, and provider rules? | PDPA/recruitment evidence, provenance study, provider controls, safety findings. | `ready-for-governance-review`; minimal data is proposed and resume/identity/sensitive-data processing remains deferred. |
| [`DEC-005`](../decision-inputs/dec-005-ai-boundary.md) | Which AI uses, if any, can be tested safely, and which actions or claims are unacceptable? | Singapore AI evidence, provider review, IMDA/CSA controls, factuality and evaluation requirements. | `ready-for-governance-review`; the essential first path remains non-AI and autonomous external action is prohibited. |

## 2. Scope and Boundaries

### 2.1 Geographic Scope

The sole product-research geography is Singapore. Market evidence, roles, portals, employers, application routes, career-support services, employment practices, privacy context, and source-policy questions were selected for people seeking work located in Singapore. Overseas roles and overseas job-search optimisation are outside this report, and non-Singapore material may appear only as clearly labelled vendor-capability or methodological context ([research plan](../../research-plan.md)).

### 2.2 Target Population

The target population is **Singaporean citizens seeking work in Singapore**. The research does not use permanent-resident, work-pass, sponsorship, quota, or overseas-candidate evidence as target-user evidence. Such material may be retained only as context, contrast, an eligibility signal explicitly stated by a source, or a limitation.

Singapore labour statistics do not always isolate citizens. Where a source reports `resident`, this report preserves the official meaning—Singapore citizens and permanent residents—and does not relabel the result as citizen-only. Whole-economy or employer-vacancy measures are likewise identified as such. This distinction is required because aggregate growth, vacancy demand, or resident outcomes cannot establish a Singaporean citizen's individual suitability or hiring probability ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md)).

### 2.3 Industry Coverage

The research compares six provisional clusters:

1. financial services, business, and professional services;
2. healthcare, education, and social services;
3. retail, hospitality, food services, and customer operations;
4. transport, logistics, manufacturing, and the built environment;
5. technology and digital roles; and
6. public-sector, community-facing, and other regulated roles.

These clusters are comparison lenses, not market segments approved for launch. They were chosen to span PMET and non-PMET, office and operational, specialist and generalist, regulated and unregulated, site-based and potentially flexible work. The breadth counters the repository benchmark's technology/finance concentration and prevents vacancy counts from deciding product scope. Public evidence is adequate for limited market and listing claims across all six clusters, but workflow depth remains uneven ([coverage matrix](../../00-research-operations/coverage-matrix.md), [industry comparison](./singapore-industry-comparison.md)).

### 2.4 Stakeholder Coverage

Singaporean citizen job seekers are the primary product users under investigation. The research also covers actors who shape their information, decisions, access, data, and risk: recruiters and talent-acquisition teams; employers and hiring managers; career coaches and public employment-support bodies; training providers, career offices, mentors, professional associations, and communities; job portals, API/feed providers, and source owners; ATS and recruitment-platform providers; AI providers; government and regulators; and privacy, legal, accessibility, security, quality, CI/CD, operations, support, and reliability stakeholders ([stakeholder-profile catalogue](../../02-structured-studies/stakeholder-profiles/README.md)).

These secondary groups are research lenses, not assumed JobPilot customers. Public material can describe their stated services, workflows, constraints, and responsibilities; it cannot expose private decision weights or establish that any group endorses JobPilot.

### 2.5 Method Boundary

The phase used public-web and repository desk research only. Sources included official Singapore labour and skills material, public career guidance, public listings and employer process pages, recruiter and ATS/vendor documentation, portal terms and API documentation, privacy/accessibility/security guidance, and read-only repository evidence. No job seeker, recruiter, hiring manager, employer, coach, source owner, or platform operator was recruited, interviewed, surveyed, observed, messaged, or otherwise contacted ([methodology and limitations](../../00-research-operations/methodology-limitations.md)).

This boundary supports descriptions of public facts, documented practices, cross-source patterns, technical observations, constraints, and hypotheses. It does not support claims about lived experience, behavioural frequency, hidden selection rules, or product value.

### 2.6 Explicit Exclusions

- Non-citizen, permanent-resident, work-pass, sponsorship, quota, and overseas-job optimisation as target-user paths.
- Interviews, surveys, diary studies, stakeholder outreach, usability testing, or collection of raw resumes, applications, credentials, recordings, or other personal data.
- Approval of final UX, production architecture, portal scraping, automated application submission, recruiter messaging, resume mutation, account/credential capture, or AI-generated application material.
- Claims of ATS passage, interview probability, offer probability, hiring likelihood, job safety, or improved employment outcomes.
- Ranking industries or individuals from aggregate vacancy counts, resident employment trends, protected characteristics, life stage, disability, caregiving, or inferred personal circumstances.
- Treating public visibility, technical access, an API key, free pricing, an adapter pass, or prototype behaviour as source permission or product approval ([research plan](../../research-plan.md), [source policy](../../../00-governance/source-policy.md)).

## 3. Research Questions

### 3.1 Question Groups

| Theme | Research-question IDs | Decision supported | Report sections |
|---|---|---|---|
| Singapore labour market | `RQ-001`–`RQ-003` | `DEC-001`, `DEC-003` | 6–8, 22–25 |
| Job seekers and stakeholders | `RQ-019`–`RQ-025` | `DEC-001`, with constraints for `DEC-002`–`DEC-005` | 8, 15, 20–21, 28–29 |
| Portals, listings, APIs, and sources | `RQ-004`–`RQ-006`, `RQ-017`–`RQ-018` | `DEC-002`, `DEC-003` | 9–10, 16–17, 21–27 |
| Applications, recruiters, resumes, ATS, and interviews | `RQ-007`–`RQ-011`, with stakeholder lenses in `RQ-020`–`RQ-023` | `DEC-001`, `DEC-003`, `DEC-004` | 11–15, 22–27 |
| Time, effort, AI, and trust | `RQ-012`–`RQ-014`, with provider lens `RQ-024` | `DEC-003`, `DEC-005` | 14, 18, 22–29 |
| Privacy, safety, accessibility, and fairness | `RQ-016`, `RQ-025` | `DEC-003`–`DEC-005` | 19–21, 26–29 |
| Product and technical readiness | `RQ-015`–`RQ-018`, supported by the repository audit | `DEC-002`–`DEC-005` | 16–21, 25–29 |

The canonical wording, required evidence, and executed outcome for all 25 questions are maintained in the [research-question register](../../00-research-operations/research-questions-and-hypotheses.md).

### 3.2 Hypotheses Entering the Research

| Starting hypothesis | Related questions | Disposition after desk research | Basis and remaining boundary |
|---|---|---|---|
| Job-seeking constraints differ by industry, role context, and experience. | `RQ-001`, `RQ-003`, `RQ-019` | **Partially supported** | Market, listing, credential, work-condition, and process differences are documented across six clusters and eight life-stage lenses; lived severity and preferred support remain untested. |
| Public services already address parts of the job-search workflow. | `RQ-002`, `RQ-022`, `RQ-023` | **Supported as documented practice** | WSG, SkillsFuture, e2i, career centres, Careers@Gov, SG Enable, and related services cover coaching, training, matching, inclusive employment, and transition support; awareness, use, satisfaction, and outcomes are not established. |
| Public evidence coverage would be uneven across sectors and stakeholders. | `RQ-003`, `RQ-020`–`RQ-025` | **Supported** | All six clusters have limited market/listing coverage, but frontline, SME, agency, operational, and some regulated workflows are materially weaker than public-sector, technology, and finance examples. |
| Listings are incomplete and inconsistent, and provenance/freshness matter as much as extracted fields. | `RQ-004`–`RQ-006` | **Supported within the sample** | Thirty-six purposive surfaces showed universal titles/employers but material variance in salary, work arrangement, closing date, eligibility, stable identity, and route; statistical prevalence is not established. |
| Application journeys fragment and cannot be represented by one fixed funnel. | `RQ-007`, `RQ-010`, `RQ-011` | **Supported as a cross-source pattern** | Public routes include portal, employer, institution, agency, email, walk-in, assessment, and interview handoffs; stages are optional, repeatable, and role-specific. |
| Universal ATS rules and hidden recruiter weights are often overgeneralised. | `RQ-008`, `RQ-009` | **Supported** | Truthful, relevant, concise evidence is documented; a universal pass score, keyword threshold, file rule, recruiter-read time, or employer configuration is not. |
| Defensible Singapore-specific task-time evidence would be scarce. | `RQ-012`, `RQ-014` | **Supported** | No defensible Singapore average was found for role comparison, resume tailoring, form entry, interview preparation, follow-up, or AI correction. |
| AI may help with drafting but could add factual checking and correction burden. | `RQ-013`, `RQ-014` | **Unresolved for effectiveness** | Public Singapore products establish use-case relevance, while governance sources establish review and control needs; net time saved, trust, factuality, correction effort, and employment effect are unproven. |
| Existing adapters may be technically useful but are not automatically valid or permitted product sources. | `RQ-015`, `RQ-016` | **Supported** | Thirty-three adapters and historical reports show exploratory capability, while semantic identity defects, missing provenance, terms restrictions, and absent production infrastructure prevent launch-readiness claims. |
| Free or low-cost source access may exist, but many legitimate paths will be partner, posting, analytics, or experimental rather than open search. | `RQ-017`, `RQ-018` | **Supported** | Adzuna and Jooble remain experimental; major source-owner APIs are partner/posting/analytics paths; official portals lack a confirmed public search API; no automated source is approved. |
| Human control, provenance, accessibility, privacy, security, and visible degradation should bound the first scope. | `RQ-016`, `RQ-025` | **Supported as control requirements** | Public policy/standards and repository risks support these boundaries; final legal interpretation, implementation, usability, and named approvals remain downstream gates. |

No starting hypothesis was promoted to a validated user need or approved feature. The [execution outcome matrix](../../00-research-operations/research-questions-and-hypotheses.md) records the detailed disposition question by question.

## 4. Methodology

### 4.1 Research Design

The research used a convergent desk-research design executed on 21 July 2026. Separate workstreams examined: the Singapore labour market and six industries; stakeholder profiles; portal/listing fields; source APIs and feeds; employer applications; resumes, ATSs, and recruiter guidance; interview stages; time/effort and AI claims; and source, data, privacy, accessibility, security, quality, and technical readiness. The research lead then integrated the outputs into findings, gaps, synthesis, and five decision inputs ([research plan](../../research-plan.md), [research log](../../00-research-operations/research-log.md)).

Each workstream was bounded to public evidence and non-interactive repository inspection. The design intentionally combined market context, public workflow descriptions, observed listing surfaces, provider documentation, and technical evidence so no single evidence type could stand in for user validation or source approval.

### 4.2 Evidence Hierarchy

The governing hierarchy prioritises consented firsthand research and verified contracts, followed by measured product/connector evidence, primary reports and official data, reputable secondary analysis, and finally opinion, prototype behaviour, and unverified ideas. This phase had no firsthand research, so current primary Singapore sources—MOM, WSG, SkillsFuture, PDPC, IMDA, CSA, GovTech, PSD/Careers@Gov, MOE, and SG Enable—formed the strongest external tier ([evidence policy](../../../00-governance/evidence-policy.md)).

Official employer and portal pages support statements about their published processes or visible surfaces. Vendor documentation supports claims about a platform's documented capability, configuration, limits, or policy, but not what a particular employer does. Secondary or promotional sources were used only when their method, population, date, and limitations were visible; unsupported time, ATS, AI, or outcome claims were coded `unverified_claim` and excluded from scope decisions ([evidence-coding guide](../../00-research-operations/evidence-coding-guide.md)).

Evidence was labelled `verified_public_fact`, `documented_practice`, `cross_source_pattern`, `hypothesis`, or `unverified_claim`. Even a verified fact could influence scope only with its population, date, method, coverage, and limitation intact.

### 4.3 Source Selection

Sources were selected for direct relevance to Singapore employment, currentness at the 21 July 2026 evidence cut, authority, retrievability, population clarity, and ability to answer a named research question. Current primary Singapore material was preferred; employer, source-owner, ATS, API, and AI-provider documentation was selected for the capability or practice it could directly establish. Every considered source was logged with intended use, quality, status, stakeholder lens, and limitation in the [source register](../../00-research-operations/source-register.md).

Claims were excluded or downgraded when the population was unclear, the method was absent, the evidence was non-Singapore without a legitimate contextual purpose, the material was stale for the claim, the source was promotional, or public visibility was being confused with permission. Resident statistics were retained only with their resident label. Public listings and policies were treated as time-sensitive observations, not permanent source characteristics.

### 4.4 Listing Observation Method

The listing study recorded what a job seeker could observe on 36 public Singapore search-card or direct-detail surfaces on 21 July 2026: nine each from MyCareersFuture, Careers@Gov, JobStreet, and Indeed. The purposive sample covered all six industry clusters, with 4–10 observations per cluster. Researchers coded observed and missing fields, surface type, source, industry, availability signal, and evidence URL without logging in, applying, bypassing access controls, contacting stakeholders, or running a new portal scraper ([36-listing study](../../02-structured-studies/listing-taxonomy/listing-sample-36.md)).

The method describes the captured surface, not every field that might exist deeper in the source. Search-result evidence sometimes lacked a stable individual URL, and search indexes can lag source pages. `Open` means the surface appeared current; it is not an authorised API verification. The study is purposive and cannot estimate field prevalence across the Singapore market. It supports taxonomy and risk findings only and is independent of source permission.

### 4.5 Stakeholder-Profile Method

Public labour, career-support, employer, portal, provider, standards, and policy evidence was converted into structured stakeholder lenses. The job-seeker catalogue covers six industry contexts and eight life-stage or constraint contexts; companion studies cover hiring/career support and platform/AI/governance actors. Each profile records public context, plausible goals and workflows, information needs, constraints, trust and accessibility boundaries, possible JobPilot support, and explicit unknowns ([stakeholder-profile catalogue](../../02-structured-studies/stakeholder-profiles/README.md)).

Profiles were required to distinguish evidence-backed context from `hypothesis`, use at least two public sources for major assertions where feasible, preserve industry and population labels, and avoid inferring protected or private facts. They are not personas, behavioural segments, or composites of interviews. A person can span multiple clusters and life-stage lenses; JobPilot must ask about relevant preferences rather than infer age, disability, caregiving, unemployment, income, health, or urgency.

### 4.6 Source and API Evaluation Method

Nine source paths were evaluated separately from listing visibility and adapter executability. Reviewers examined owner and source type, intended use, Singapore coverage, search/posting/analytics direction, authentication or partnership model, public cost/quota signals, relevant terms, automation restrictions, attribution, retention/deletion, canonical identity, freshness, rate limits, redirects, known quality risks, and operational degradation. Findings were recorded in individual [source-viability cards](../../02-structured-studies/source-viability-cards/README.md) and the [candidate API/feed scan](../../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md).

Classifications are use-specific: `approved_launch`, `research_only`, `partner_gated`, `market_analysis_only`, `scraper_prohibited`, `experimental`, `unavailable`, or `retired`. A public page, free tier, trial key, successful request, or third-party scraper does not establish source-owner permission. Unclear terms, attribution, provenance, retention, or freshness force a non-launch classification.

### 4.7 Repository and Technical Inspection

The 21 July 2026 technical study inspected the HTML prototype, all direct portal directories, shared dataclasses, runner, committed performance reports, fixtures, tests, dependency and automation files, and operational surfaces without issuing live portal requests or changing adapter code. A bytecode-free dry-run discovered 33 adapters and listed six configured query bundles. A bounded, fixture-free test command ran 31 Careers@Gov helper/schema tests successfully. Historical reports dated 19 July 2026 were aggregated for execution and semantic observations ([technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md)).

The inspection separately assessed entrypoint presence, shared output shape, search/detail identity, result relevance, duplicate and freshness handling, provenance completeness, fixture/test coverage, reproducibility, CI/CD, backend and persistence, secrets, observability, and multi-industry representation. No live access, load, permission, or user-value claim was made. The method established a candidate adapter library with confirmed quality and infrastructure gaps, not production readiness.

### 4.8 Evidence Coding and Synthesis

The evidence flow was:

```text
public or repository source -> evidence/source record -> structured study
-> finding -> cross-industry and cross-theme synthesis -> decision input
```

Records carried source, date, method, stakeholder lens, streams, industries, evidence label, confidence, limitations, and links. Facts, interpretations, contradictions, product implications, and unknowns were kept separate. Cross-source claims required coverage across at least four of six clusters or an explicit limitation; stakeholder claims required corroboration where feasible; low-method, vendor, or non-Singapore claims could not drive scope ([evidence-coding guide](../../00-research-operations/evidence-coding-guide.md), [coverage matrix](../../00-research-operations/coverage-matrix.md)).

The integrated outputs are the [current-state evidence map](./current-state-public-evidence-map.md), [industry comparison](./singapore-industry-comparison.md), [research synthesis](./research-synthesis.md), [evidence-gap register](../gaps/evidence-gaps.md), and `DEC-001` through `DEC-005`. Recommendations remain distinct from approval.

### 4.9 Quality Controls

Quality control combined evidence traceability, coverage review, claim discipline, technical reproducibility checks, and governance separation:

- the research log records the market/stakeholder, application/workflow, portal/API, AI/privacy/safety, technical-readiness, and integration workstreams and their open questions;
- the coverage matrix exposes weak industry, stakeholder, and source areas rather than smoothing them into universal claims;
- every decision input links evidence, limitations, stop conditions, downstream validation, and required accountable roles;
- citizen, resident, whole-economy, and employer-vacancy measures retain their original population labels;
- vendor claims, prototype behaviour, technical pass results, and public-page access are barred from becoming requirements or permissions without corroboration;
- local-link validation, duplicate-ID checks, Markdown whitespace review, and a scoped unfinished-content scan are required before report completion.

The [decision-gate checklist](../../00-research-operations/decision-gate-checklist.md) defines cross-functional review by product, source/integration, privacy/legal, technical, security, accessibility, quality, and sponsor roles. At this report stage, those required reviews are governance gates; completion of the desk research does not imply that all named approvers have signed off.

## 5. Research Limitations

| Limitation | Effect on confidence | Affected sections | Required follow-up |
|---|---|---|---|
| No direct stakeholder interaction | Public facts and documented practices are credible for context, but problem frequency, pain severity, priorities, comprehension, trust, review burden, adoption, and willingness to use remain hypotheses. | 1–3, 8–15, 22–30 | Conduct consented, accessible research with Singaporean citizen job seekers and relevant stakeholders before choosing a proven segment or claiming user value. |
| Citizen-specific data limitations | Many detailed industry, re-entry, participation, and employment measures combine citizens and PRs as `residents`; whole-economy growth also includes non-residents. | 6–8, 22–25, 30 | Obtain or commission citizen-only breakdowns where a decision depends on them; otherwise retain population labels and limit conclusions. |
| Purposive listing sample | The 36 surfaces reveal field and source variation but cannot estimate market prevalence, represent every portal/employer, or independently verify current availability. | 7, 9–10, 16, 22–26 | Repeat with an approved method, stratified sampling, dated canonical identity, and permissioned freshness checks before quantitative claims. |
| Limited visibility into internal hiring decisions | Public pages show stated criteria and stages, not hidden recruiter weights, employer configuration, shortlist rationale, actual compliance, or team preference. | 7–8, 11–15, 18, 20, 22–25 | Conduct authorised recruiter/employer research and process validation; do not encode universal ATS, fit, or interview rules. |
| Volatile source and provider conditions | Terms, APIs, prices, quotas, models, data-use settings, authentication, page structures, and listing availability can change after the evidence cut. | 9–10, 16–21, 26–29 | Revalidate source/provider conditions at each decision and release gate; maintain dated classification, health, revocation, and degradation records. |
| No product-outcome evaluation | The research cannot show that JobPilot saves time, reduces errors, improves decisions, increases applications/interviews/offers, or avoids harm. | 14, 18, 22–30 | Run non-AI concept evaluation first, followed by controlled synthetic/permissioned technical tests and direct task research using safe measures. |
| Uneven cross-industry workflow depth | Market and listing context spans all six clusters, but frontline, SME, agency, logistics, manufacturing, built-environment, and some regulated application/interview processes are under-documented. | 7–8, 12–15, 22–29 | Add targeted public research and direct validation, including at least one operational/non-PMET and one specialised, regulated, or PMET context. |
| Repository evidence is historical and bounded | Adapter reports cover three query families, unit tests cover one portal's helpers/schema, and no live request, load test, production deployment, or full semantic evaluation was performed. | 4, 16–18, 21, 25–29 | Establish an approved source route, versioned contract, synthetic multi-industry corpus, deterministic CI, semantic gates, observability, and release evidence. |

These limitations are governed in the [methodology note](../../00-research-operations/methodology-limitations.md) and [evidence-gap register](../gaps/evidence-gaps.md). Missing evidence is recorded as a gap, not replaced with confidence or prototype intuition.

---

# Part II - Singapore Employment Context

## 6. Singapore Labour-Market Overview

### 6.1 Key Takeaways

- Singapore's labour market remained active in 1Q 2026, but positive aggregate indicators did not mean every citizen, sector, occupation, or vacancy faced the same conditions.
- Demand and difficulty coexisted: vacancies and selected in-demand occupations sat alongside cautious hiring, restructuring, resident-employment declines in some sectors, and experience or specialised-skill requirements.
- Market evidence can guide coverage and comparison fields; it cannot choose a first product segment, score an individual, or predict an application, interview, offer, or employment outcome ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md)).

### 6.2 Current Labour-Market Conditions

The latest official evidence collected for this report describes an active but differentiated market:

| Indicator | Population and period | Research interpretation | Limitation |
|---|---|---|---|
| Citizen unemployment was **3.1%**. | Singapore citizens, March 2026 | Some citizens remained in active search despite overall employment expansion. | Does not describe search experience, duration, or industry. |
| Total employment grew by **9,400** in 1Q 2026. | Whole economy, 1Q 2026 | Aggregate employment continued to expand. | Not citizen-only; total growth includes non-resident employment. |
| **73,300** vacancies and **1.46 vacancies per unemployed person** were reported. | Whole economy, March 2026 | Aggregate labour demand remained firm, though the ratio had eased from December 2025. | Does not show suitability, accessibility, job quality, source completeness, or matching friction. |
| Resident re-entry within six months of retrenchment was **60.7%**. | Retrenched residents, 1Q 2026 | Transition support remains relevant because a substantial minority had not re-entered employment within six months. | Residents include citizens and PRs; the measure does not explain outcomes or application effort. |
| **49.3%** of 2025 vacancies were newly created; **31.5%** required no prior experience, **20.2%** required one year, and **51.1%** of PMET vacancies required two to five years. | Employer vacancies, 2025 | Experience requirements vary materially; `entry level` is not one uniform category. | Vacancy categories do not reveal employer screening decisions. |
| Academic qualifications were not the main hiring determinant for **79.6%** of vacancies; relevant experience (**48.2%**) and skills/abilities (**20.1%**) were separately reported priorities. | Employer vacancies, 2025 | Skills and evidence of experience warrant explicit comparison. | Qualifications can still be mandatory in specialist or regulated work. |

These are `verified_public_fact` claims from the dated official sources catalogued in the [Singapore market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md). They are context, not measures of JobPilot user need.

### 6.3 Uncertainty, Restructuring, and Employer Caution

MOM's 1Q 2026 outlook described resilient conditions alongside more cautious hiring and wage decisions amid external uncertainty. During 2025, resident employment grew in Financial Services and Health & Social Services but declined in Information & Communications and Professional Services after growth in 2024 and shifted away from Retail and F&B. Financial and Professional Services also showed restructuring or retrenchment pressure while some related occupations and vacancies remained in demand ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md)).

**Interpretation:** vacancy demand, employment change, hiring caution, and restructuring measure different things and can move in different directions. A high-vacancy cluster can still contain roles with unsuitable schedules, pay, location, credentials, contract terms, or assessment burden. Conversely, a sector-level decline does not make every role unavailable. JobPilot must therefore preserve dates, population, sector, source, and uncertainty rather than convert a macro signal into an individual-fit or hiring-probability score.

### 6.4 Skills Demand

Official evidence identified demand across PMET and non-PMET work: auditors and financial/investment advisers; nurses; teaching and training professionals; software, systems, data, and AI-related roles; engineering professionals and civil engineers; waiters, shop sales assistants, drivers, and construction labourers. SkillsFuture's published taxonomy spans business and financial management, critical core skills, engineering and manufacturing, IT and data management, operational excellence, and organisational and people management ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md)).

MOM also reported that 24.3% of employers experienced workforce skills gaps, and that relevant experience and skills/abilities often mattered more than academic qualifications as the main hiring determinant. These findings support explicit, evidence-based comparison of experience, skills, licences, qualifications, and recency. They do not support a universal skill vocabulary, because MOM, SkillsFuture, portals, employers, credentials, and resumes use non-equivalent terms. SkillsFuture's 2025 report also relies principally on 2019–2023 job-posting analysis, so pathway or similarity signals must retain their time boundary.

**Limitation:** an occupation being in demand, a skill appearing in postings, or two roles being similar does not establish readiness, interest, accessibility, acceptable pay or conditions, or likelihood of hire.

### 6.5 Citizen and Resident Evidence Boundary

| Population label | Examples used in this report | Permitted interpretation |
|---|---|---|
| **Citizen-specific** | 3.1% citizen unemployment in March 2026; citizen eligibility in some support schemes. | Direct context for the target population, still not an individual prediction. |
| **Resident** | Sector employment changes; six-month re-entry after retrenchment; labour-force participation and mobility. | Context for citizens and PRs together; never restate as citizen-only or assume the same rate for citizens. |
| **Whole economy / total employment** | Total employment growth; vacancy count; vacancies-per-unemployed ratio. | Macro demand and coverage context; may include resident and non-resident employment. |
| **Employer vacancies** | Experience, qualification, remote-capable, hard-to-fill, and newly created vacancy measures. | Employer-side conditions for the surveyed vacancies; not applicant behaviour or individual employer configuration. |
| **Graduates, programme participants, or service users** | MOE graduate outcomes; conditional Jobseeker Support, Career Starter, Level-Up, and SG Enable programmes. | Evidence that a situation or support path exists; not proof that all participants are citizens or share the same needs. |

Every derived claim must retain the source population and period. Where citizen-only detail is unavailable, the correct state is `not established`, not an estimate inferred from resident data ([market evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md)).

### 6.6 Product Implications

**Evidence-backed implications:**

- market context must show source, date, geography, sector, and population;
- role comparison must keep experience, qualifications, skills, work arrangement, schedule, location, employment type, salary, licences, and application route distinct where the source provides them;
- missing or ambiguous values must remain `unknown`, not be filled from market averages or AI inference;
- both PMET and non-PMET, self-service and assisted, office and operational pathways must be represented in evaluation;
- market demand and skills similarity must never be described as hiring likelihood.

**Hypotheses for later evaluation:** clear market context may help users interpret contradictory signals; structured skill/experience evidence may reduce comparison burden; and work-condition visibility may prevent unsuitable applications. Current desk research does not establish that users want these functions or that JobPilot can deliver them effectively ([problem brief](../../problem-brief.md), [research synthesis](./research-synthesis.md)).

## 7. Cross-Industry Comparison

### 7.1 Industry Clusters

The six-cluster taxonomy provides enough breadth to expose materially different role families, mandatory requirements, work conditions, channels, and assessments without claiming that each cluster is internally uniform. It deliberately includes operational/non-PMET and specialised/regulated or PMET contexts because the repository's historical query bundles concentrate on software engineering, data/AI, and finance/risk. Cluster placement is a research convenience; a healthcare logistics, public-sector digital, or financial technology role may cross boundaries ([industry comparison](./singapore-industry-comparison.md), [technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md)).

Market signals in the comparison are public facts or documented practice. Most workflow, assessment, and user-goal descriptions remain `hypothesis` where employer-level or direct-user evidence is absent.

### 7.2 Comparison Matrix

| Industry cluster | Role families | Credentials or licences | Work constraints | Application channels | Assessments or interviews | Evidence gaps |
|---|---|---|---|---|---|---|
| Financial, business, and professional services | Finance, audit, compliance, advisory, operations, corporate services, and varied professional services. | Professional qualifications or regulated credentials can be mandatory for specific roles; requirements must be source-stated. | Seniority, client/domain context, salary, work arrangement, confidentiality, and restructuring uncertainty. | Portal, employer, recruiter/agency, and professional-network routes are plausible; prevalence is not established. | Analytical, case, client, regulatory, or professional assessments may differ; aggregate evidence does not establish a standard sequence. | Citizen-only demand and application burden; assessment prevalence; adjacent-industry acceptance; SME versus large/regulated employers. |
| Healthcare, education, and social services | Clinical, nursing, care, teaching, training, social-service, programme, administrative, and support work. | Registration, licence, qualification, safeguarding, background-check, and language requirements can be role-specific hard stops. | On-site work, shifts/on-call, location, physical demands, caseload, sensitive data, and contract terms. | Employer/institution sites, portals, public services, and regulated recruitment routes. | Clinical/proficiency, teaching, practical, safeguarding, panel, or document checks may apply; roles are not interchangeable. | Citizen-only occupational detail; registration rules; schedule/caseload disclosure; employer process and assessment accessibility. |
| Retail, hospitality, food services, and customer operations | Customer service, sales, food service, hotel/outlet operations, contact centre, logistics support, and supervision. | Food safety, service, language, or operational credentials may matter, but sample-wide prevalence is not established. | Outlet/location, shifts, weekends, physical demand, pay basis/incentives, start date, commute, and part/full-time status. | Portal, employer, agency, event, messaging, and walk-in routes may coexist. | Interviews, trials, service scenarios, or operational checks are plausible; detailed public evidence is weak. | Why vacancies coexist with resident-employment decline; channel mix; shift/variable-pay completeness; progression, retention, and job quality. |
| Transport, logistics, manufacturing, and built environment | Engineering, technician, production, quality, maintenance, supply chain, warehouse, transport/driver, project, and construction roles. | Driving/equipment licences, safety certification, professional registration, and site credentials can be mandatory. | Site/location, shifts, transport, overtime, physical/environmental demands, travel, and contract. | Portal, employer, agency, contractor, and direct operational routes are plausible. | Technical/practical tests, licence checks, medical or safety checks may vary by role; no common sequence is established. | Citizen-suitable share versus non-resident growth; licence lead time; SME/large-employer process; accessibility and transport constraints. |
| Technology and digital roles | Software, data, infrastructure, security, product, design, support, operations, and domain-digital work. | Formal licences are less common, but demonstrable stack, portfolio, security, domain, or professional credentials may be material. | Stack/platform recency, architecture and delivery context, portfolio, work arrangement, seniority, stability, and take-home burden. | Portals, employer sites, recruiters, communities, and professional networks. | Coding, take-home, system-design, portfolio, technical, and behavioural stages are plausible and employer-specific. | Citizen-only and stack-specific demand; assessment burden; portfolio practice; adjacent-skill and non-traditional-credential acceptance. |
| Public-sector, community-facing, and regulated roles | Policy, operations, service delivery, community, regulation, security, infrastructure, corporate, and digital functions across agencies. | Citizenship, clearance, professional, physical, or statutory requirements matter only where explicitly stated; never infer them. | Agency context, public purpose, closing dates, site/security, work arrangement, and role-specific operating conditions. | Careers@Gov or agency routes, with role-specific public application instructions. | Competency-based review, case studies, practical tasks, panels, or checks are documented possibilities; agency sequences vary. | Comparable vacancy totals; agency-specific assessment, clearance and eligibility; accessibility; mapping private/public titles. |

Detailed market signals, evidence strength, and limitations are retained in the [canonical industry comparison](./singapore-industry-comparison.md) and [industry job-seeker profiles](../../02-structured-studies/stakeholder-profiles/job-seekers-by-industry.md).

### 7.3 Shared Patterns

Across the six clusters, a shared comparison core is defensible: canonical source, employer/agency, role title, location, posted and closing dates, employment type, salary and basis, experience, qualifications, skills, work arrangement, schedule, application route, and availability state. All clusters also require provenance, explicit unknowns, truthful evidence, candidate control, and a flexible application-stage vocabulary.

However, the shared pattern is field and control oriented, not a universal user journey. Public evidence supports that relevant skills and experience matter, that listings omit consequential information, and that channels and stages vary. It does not support one fit score, one resume rule, one assessment sequence, or one reason why a vacancy is difficult to fill ([industry comparison](./singapore-industry-comparison.md), [coverage matrix](../../00-research-operations/coverage-matrix.md)).

### 7.4 Important Industry Differences

Industry extensions can determine whether a role is actionable: professional licence or registration; citizenship/security condition; shift, on-call, or weekend pattern; site, equipment, physical, or travel demands; safeguarding or language requirements; portfolio or technical stack; variable pay; outlet; and assessment type. In operational work, commute, schedule, pay basis, and physical conditions can dominate semantic title similarity. In regulated work, one missing credential can be a hard stop. In technology, recency and demonstrable context matter more than keyword count. In public-sector work, agency, closing date, competency language, and explicit eligibility may shape preparation.

Application routes also differ. Some contexts are portal- or employer-ATS-centred; others may involve agencies, institutions, events, messaging, or walk-ins. Assessment possibilities range from document/eligibility checks to technical, practical, service, clinical, case, panel, or security-related stages. Much of this process detail remains a labelled hypothesis because public evidence is uneven. These differences make an IT-centred schema or a fixed professional-office funnel unsafe as a cross-industry default.

### 7.5 Product Implications

**Evidence-backed architecture question:** a shared record can cover core source, identity, role, employer, location, dates, employment type, salary, work arrangement, experience, qualifications, skills, route, and state only if it supports sector-specific extensions, field-level provenance, and `unknown` values. Mandatory, preferred, observed, transformed, candidate-entered, inferred, and missing information must not be collapsed.

**Recommendation for concept evaluation:** use at least one operational/non-PMET scenario and one specialised, regulated, or PMET scenario; test whether users can recognise mandatory constraints, compare work conditions, and distinguish missing from negative information. Do not approve ranking, automated eligibility decisions, or a universal funnel from this comparison. Detailed design remains downstream of source, data, accessibility, and direct-user validation.

## 8. Job-Seeker Profiles

### 8.1 Profile Construction and Status

The profiles are evidence-informed research lenses for Singaporean citizens, not fictional personas, behavioural segments, or demographic predictions. Their public context is labelled `verified_public_fact` or `documented_practice`; goals, frictions, workflow preferences, and possible JobPilot support are explicitly `hypothesis` unless directly documented. No JobPilot user was interviewed or observed ([profile method and catalogue](../../02-structured-studies/stakeholder-profiles/README.md)).

Contexts overlap. A person can be a mature worker, caregiver, career switcher, active seeker, and accessibility-support user at the same time, or none of these. JobPilot must never infer life stage, unemployment, health, disability, family status, income, urgency, willingness to retrain, or capability. It should ask only for information necessary to a user-chosen task and let the user control disclosure.

### 8.2 Profiles by Industry

The [industry profile study](../../02-structured-studies/stakeholder-profiles/job-seekers-by-industry.md) identifies six distinct decision contexts:

- **Financial/business/professional:** distinguish specialised domains, seniority, regulated credentials, substantiated analytical/client evidence, and restructuring uncertainty.
- **Healthcare/education/social services:** make registration, safeguarding, shift, site, language, physical, and sensitive-data boundaries visible.
- **Retail/hospitality/food/customer operations:** prioritise outlet, schedule, weekend, physical, pay-basis, incentive, start-date, commute, and non-portal routes.
- **Transport/logistics/manufacturing/built environment:** expose licences, safety, equipment, site, shift, travel, overtime, and the citizen-versus-non-resident market boundary.
- **Technology/digital:** compare stack, recency, delivery context, domain, portfolio, seniority, work arrangement, and assessment burden without reducing fit to keyword overlap.
- **Public/community/regulated:** preserve agency/function, closing date, explicit citizenship/clearance/professional requirements, stated competencies, and role-specific public process.

These profiles support coverage and design questions. They do not establish which industry has the greatest pain or should be JobPilot's first market.

### 8.3 Profiles by Life Stage and Constraint

| Profile context | Goals | Constraints | Information needs | Trust or accessibility concerns | Unknowns requiring validation |
|---|---|---|---|---|---|
| Fresh graduate | Understand role families, obtain a first substantive role, and translate education, projects, internships, or other evidence truthfully. | Thin work history, unfamiliar titles, experience ambiguity, varied education routes, and possible assessment pressure. | Actual experience requirement, qualification relevance, contract, salary, location, closing date, development path, and assessment. | Do not invent employment, leadership, or metrics; support plain language, mobile/keyboard use, and non-degree routes. | Citizen-only application volume/time; differences across ITE, polytechnic, university, private, and overseas graduates; desired support. |
| Mid-career switcher | Identify adjacent roles, preserve acceptable income/conditions, show transferability, and assess retraining trade-offs. | Title/domain mismatch, opportunity cost, family/work commitments, salary or seniority change, and uncertain employer openness. | Transferable versus mandatory skills, gap, training time/cost/support, salary, demand date, and work arrangement. | Skills similarity is not readiness or hiring probability; support non-linear histories and do not frame switching as deficit. | Employer acceptance by industry; citizen-only salary trade-offs and outcomes; acceptable transition effort. |
| Unemployed job seeker | Re-enter suitable employment, organise active search and support activities, and maintain financial stability. | Urgency, stress, non-response, repeated entry, fragmented activity records, and uncertain status. | Freshness, closing date, eligibility, next action, confirmed status, activity evidence, support services, and honest market context. | Do not exploit urgency, mass-apply, promise re-employment, or infer submission; use plain status, low cognitive load, recovery, and export. | Actual effort/volume, scheme participation, device access, emotional burden, and desired linkage to support evidence. |
| Passive job seeker | Explore selectively, protect privacy, and compare material improvement over current work. | Limited time, confidentiality, stale saved roles, scheduling, and ambiguous advancement. | Scope, salary, progression, flexibility, commute, stability, employer, confidentiality, and timing. | Never expose activity, change public profiles, contact employers, or submit without confirmation; support resumable private workflows. | Passive-search prevalence, acceptable alerts, confidentiality expectations, and actual decision criteria. |
| Return-to-work candidate | Refresh evidence and confidence, explain a break accurately, and find viable schedule/location conditions. | Skill recency, lost networks, career-break framing, time constraints, and uncertain employer openness. | Work location/load, schedule, recent skills evidence, training paths, progression, flexibility, and fair language. | Never infer the reason for a break or request family/health details; allow optional, user-controlled break framing. | Citizen-only outcomes, preferred disclosure, discrimination experience, schedule constraints, and programme effectiveness. |
| Caregiver | Find work compatible with care, commute, schedule, load, predictability, and income needs. | Listings may use `flexible` ambiguously; role-level approval and operating needs remain employer-dependent. | Exact location, shifts, core hours, flexi-place/time/load, predictability, leave, start date, and role-specific flexibility. | Never infer or expose care status; store preferences privately and do not equate a right to request with a guaranteed arrangement. | Vacancy-level FWA accuracy, individual trade-offs, and actual approval practices. |
| Mature worker | Sustain employability, use accumulated experience, update skills, and compare training against time/income cost. | Age-bias risk, long histories, tool/credential recency, training opportunity cost, and health/care commitments that must not be inferred. | Experience relevance, skills recency, work intensity, schedule, accessibility, compensation, and training length/support. | Never infer ability, learning capacity, health, retirement intent, or desired seniority from age; support adjustable display and user control. | Citizen outcomes by age/industry, employer practice, digital confidence, desired support, and age-friendly attributes. |
| Candidate with accessibility needs | Find work aligned to skills and preferences, understand process/workplace accessibility, control disclosure, and access support where chosen. | Missing accessibility information, inaccessible forms/assessments, transport, disclosure risk, and task/workplace mismatch. | Essential job-related tasks, location, stated demands, process accessibility, accommodation contact, schedule, and support. | Never infer disability, diagnosis, capability, or accommodation; minimise sensitive data and provide WCAG-aligned keyboard, assistive-technology, low-cognitive-load, and recovery behaviour. | Individual needs and disclosure choices, employer accommodation outcomes, assessment accessibility, and support-provider integration. |

All goals and likely frictions in this matrix remain hypotheses unless the detailed [life-stage and constraint study](../../02-structured-studies/stakeholder-profiles/job-seekers-by-life-stage-and-constraint.md) labels them as public documented practice.

### 8.4 Segment Hypotheses

The strongest current segment proposition is a **workflow segment**, not a demographic or industry segment: Singaporean citizens across industries who have already identified one or more Singapore role references and choose to distinguish candidate-entered or source-permitted job details from unknowns, compare job-related requirements and conditions, and plan their own preparation, submission, acknowledgement, and follow-up. Candidate-entered details must retain their user-confirmed or unverified status. Evidence strength is **medium** for the existence of the cross-source workflow problem and **low** for user priority, benefit, adoption, and segment selection ([`DEC-001`](../decision-inputs/dec-001-segment-and-problem.md)).

Two evaluation lenses are required to prevent premature narrowing:

- at least one operational/non-PMET context in which location, shift, pay basis, physical conditions, or non-portal channels may be decisive; and
- at least one specialised, regulated, or PMET context in which credentials, domain evidence, assessments, confidentiality, or public/regulated process may be decisive.

The research cannot yet claim that fresh graduates, mid-career switchers, unemployed people, caregivers, mature workers, candidates with accessibility needs, technology workers, or any other named group is the best first market. It also cannot claim that all citizens share the problem, that JobPilot will reduce burden, or that the proposed workflow will improve employment outcomes. Those questions require direct, consented, accessible user research and concept evaluation.

---

# Part III - Job-Seeker Journey

## 9. Finding and Evaluating Jobs

### 9.1 Discovery Channels

The reviewed evidence describes a multi-channel ecosystem rather than one Singapore job-search route. Candidates can browse government and commercial portals, move to employer-owned career sites or applicant-tracking systems, follow institution-specific pages or contact routes, engage licensed employment agencies, attend physical recruitment events, or use public and community support. MyCareersFuture and Careers@Gov provide government-facing discovery surfaces; the employer sample includes DBS and OGP career routes, an MOE-to-Careers@Gov handoff, SingHealth institution branches, and an SIA walk-in event. WSG, e2i, career centres, IHL career offices, coaches, training providers, professional bodies, mentors, and communities form a support layer, but this desk research does not establish their take-up or effectiveness for JobPilot's target population.

Discovery and submission must therefore remain separate concepts. A role found on one surface may ultimately require a different portal, login, employer system, contact route, or physical attendance. The strongest route evidence is documented in the [application and interview map](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md), while the broader support ecosystem is described in the [hiring and career-support stakeholder study](../../02-structured-studies/stakeholder-profiles/hiring-and-career-support-stakeholders.md). These records describe available channels; they do not prove which channels Singaporean citizens prefer or use most.

### 9.2 Search and Comparison Friction

The sampled surfaces show information fragmentation across sources and within documented journeys, which may make comparison more difficult for some candidates. In the [36-surface listing study](../../02-structured-studies/listing-taxonomy/listing-sample-36.md), titles and employer or agency names were always visible, but salary, work arrangement, closing date, schedule, licence, eligibility, and final application-route information were frequently absent or embedded in prose. Recruiter or agency identity can also obscure the end employer. Candidates may need to open multiple pages, distinguish required from preferred criteria, reconcile different labels, and revisit the final channel before deciding whether a role is actionable; the prevalence and perceived burden of this work are not established.

The burden can continue after discovery: redirects can introduce a new login, repeated form entry, document requests, assessments, or an in-person step not visible on the original surface. The evidence supports the existence of this fragmented work, but not its frequency, perceived severity, or average duration across Singaporean citizens. Accordingly, the report treats reduced comparison and coordination effort as a product hypothesis, not a measured outcome. See [FIND-PORTAL-001](../../03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md) and [FIND-APP-ROUTE-001](../../03-findings/application-resume-and-recruiter-workflow/FIND-application-route-fragmentation.md).

### 9.3 Freshness, Duplication, and Availability

Freshness and identity signals vary materially. The sample observed posted or listed time on 25 of 36 surfaces and a closing or expiry signal on 10 of 36; relative ages were common, while published, updated, closing, retrieval, and last-checked times were rarely available together. Two sampled Careers@Gov pages were already closed at retrieval, and most search-card observations could only be recorded as `open/unknown`. A stable individual URL or source ID was captured on 12 of 36 surfaces, partly because the purposive method used public search-card evidence where a direct URL was not exposed.

Repository evidence provides a separate warning about semantic identity: on 19 July 2026, three JobStreet detail probes resolved to the same unrelated driver role across different searches, while Careers@Gov repeated one business-process detail result. A successful process or adapter exit code therefore did not establish that search and detail records referred to the same job. [FIND-PORTAL-003](../../03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md) consequently requires independent controls for canonical identity, redirects, duplicates, query relevance, availability state, and stale or unverified presentation.

### 9.4 Legitimacy and Scam Concerns

Official Singapore evidence makes legitimacy a first-order safety concern. ScamShield and SPF material records 5,575 job-scam cases and at least S$123.5 million in losses in 2025, with patterns including advance-payment offers, messaging-platform recruitment, impersonation of legitimate agencies, fake PDPA documents, requests for full identity data, and Singpass takeover attempts. A genuine agency name or licence number does not prove that the person making contact represents that agency.

JobPilot can preserve the named source, employer or recruiter distinction, verification route, retrieval time, and official warning links. It cannot certify an individual role or contact as safe merely because a listing appears on a known source. The [job-scam and employment-agency evidence note](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-job-scam-and-ea-boundary.md) and [source-legitimacy finding](../../03-findings/privacy-accessibility-and-operations/FIND-source-legitimacy-and-anti-scam.md) also require legal review before the product processes applications, communicates with employers or recruiters, or acts as a placement intermediary.

### 9.5 Product Implications

The evidence supports a source-independent, candidate-controlled comparison and planning concept with the following boundaries:

- where an approved source path exists, preserve raw source facts and distinguish them from normalised fields; otherwise label candidate-entered or transcribed job details as user-confirmed or unverified rather than source-confirmed;
- display `unknown`, `unverified`, `stale`, `closed`, and `redirected` states rather than filling gaps or implying availability;
- compare decision-critical constraints such as licence, schedule, location, salary basis, contract duration, work arrangement, closing date, and true employer before offering general similarity explanations;
- keep discovery source, final application channel, canonical identity, and candidate-confirmed status separate;
- provide outbound navigation only after the source-specific linking permission has been recorded; and
- retain official verification and scam-reporting guidance without presenting a safety guarantee.

These are supported design constraints, not approval for source ingestion, automated matching, or application submission. The governing source recommendation remains in [DEC-002](../decision-inputs/dec-002-source-policy.md).

## 10. Job-Listing Structure

### 10.1 Observation Sample

The [public-surface listing sample](../../02-structured-studies/listing-taxonomy/listing-sample-36.md) records 36 Singapore listing observations retrieved on 21 July 2026: nine each from MyCareersFuture, Careers@Gov, JobStreet, and Indeed. It includes all six provisional industry clusters: financial/business/professional services (7), healthcare/education/social services (5), retail/hospitality/food services/customer operations (4), transport/logistics/manufacturing/built environment (10), technology/digital (5), and public-sector/community-facing/regulated work (5).

The sample deliberately mixes public search cards and direct detail pages to study visible field structure. It is purposive, not random or statistically representative, and no login, submission, access-control bypass, stakeholder interaction, or new scraper run was used. Absence on a captured card is not proof that a field is absent from the portal's detail page. Search-index recency can also differ from the canonical source, so `open/unknown` is not an independent confirmation that a job remained available.

### 10.2 Field-Availability Summary

| Field | Observed frequency | Classification | Candidate significance | Important caveat |
|---|---:|---|---|---|
| Job title | 36/36 | Common | Establishes role identity and apparent level. | Source titles may mix seniority, contract, salary, or recruiter tags; title similarity is not fit. |
| Employer or agency | 36/36 | Common | Supports identity, conflict, duplicate, and legitimacy checks. | The advertised-by organisation may be a recruiter or agency rather than the end employer. |
| Location | 27/36 | Common/variable | Affects commute, accessibility, site, and eligibility decisions. | Values ranged from region or postal address to generic Singapore; sampled public-sector pages often lacked a structured location. |
| Employment type | 31/36 | Common/variable | Distinguishes permanent, fixed-term, contract, temporary, and internship pathways. | Combined labels require multi-value normalisation; duration and benefit implications were often absent. |
| Salary or pay range | 13/36 | Variable | Material to viability, transition, and comparison decisions. | Coverage was complete on sampled MCF cards but uneven elsewhere and absent from the Careers@Gov sample; period and estimate status must be retained. |
| Work arrangement | 5/36 | Rare but decision-critical | Can determine compatibility for caregiving, disability, commute, or work preference. | Remote, hybrid, on-site, flexi-hours, and benefit prose are not interchangeable; frequency was generally unspecified. |
| Closing or expiry signal | 10/36 | Rare but decision-critical | Determines whether preparation and submission remain actionable. | Careers@Gov was comparatively strong; other sources used badges, relative countdowns, or no visible signal. |
| Eligibility, licence, or certification | 1/36 explicit | Rare but decision-critical | Can determine whether the candidate may legally or practically perform the role. | The explicit observation was Singapore Nursing Board registration; absence must remain `unknown`, not be inferred. |
| Mandatory or preferred qualifications | 16/36 for qualifications; fewer than 10/36 explicitly preferred | Variable | Determines hard constraints, evidence gaps, and preparation priorities. | Requirements were often merged in prose, and source modality must not be strengthened during extraction. |

### 10.3 Common Fields

Title and employer or agency were universal on the observed surfaces. Location, employment type, and a responsibility or role-summary signal were also usually present, but their structure and completeness varied. Commonness does not imply reliability: an agency name may obscure the employer, a title may bundle level or contract wording, a location may be regional rather than site-specific, and a search-card snippet is not a complete job description. The [portal field matrix](../matrices/portal-field-matrix.md) therefore preserves each raw value and treats normalisation as a separate, versioned transformation.

### 10.4 Variable Fields

Salary, experience/seniority, responsibilities, qualifications, application route, publication date, and employment type varied by source and sector. Salary can be absent, a range, an estimate, or use different periods and components. Experience can appear in years, a portal taxonomy, the title, or not at all. Responsibilities can be a complete section or a search-card sentence. Mandatory and preferred criteria are often merged. Application can remain on a portal, hand off to an employer system, require an account, or proceed through another channel. Product fields must retain the raw text, source scope, modality, and uncertainty rather than presenting a false cross-source equivalence.

### 10.5 Rare but Decision-Critical Fields

Work arrangement, licence or registration, eligibility, shift pattern, schedule, travel, closing date, contract duration, and the final application channel were among the least consistently visible yet most consequential fields. A single explicit registration requirement can make an otherwise similar role non-actionable; an unspecified shift, site, or contract duration can conflict with caregiving, accessibility, income, or travel constraints. Rare fields should therefore receive higher decision weight and prominent missingness treatment, not be removed from the model because they are sparse. This conclusion is supported by [FIND-PORTAL-001](../../03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md), subject to the sample limitations above.

### 10.6 Provenance and Explicit Unknowns

JobPilot must keep four evidence classes distinct:

1. **Source facts** are the exact visible source values, source owner/brand, URL or posting ID where permitted, retrieval context, and evidence scope (`card`, `snippet`, or `full`). They are not overwritten by a cleaner display value.
2. **Transformed fields** are normalised values derived from source facts. Each needs a transformation version, confidence, and route back to the raw evidence.
3. **Candidate input** consists of user-entered references, notes, preferences, and status confirmations. It must be labelled as candidate-supplied rather than source-confirmed.
4. **Model output** is a draft extraction, summary, or explanation. It cannot establish a personal fact, employer intent, availability, or a missing field.

Published, updated, closing, retrieval, and last-availability-check timestamps must remain separate. A missing value is `unknown`; it must not be filled from a different listing, a market average, or an AI inference. Canonical identity, redirect lineage, duplicate relationships, description scope, availability reason, and attribution belong in the minimum safe record described by the [portal field matrix](../matrices/portal-field-matrix.md).

## 11. Resume Preparation and ATS

### 11.1 Resume Guidance Supported by Evidence

Singapore public guidance supports tailoring a resume to the role by foregrounding genuine relevant skills and experience, separating must-have from nice-to-have criteria, using concise and consistent language, quantifying achievements only where evidence exists, proofreading, and keeping the document current. It also advises against exaggeration, vague unsupported claims, irrelevant personal details, clutter, and awkward keyword repetition. WSG guidance links preparation to the exact role, employer, and submitted application.

These are documented practices, not measured guarantees of recruiter preference or interview success. The [Singapore resume guidance note](../../01-public-evidence/careers-skills-and-resumes/EVID-20260721-singapore-resume-interview-guidance.md) and [resume/ATS catalogue](../../02-structured-studies/resume-and-ats-catalogue/resume-and-ats-practice-catalogue.md) support comparison, clarity, evidence, and review assistance; they do not support invented experience, hidden editing, or an ATS-pass claim.

### 11.2 Acceptable and Unacceptable Resume Content

| Practice or content | Evidence status | Reason | Product handling |
|---|---|---|---|
| Candidate-confirmed skills and experience relevant to the role | Supported | Singapore guidance prioritises relevant evidence. | Compare against explicit role criteria and link every suggestion to candidate-confirmed evidence. |
| Role-relevant wording for genuine evidence | Supported | Relevant terminology can improve clarity when it remains truthful. | Suggest editable wording; show a diff and never insert hidden keywords. |
| Quantified achievements with source evidence and context | Supported | Specific results can be clearer than vague claims. | Ask for the measure, unit, baseline, and candidate confirmation; never invent numbers. |
| Concise, readable, consistent structure | Supported | Public guidance recommends clarity and proofreading. | Offer accessibility-aware checks while preserving candidate control and destination instructions. |
| Complex tables, columns, charts, graphics, or protected PDFs | Context-dependent | Readability and parsing risks exist, but vendor file support and employer configuration vary. | Warn conditionally and test the required destination format; do not claim universal rejection. |
| One file format or template for every employer, industry, and seniority | Unsupported | ATS attachment rules and role artefacts vary. | Preserve a base evidence profile and destination-specific, candidate-approved variants. |
| Universal ATS score, keyword threshold, or selection prediction | Unsupported | No reviewed official source establishes a universal algorithm or pass threshold. | Exclude scores and guarantees; show only evidence alignment and uncertainty. |
| Keyword stuffing, fabricated duties, achievements, credentials, or metrics | Harmful | It conflicts with truthful application guidance and can misrepresent the candidate. | Block fabrication prompts, flag unsupported language, and require candidate review. |
| Default inclusion of NRIC, birth date, religion, marital/family status, disability or health data, or photographs | Harmful as a default | TAFEP and PDPC support collecting job-related, stage-specific information and generally minimising these fields at application stage. | Exclude from the base profile; any later justified collection requires a separate purpose, consent, access, retention, and deletion decision. |

### 11.3 ATS Variability

Official vendor documentation describes an ATS as a configurable recruitment workflow, not one observable algorithm. Resume parsing can require configuration, field mapping, supported languages and formats, a third-party parser, and employer-specific application flows. SAP documents that parsing is not always fully accurate; Oracle and SAP both show that attachment and candidate-profile behaviour can vary. Employers may also configure screening, communication, interviews, offers, reporting, and retention differently.

The evidence is global vendor documentation and does not identify which settings individual Singapore employers use. JobPilot must therefore treat extracted fields as reviewable, preserve the source text, follow the destination's instructions, and avoid inferring selection behaviour from a vendor name. See the [ATS vendor evidence](../../02-structured-studies/resume-and-ats-catalogue/EVID-20260721-ats-vendor-documentation.md).

### 11.4 ATS Myths and Unsupported Claims

The reviewed evidence does not support the following claims:

- one universal ATS score predicts whether a resume will pass;
- every ATS rejects tables, columns, graphics, or PDF files;
- a fixed keyword density or repeated terminology guarantees selection;
- the ATS is always the final hiring decision-maker;
- every recruiter reads each resume for a fixed number of seconds; or
- one resume format works across every employer, industry, application route, and seniority.

These claims must not appear in requirements, UI copy, evaluation targets, or marketing. [FIND-RESUME-ATS-001](../../03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md) records the corresponding evidence boundary.

### 11.5 Product Implications

A defensible workflow would start from a candidate-confirmed evidence base, parse the role into explicit must-have, preferred, responsibility, and context fields, and show the evidence or uncertainty for each comparison. Any wording or ordering suggestion must be editable, traceable, displayed as a diff, checked for truthfulness and unnecessary personal data, and deliberately approved before export. The submitted version and destination instructions should remain attached to the application record.

Resume ingestion, automatic rewriting, provider processing, and export are not approved by this finding. Hidden changes, fabricated metrics, automated submission, hiring-likelihood prediction, and guaranteed ATS outcomes remain out of scope. The current research recommendation is to explore a resume-free comparison workflow first and defer resume processing until privacy, AI, accessibility, quality, and direct-user validation gates are satisfied.

## 12. Application Processes

### 12.1 Application Channels

The evidence shows that a candidate can submit through a portal, be redirected to an employer or agency ATS, follow an institution-specific careers page or contact address, or attend a physical walk-in process. Careers@Gov explicitly documents redirection to another relevant portal and a separate login. SingHealth branches to multiple institution routes; SIA's reviewed cabin-crew exercise centres on a walk-in interview with advance online application encouraged; DBS, OGP, and MOE use employer- or agency-specific channels and selection flows. Recruiters and licensed employment agencies can add a multi-party route, but this study did not observe their private workflows.

Email/contact, informal, SME, and high-volume frontline routes remain under-researched, as do retail, food service, hospitality beyond aviation, logistics, manufacturing, built environment, and social services. The route model should therefore allow these channels without claiming prevalence. Evidence and limits are consolidated in the [application and interview map](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md).

### 12.2 Candidate-Visible Stages

A common analytical spine is `discover -> verify -> prepare -> submit -> acknowledge -> screen -> assess/interview -> check -> decide -> onboard`, but every stage after discovery is optional, repeatable, and potentially reordered. Employer pages describe different combinations of recruiter contact, phone/video screening, take-home work, coding, cases, assessment centres, interviews, checks, medical review, workplace experience, and offer. MOE notes that some selection stages can overlap; multiple interview or assessment rounds can occur.

For candidate-facing tracking, the evidence supports the flexible families `Interested`, `Preparing`, `Submitted`, `Screening`, `Assessment`, `Interview`, `Checks`, and `Decision`, each with role-specific sub-statuses. It does not support one fixed Singapore funnel, automatic inference of employer-internal progress, or a standard number of rounds.

### 12.3 Artefacts, Assessments, and Handoffs

An application record may need the original role reference, final channel, employer or agency identity, closing date, login/redirect state, completed form fields, submitted resume version, qualification documents, work samples, assessment instructions, interview logistics, and stage-specific identity, medical, licence, or background-check material. The reviewed public-service guidance says resumes and qualifications are not always required initially and may be requested later. SIA's event required role-specific original and copied documents; OGP, DBS, and MOE add different work samples, tests, cases, or checks.

The product must not interpret leaving a discovery portal, opening an application page, uploading a draft, or completing one external step as completion of the overall handoff. It should preserve what the candidate knows, what the destination requested, and what remains unknown without storing portal credentials or stage-specific sensitive documents by default.

### 12.4 Application Acknowledgement and Status

Status must follow observable evidence:

- **Submitted** requires deliberate candidate confirmation or a verified destination receipt tied to the role and channel.
- **Acknowledged** requires a portal, ATS, employer, recruiter, or agency receipt; it is not inferred from submission alone.
- **Progressing** requires an explicit invitation, assessment, interview, check, or status communication.
- **Rejected** requires an explicit disposition from the employer or authorised intermediary.
- **Withdrawn** requires the candidate's action or confirmation.
- **Unknown** remains valid when the destination provides no update; silence is not automatically rejection.

Careers@Gov's general four-to-six-week shortlist-notification guidance can inform an application-specific reminder only when that route applies; it is not a guarantee or a universal status rule. See the [public-service routing evidence](../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-public-service-application-routing.md).

### 12.5 Candidate Control Boundary

The candidate must deliberately approve any resume or form change, disclosure of personal or stage-specific sensitive data, external message, account creation, submission, withdrawal, offer decision, or application-status change. Opening a link, selecting `Track`, generating a draft, or receiving a model prediction cannot set `Applied`. A verified receipt may establish that a destination accepted a submission, but it does not authorise later actions or reveal internal hiring state.

Automated apply, credential storage, answers to screening questions, recruiter communication, and placement activity remain unapproved. They also require source/provider permission, privacy and security design, accessibility and reliability review, and legal review of the employment-agency boundary. This boundary is stated in [FIND-APP-ROUTE-001](../../03-findings/application-resume-and-recruiter-workflow/FIND-application-route-fragmentation.md).

## 13. Interview Processes

### 13.1 Cross-Industry Patterns

The cross-source pattern is variation around job-related evaluation, not a universal interview sequence. TAFEP guidance supports consistently applied criteria, competency-focused questions, relevant assessments, documented evaluation, and fair treatment. Selected employer pages then show screening, scenario questions, coding, cases, roleplay, panel interviews, assessment centres, proficiency tests, medical review, and workplace experience according to the role or programme.

Confidence is medium-high for the declared processes reviewed, but public detail is richer for structured graduate, professional, technology, finance, education, and public-sector recruitment. Healthcare support, retail, food service, hospitality, logistics, manufacturing, built environment, social services, shift-work, SMEs, and frontline hiring remain under-covered. [FIND-INTERVIEW-001](../../03-findings/interview-processes/FIND-interview-stage-variation.md) must therefore not be generalised into a national interview template.

### 13.2 Screening and Structured Interviews

Screening can include CV review, recruiter or talent-advisor contact, phone/video screening, or an initial role-specific task. TAFEP recommends that employers define what each round assesses and use job-related, consistently applied criteria. DBS describes scenario-based interviewing and possible advisor or assessment stages; OGP publishes role-specific CV, phone, resume-deep-dive, and hiring-manager stages; WSG advises candidates to research the employer and role, review their submitted material, prepare evidence-based responses, and plan interview logistics.

These sources support preparation around named competencies and candidate evidence. They do not reveal internal weights, shortlist thresholds, exact questions, interviewer behaviour, or selection probability.

### 13.3 Technical, Professional, Operational, and Role-Specific Assessments

Assessment form follows role and programme. OGP technology roles can use take-home work, coding, technical interviews, case studies, and resume deep dives. DBS can use a challenge, assessment, case study, assessment centre, or panel interview, with the combination differing between general hiring and its management-associate programme. MOE Kindergarten can add video assessment, language or entrance testing, medical review, and a five-day workplace experience. SIA's reviewed cabin-crew route begins with a physical walk-in interview and role-specific documents.

The evidence does not establish equivalent practices for every employer in those industries, nor a common difficulty, duration, scoring model, or preparation method. Each stage must be recorded using the employer's own instructions, format, deadline, location, requested artefacts, and stated purpose.

### 13.4 Public-Sector and Regulated Contexts

Careers@Gov can aggregate a role while the application and later assessment remain agency-specific. Its public guidance gives a general shortlist-notification window after closing, but attachments and stages can differ. OGP publishes detailed technology-role sequences; MOE education routes can involve proficiency, medical, and workplace stages; selected Careers@Gov listings mention assessments or certifications. In financial services, DBS identifies pre-employment checks. These examples demonstrate why regulated, security-sensitive, professional, and public-facing roles may introduce evidence or checks later in the journey.

The research does not establish every agency's process, the legal necessity of each document, how checks are weighted, or whether citizenship/security requirements apply when a captured listing is silent. JobPilot must preserve agency and role-specific instructions, collect no sensitive evidence merely because a sector is regulated, and keep all unstated requirements `unknown`.

### 13.5 Product Implications

Preparation should be tied to the exact role, employer, and stage. A useful record can include stage type, participants, date/time, format, location or link, source instructions, documents, named competencies, candidate evidence examples, questions, accessibility needs, follow-up, and outcome. Techniques such as Context-Action-Result can be offered as optional scaffolds, not as predictions of what will be asked or how answers will be scored.

JobPilot must not claim a universal interview count, duration, question bank, assessment format, scoring model, or success probability. It must not infer advancement, request sensitive information without a stage-specific purpose, or describe a medical/document request as proof of appointment. Direct sector-specific guidance remains a later research and evaluation task. The supporting evidence is in the [Singapore interview and assessment note](../../01-public-evidence/interview-processes/EVID-20260721-singapore-interview-assessments.md).

## 14. Time, Effort, and Uncertainty

### 14.1 Manual Comparison Effort

The listing and application studies document a multi-step task: candidates may need to inspect incomplete fields, open deeper pages, distinguish criteria, verify identity and deadline, compare constraints, and find the final channel. This supports the existence of repeated comparison and coordination work. It does not establish a representative Singapore average in minutes, the number of sources checked, abandonment, or the effort by industry, life stage, or accessibility need.

The [time and effort ledger](../../02-structured-studies/time-and-effort-claim-ledger/time-and-effort-claim-ledger.md) found no robust Singapore duration for role research or cross-source comparison. Product scope may therefore target clearer task completion, but cannot claim to save a fixed number of hours or make job search a stated number of times faster.

### 14.2 Resume-Tailoring Effort

WSG and SkillsFuture describe role analysis, must-have versus nice-to-have review, relevant evidence selection, rewriting, proofing, and interview preparation. These sources establish that tailoring is a multi-step documented practice, not how long it takes or whether it improves interview rates. No robust Singapore measurement was found for manual tailoring time, variation by document or sector, AI-assisted time, correction time, or acceptable review burden.

Any proposition that JobPilot reduces tailoring effort remains a hypothesis to test with synthetic or consented tasks. Evaluation should separately measure reading, evidence retrieval, drafting, correction, destination-format checking, approval, and export so that faster generation is not mistaken for lower total effort.

### 14.3 Application and Tracking Effort

Public evidence confirms that some routes redirect to another portal, require a separate login, vary attachment timing, or add assessments and in-person steps. This creates the possibility of repeated field entry, artefact management, deadline tracking, and follow-up across systems. Careers@Gov says applicants are generally told whether they are shortlisted within four to six weeks after a posting closes, while OGP publishes organisation-specific multi-week process ranges. These are employer elapsed-time signals, not candidate active-effort measurements or guarantees.

No Singapore measure was found for form-completion time, re-entry, follow-up burden, tracker maintenance, or the effect of missing status. Candidate-controlled reminders and evidence of submission are supportable concepts; claims about reducing application time or increasing completed applications are not.

### 14.4 AI Review and Correction Burden

Singapore public products and guidance document AI use for recommendation, resume optimisation, drafting, comparison, and interview preparation. A 2025 Singapore online commercial poll of 308 employers and professionals reported that 59% of its job-seeker respondents used AI or automation frequently or occasionally. The published subgroup size, recruitment method, and subgroup split were unclear, the sample was not citizen-specific, and the poll did not measure task composition, error, correction, quality, or outcome. No methodologically transparent Singapore study was found that compares manual and AI-assisted completion time after factual review, omission repair, formatting, and candidate approval.

AI could make an initial draft faster while increasing verification or correction work. Net time saved, trust, accessibility, factual support, and outcome effectiveness therefore remain unproven. The product must measure total task time, unsupported or omitted claims, correction effort, citation completeness, and successful candidate-controlled completion before making a benefit claim. See [FIND-AI-002](../../03-findings/ai-time-effort-and-trust/FIND-ai-effectiveness-remains-unproven.md).

### 14.5 Claim Ledger

| Claim | Evidence status | Permitted wording | Prohibited wording | Follow-up measurement |
|---|---|---|---|---|
| Candidates encounter incomplete fields and fragmented application routes. | Supported as a cross-source pattern | “The reviewed listing surfaces and employer routes contain missing fields and handoffs.” | “Every Singapore candidate has the same problem” or a prevalence/severity percentage. | Representative/direct-user study by industry, channel, life stage, and accessibility path. |
| Resume tailoring is a multi-step recommended practice. | Supported as documented practice; benefit unresolved | “Singapore guidance recommends role-relevant, truthful tailoring and review.” | “Tailoring takes X minutes” or “guarantees an interview.” | Manual task-time, quality, and outcome study with defined scenarios. |
| Portal redirects and variable attachments can create repeated work. | Partially supported | “Selected routes require a separate portal/login or application-specific documents.” | “All portals require duplicate entry” or a fixed re-entry burden. | Destination-form telemetry or moderated task study across route types. |
| Careers@Gov generally communicates shortlisting within four to six weeks after closing. | Supported for the documented route | “Use the stated Careers@Gov guidance as an application-specific reminder.” | “All Singapore employers respond in four to six weeks.” | Verify current listing/agency guidance and record actual candidate receipts separately. |
| A Singapore application has a defensible average duration. | Unsupported | “No robust Singapore average was found in this research.” | “The average application takes 19, 30, or 90 minutes.” | Representative timed study with task and channel definitions. |
| AI reduces net application effort or improves hiring outcomes. | Unresolved | “AI assistance is a plausible use case whose benefit must be evaluated.” | “Save X hours,” “apply Y times faster,” “pass ATS,” or improve interview/offer odds. | Compare end-to-end task time, errors, omissions, corrections, accessibility, trust, and later outcomes. |

---

# Part IV - Employment Ecosystem and Stakeholders

## 15. Stakeholder Landscape

### 15.1 Ecosystem Overview

The ecosystem centres on a candidate making a personal employment decision, but the information and controls needed for that decision are distributed. Employers and hiring managers define roles and decide whom to progress; recruiters and platforms operationalise the process; source owners expose or route vacancies; support organisations help candidates interpret choices; and government, privacy, fairness, security, accessibility, quality, and operations stakeholders constrain how data and automation may be used. Depending on the exact data flow and contract, AI and ATS providers may act as data intermediaries or processors, or only as workflow vendors; their role requires legal and privacy review, and they are not authorities on a candidate's facts or employment prospects.

```mermaid
flowchart LR
    SO["Source owners and job portals"] -->|"role facts, provenance, handoff"| JS["Job seeker"]
    ER["Employers, hiring managers, and recruiters"] -->|"requirements, stages, decisions"| JS
    JS -->|"candidate-controlled references, evidence, and decisions"| JP["JobPilot concept"]
    JP -->|"comparison, unknowns, planning; no autonomous action"| JS
    CS["Coaches, career offices, training providers, mentors, and communities"] <-->|"guidance and support"| JS
    ATS["ATS and recruitment platforms"] <-->|"authorised external application route"| ER
    GOV["Government, regulators, privacy, security, accessibility, QA, and operations"] -.->|"rules, review, safeguards, and stop conditions"| JP
    GOV -.->|"employment, data, and platform obligations"| ER
    AI["AI and tooling providers"] -.->|"optional bounded processing; not approved"| JP
```

This is a research lens, not an approved product architecture or data flow. The underlying profiles are in the [hiring/support stakeholder study](../../02-structured-studies/stakeholder-profiles/hiring-and-career-support-stakeholders.md) and [platform/governance stakeholder study](../../02-structured-studies/stakeholder-profiles/platform-ai-and-governance-stakeholders.md).

### 15.2 Stakeholder Comparison

| Stakeholder group | Goals | Responsibilities | Constraints | Influence on JobPilot | Risks or conflicts | Evidence gaps |
|---|---|---|---|---|---|---|
| Job seekers | Find viable work, compare trade-offs, preserve privacy, and control applications. | Supply and verify their own evidence; choose, submit, disclose, track, and decide. | Incomplete listings, fragmented routes, time/financial pressure, varied life-stage and accessibility needs. | Primary proposed user; their comprehension, correction, and control should define success. | Overconfidence, fabricated evidence, forced disclosure, inaccessible flows, mass application, or loss of control. | Direct citizen needs, severity, priorities, willingness to use, and acceptable review burden are unvalidated. |
| Recruiters and talent-acquisition teams | Fill roles efficiently and fairly with reliable candidate evidence. | Advertise, screen, coordinate stages, communicate, protect data, and apply job-related criteria. | Hiring-manager alignment, volume, ATS configuration, policy, candidate experience, and source rules. | Shape role information, application routes, statuses, and review expectations. | Throughput can conflict with transparency; JobPilot must not infer recruiter intent or scores. | Private weights, workload, response practice, correction needs, and trust in JobPilot outputs are unknown. |
| Employers and hiring managers | Define and fill roles, assess capability, onboard, and meet operational needs. | State defensible requirements and work conditions; make fair, accountable decisions. | Skills gaps, business needs, regulated requirements, resource differences, and privacy/fairness duties. | Control the vacancy, assessment, employment decision, and much of field completeness. | Over-specific criteria, missing conditions, or use of protected traits can harm candidates; employer-facing ranking is unapproved. | SME/frontline practice, actual listing quality, role weights, and employer demand for JobPilot are unvalidated. |
| Career coaches and employment-support bodies | Help people clarify goals, navigate options, and access appropriate support. | Provide person-centred guidance, matching, workshops, referrals, and specialist escalation. | Service eligibility/capacity, private judgement, sensitive context, and varied non-PMET or accessibility needs. | Can inform support handoffs and exportable candidate-owned records. | Product could overclaim to replace coaching, diagnose readiness, or expose sensitive notes. | Session workflow, service outcomes, preferred exports, and integration appetite are unknown. |
| Training providers, career offices, mentors, and communities | Build skills, explain pathways, and support transitions or early careers. | State learning outcomes, eligibility, cost/time, credentials, advice, and relationship boundaries accurately. | Changing programmes, mixed taxonomies, commercial or membership interests, and uneven evidence quality. | May supply contextual guidance or later referral options, not current hiring authority. | Paid-course bias, implied endorsement, inflated placement claims, or sharing candidate data without consent. | Take-up, effectiveness, workflow, conflicts, and usefulness of JobPilot outputs are unvalidated. |
| Job portals, API providers, and source owners | Publish/distribute jobs, route candidates, protect services, and maintain commercial/government objectives. | Define authorised access, attribution, freshness, identity, retention, deletion, rate, and handoff rules. | Terms, access controls, partner models, schema change, outages, duplicate/expiry handling, and source-owner rights. | Determine whether discovery, content display, linking, or handoff can be used at all. | Public visibility or a working adapter can be mistaken for permission; stale or misidentified listings create harm. | No automated live source is approved; partner routes, source-specific linking, and some Singapore coverage remain unresolved. |
| ATS and recruitment-platform providers | Operate configurable application, screening, scheduling, communication, and reporting workflows. | Secure candidate data, map fields, integrate reliably, expose accurate state, and support customer configuration. | Employer-specific forms/stages, parser variability, access contracts, privacy, security, and accessibility. | Shape destination requirements, re-entry, artefacts, receipts, and possible future integration. | A universal parser/score myth, unauthorised submission, credential handling, or incorrect status inference. | Employer configurations, Singapore deployment, integration eligibility, and candidate-facing accessibility are unknown. |
| AI providers and AI-tooling vendors | Deliver model capabilities and services under changing technical and commercial conditions. | Declare retention/training/region controls; manage models, safety, availability, cost, and incidents. | Factuality, bias, prompt injection, privacy, model/version change, rate limits, and cross-border processing. | Could support bounded extraction or drafting only after approval and evaluation. | Fabrication, omission, automation bias, sensitive-data leakage, hidden changes, and unproven benefit. | No provider/use case is approved; Singapore effectiveness, correction burden, and acceptable trust cues are unmeasured. |
| Government and regulators | Support employment, fair hiring, public services, data protection, safety, and labour-market governance. | Set policy, guidance, licences, public programmes, enforcement, and official data conditions. | Multiple mandates, evolving rules, agency-specific processes, and legal interpretation boundaries. | Define source, employment-agency, personal-data, fairness, and public-sector constraints. | Product may misstate guidance as approval or cross into regulated placement activity. | Legal applicability to the final service, agency partnerships, and current approvals require formal review. |
| Privacy, security, accessibility, QA, and operations | Keep the service lawful, safe, inclusive, testable, observable, and recoverable. | Review data purpose/retention, access, threats, accessibility, source/model quality, releases, incidents, support, and degradation. | Need clear architecture, owners, synthetic/minimised test data, telemetry boundaries, and stop mechanisms. | Hold release gates and define evidence needed for safe operation. | Late review can lock in inaccessible, privacy-invasive, stale, or unsafe workflows; logging can expose candidate data. | Owners, service levels, threat model, task tests, incident process, and production controls are not yet approved. |

### 15.3 Stakeholder Tensions and Dependencies

The ecosystem contains tensions that design alone cannot eliminate:

- candidate convenience and broad comparison depend on source-owner permission, attribution, freshness, and retention constraints;
- recruiter throughput and employer process flexibility can conflict with a candidate's need for complete fields, transparent status, accessible stages, and time to review;
- personalised coaching or matching can require context that should not become inferred, excessive, or repurposed personal data;
- faster AI drafting can increase factual verification, correction, privacy, and automation-bias risk;
- a shared cross-industry record must remain extensible for licence, shift, physical, security, workplace, and professional requirements without assuming them; and
- support providers may offer valuable paths while also introducing referral, commercial, eligibility, or endorsement conflicts.

JobPilot cannot unilaterally create source permission, confirm recruiter identity, compel employers to expose fields or statuses, determine an application outcome, make an external assessment accessible, or resolve the legal boundary of placement activity. Accountable product and governance owners must approve scope; source owners approve source-specific use and linking; candidates control their facts and actions; employers retain hiring decisions; and privacy, security, accessibility, legal, quality, and operations reviewers hold their respective release gates. All stakeholder benefits in the profile studies remain hypotheses until direct validation.

## 16. Job Portals, APIs, and Data Sources

### 16.1 Source Landscape

The research distinguishes source type from intended use. Human-facing government, commercial, and employer websites can support public desk research, but public visibility does not grant product ingestion, caching, reproduction, automated linking, or redistribution rights. Candidate-search APIs may return individual postings; employer/ATS partner APIs may instead post jobs, accept applications, or export application data; analytics APIs and openly licensed government datasets provide aggregate market context; and publisher APIs can manage only pages owned by the caller. Candidate-entered references and synthetic fixtures form separate source-independent paths.

The [candidate API and feed scan](../../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md) found no free, open, ongoing production API confirmed for candidate-side search of legitimate Singapore job postings. The [portal access and terms review](../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md) also shows that repository adapters and third-party scrapers are technical mechanisms, not permissions.

### 16.2 Access, Terms, and Permission

As reviewed on 21 July 2026, MyCareersFuture and Careers@Gov permit public human browsing, but their terms restrict reproduction and other reuse and require permission for relevant linking or framing. No public candidate-side listing-search API was found for either source. JobStreet, Indeed, and LinkedIn restrict automated website access or scraping; their legitimate interfaces are primarily partner-gated posting, apply, lifecycle, or employer/ATS routes rather than open marketplace search.

Adzuna documents a job-search API and default quota, but organisational use is limited to a 14-day validation period unless consent or licensing is obtained, and Singapore inventory remains unverified. Jooble documents keyword/location search, but production cost, rate limits, retention, attribution, source-owner rights, and Singapore quality require written clarification. data.gov.sg MOM datasets are available under the Singapore Open Data Licence for attributed aggregate analysis, not individual jobs. The Google Indexing API allows verified site owners to notify Google about their own pages; it is not a Google Jobs retrieval API.

Permission is use-specific. A public page, free tier, API key, successful script, adapter benchmark, or vendor claim does not establish production rights. Direct outbound linking also requires a recorded source-specific `linking_permitted` determination. The controlling definitions are in the [source policy](../../../00-governance/source-policy.md); current classifications remain recommendations in [DEC-002](../decision-inputs/dec-002-source-policy.md), not approvals or legal advice.

### 16.3 Source Classification

Every classification below is a **research proposal pending governance approval for the named use**. Even `Proposed approved_launch` is not permission to build or release the path.

| Source or path | Intended use | Proposed classification | Permission status | Singapore relevance | Follow-up required |
|---|---|---|---|---|---|
| Candidate-entered reference fields, source reference text, and personal notes | Personal tracking | Proposed `approved_launch` | User-directed input; candidate-data/retention approval and source-specific linking decision remain pending. | Directly relevant to any candidate-chosen Singapore role. | Approve minimum fields, retention/deletion, user controls, and `linking_permitted` per source. |
| Synthetic listings and fixtures | Design, test, demo, and evaluation | Proposed `approved_launch` | No portal-content rights dependency; governance approval and clear synthetic labelling remain required. | Can represent diverse Singapore scenarios without claiming live availability. | Approve fixture provenance, diversity, labelling, and separation from live data. |
| [data.gov.sg MOM vacancy datasets](../../02-structured-studies/source-viability-cards/SRC-DATAGOV-MOM.md) | Aggregate labour-market context | `market_analysis_only` | Singapore Open Data Licence and attribution apply; final implementation review pending. | High for Singapore aggregate context; no individual listings. | Confirm dataset/version, citation, update schedule, and API-limit handling. |
| [MyCareersFuture website](../../02-structured-studies/source-viability-cards/SRC-MCF.md) | Manual research | `research_only` | Public browsing; no automated product reuse or linking approval established. | High for Singapore-facing vacancies. | Obtain written terms for outbound linking, retained reference fields, or partner/feed access. |
| MyCareersFuture live ingestion | Automated job discovery | `unavailable` | No authorised product search/feed path confirmed. | Potentially high, but rights and interface unresolved. | Block production adapter; engage SWDA/source owner under project authority. |
| [Careers@Gov website](../../02-structured-studies/source-viability-cards/SRC-CAREERSGOV.md) | Manual public-service research | `research_only` | Public browsing; reproduction and relevant linking require permission. | High for Singapore Public Service. | Obtain written linking and partner/feed terms. |
| Careers@Gov live ingestion | Automated public-sector discovery | `unavailable` | No public feed found; permission required. | High for public-sector roles. | Block production adapter; engage PSD/source owner under project authority. |
| [JobStreet website automation](../../02-structured-studies/source-viability-cards/SRC-JOBSTREET-SEEK.md) | Automated discovery | `scraper_prohibited` | Reviewed terms prohibit automated access/search/collection except through supplied interfaces. | High market relevance; assessed access path is not permitted. | Exclude browser/scraper ingestion; reassess only through an authorised source-owner route. |
| SEEK API / JobStreet | Posting, apply, or hirer integration | `partner_gated` | Integration request, approval, contract, and credentials required; no open candidate search found. | Singapore is served under JobStreet; exact eligible use is partner-specific. | Assess partnership eligibility and whether an authorised discovery use exists. |
| [Indeed Singapore website automation](../../02-structured-studies/source-viability-cards/SRC-INDEED.md) | Automated discovery | `scraper_prohibited` | Terms prohibit bots, scrapers, agentic access, mining, or extraction without express permission. | High potential listing relevance; assessed path is not permitted. | Disable production routing; use only an authorised source-owner path. |
| Indeed Job Sync | Employer/ATS posting lifecycle | `partner_gated` | Partner agreement and documented-purpose restrictions apply. | Singapore availability is partnership-specific; not a search feed. | Do not represent as discovery; assess only for a future employer-side scope. |
| Indeed Hiring Lab API | Aggregate labour-market analysis | `market_analysis_only` | Public/private API terms and attribution apply. | Singapore country coverage was not confirmed. | Query country coverage and confirm attribution before use. |
| [LinkedIn website automation](../../02-structured-studies/source-viability-cards/SRC-LINKEDIN.md) | Automated discovery | `scraper_prohibited` | LinkedIn prohibits crawlers, bots, scraping, and automated website activity. | Platform operates in Singapore; assessed path is not permitted. | Exclude automated ingestion. |
| LinkedIn Talent APIs | Posting, apply, and status workflow | `partner_gated` | Talent Solutions partner approval, OAuth, agreement, and certification required. | Partner/customer-specific; no open arbitrary search path found. | Consider only in a separately approved partner scope. |
| [Adzuna Ads API](../../02-structured-studies/source-viability-cards/SRC-ADZUNA.md) | Candidate-side job-search evaluation | `experimental` | Documented API and quota; 14-day organisational validation and later consent/licence gate. | Singapore inventory, provenance, and quality unverified. | Run only an approved low-volume study, honour deletion/attribution, then obtain production terms. |
| [Jooble REST API](../../02-structured-studies/source-viability-cards/SRC-JOOBLE.md) | Candidate-side job-search evaluation | `experimental` | Key available by request, but price, limits, retention, attribution, rights, and provenance are unclear. | Singapore site exists; coverage and quality unverified. | Obtain written answers before requesting a key or probing. |
| [Google Indexing API](../../02-structured-studies/source-viability-cards/SRC-GOOGLE-INDEXING.md) | Notify Google about JobPilot- or employer-owned job pages | `research_only` | Caller must own/verify the URL; not a retrieval interface. | Global publishing utility, not Singapore discovery. | Exclude from discovery architecture; revisit only if JobPilot owns job pages. |
| Third-party scraper targeting a source that prohibits the intended automation | Automated discovery | `scraper_prohibited` | Vendor access does not confer source-owner permission. | Vendor-dependent and not sufficient for legitimate Singapore sourcing. | Exclude; classify every other vendor/source/use combination separately before procurement. |

### 16.4 Free, Paid, and Partner-Gated Options

“Free” describes price or access friction, not permitted use. MyCareersFuture and Careers@Gov allow free browsing but do not thereby permit product ingestion, reproduction, or linking. data.gov.sg provides legitimately licensed aggregate data, but no individual jobs. Google Indexing API calls are free within quota but publish owned URLs rather than retrieve listings. Adzuna offers default quotas for a constrained evaluation, not established ongoing organisational production rights. A Jooble key can be requested, but public material leaves production price, limits, rights, and retention unresolved.

SEEK/JobStreet, Indeed, and LinkedIn expose legitimate integration routes through onboarding, agreements, credentials, and partner-specific use cases; these are not substitutes for an open candidate-search API. Paid third-party scraper access is likewise not permission from the underlying source owner. Commercial terms, technical access, source permission, field rights, attribution, retention, Singapore coverage, and intended use must be evaluated separately.

### 16.5 Attribution, Retention, Freshness, and Identity

Any future source proposed for `approved_launch` needs a source-owner-approved contract that records:

- the exact authorised access method, intended use, Singapore coverage, commercial terms, authentication, credential owner, quota, and rate limits;
- source owner and brand, canonical job ID and URL, advertiser versus employer identity, redirect lineage, and duplicate rules;
- fields allowed to be retrieved, displayed, transformed, cached, retained, exported, or used for model processing, plus deletion and termination obligations;
- required attribution, branding, user disclosure, and whether direct linking is permitted;
- distinct source-published, updated, closing, retrieval, and last-availability-check timestamps;
- relevance, field-mapping, freshness, expiry, closure, scam/identity, and semantic search-to-detail tests;
- schema/version monitoring, support and incident contacts, revocation triggers, quota alerts, and user-visible degraded behaviour; and
- an immediate suspension path when permission, contract, access, attribution, quality, identity, or freshness can no longer be satisfied.

Raw source evidence must remain distinct from normalised or generated values. On failure, JobPilot must stop ingestion, mark affected references stale or unavailable with the last check, stop refreshing match claims, preserve candidate-owned notes and tracking, and offer navigation only where linking remains permitted. It must never silently switch to a scraper, hidden endpoint, or substitute source.

### 16.6 Source Recommendation

The research recommendation is **`NARROW / RESEARCH-MORE` for automated live discovery**: no automated third-party live-listing source is approved for launch. For an initial human-controlled scope, governance may consider candidate-entered reference fields and notes, synthetic fixtures, and attributed open aggregate market data. A candidate-entered URL should be stored as reference text and rendered as a clickable outbound link only after the relevant source-specific linking determination is recorded.

The next source work is controlled evaluation and owner engagement: a low-volume Adzuna study within its stated validation terms; written Jooble clarification before any probe; MyCareersFuture and Careers@Gov outreach about partner feeds and linking; and a SEEK partnership assessment. External outreach requires project authority. Existing repository adapters must remain excluded from production routing until the exact source path is reclassified `approved_launch` after permission, identity, freshness, retention, attribution, semantic-quality, security, accessibility, operational, and degradation review. This recommendation is a decision input only; approval belongs to the [DEC-002 governance gate](../decision-inputs/dec-002-source-policy.md).

---

# Part V - Technology, AI, and Governance

## 17. Existing JobPilot Technical Assets

### 17.1 Repository Capability Inventory

The repository contains a broad but experimental technical surface. The single-file [`jobpilot.html`](../../../../prototypes/legacy-single-file/jobpilot.html) demonstrates interface, tracking, browser storage, portal-call, and Anthropic-assisted interaction ideas. It is forensic product evidence only: it asks the user for a provider key, enables browser-side Anthropic access, attempts direct portal calls, and has no trusted backend or durable product data model.

The direct [`job-portals/`](../../../../job-portals/) inventory contains **33 portal folders**, excluding `shared`; every folder has `jobsearch.py`, `jobdetails.py`, `flow.md`, `status.md`, and `performance_report.json`. All 33 search entrypoints use the shared `SearchOutput` dataclass and all 33 detail entrypoints use `DetailOutput`. The bundle runner discovers the full set and can enumerate query bundles without making network requests. The common shape and adapter code are useful inputs to contract and fixture design, but they are not themselves an approved or stable external interface.

Test and fixture assets are narrow: the repository contains **one Python test file**, with **31 passing helper/schema tests**, and **six HTML fixtures across four portal folders**. The test file does not consume those fixtures. The canonical counts, inspection method, limitations, and proposed evaluation gates are recorded in [`STUDY-TECH-002`](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md); concrete semantic counterexamples are in [`EVID-TECH-001`](../../02-structured-studies/data-provenance-quality-and-safety/repository-adapter-quality-observation.md).

### 17.2 Adapter and Historical Benchmark Evidence

| Measure | Observed result | What it proves | What it does not prove |
|---|---:|---|---|
| Adapter count | 33 | The current runner discovers 33 folders with search and detail entrypoints. | Permission, maintainability, semantic correctness, current availability, or representative coverage. |
| Historical performance reports | 33 | Every adapter folder has a committed report generated on 19 July 2026. | Current reproducibility: no checked-in generator was found for the reports' exact format. |
| Search attempts | 99 | The historical reports exercised three query bundles against each of 33 adapters. | A representative Singapore or cross-industry benchmark; the bundles cover technology, data/AI, and finance/risk only. |
| Search passes | 63 | Sixty-three runs exited successfully with a non-empty result list under the report's test definition. | Relevance, factual accuracy, source permission, freshness, completeness, or launch reliability. |
| Search failures or no-result outcomes | 27 failures; 9 no-result outcomes | Failure and empty-result conditions were observable in the recorded run. | A stable error taxonomy, recovery behaviour, or current source health. |
| Detail passes | 63 of 63 attempted; 36 not run after unsuccessful searches | Attempted detail commands exited successfully and emitted named fields. | That fields were non-null, belonged to the selected search result, or were semantically correct. |
| Automated tests | 31 passed in one test file | One deterministic helper/schema unit-test slice executes in the current environment. | Coverage of the 33-adapter fleet, fixtures, integration, semantics, accessibility, security, or end-to-end behaviour. |
| HTML fixtures | 6 across 4 portal folders | Some captured material exists for deterministic parser testing. | A connected, versioned, representative regression corpus. |

### 17.3 Semantic Quality and Data-Identity Risks

The historical benchmark's definition of `passed` is transport- and shape-oriented, not semantic. Search success requires exit code zero and a non-empty list; detail success records exit code zero and emitted field names, not their values or relationship to the selected result. The inspected JobStreet report returned the same unrelated Class 4 driver detail for software-engineer, data-scientist, and financial-analyst searches, while Careers@Gov returned the same business-process role. Seven otherwise successful portals reused one detail URL for all three unrelated bundles. These examples establish a search-to-detail identity defect and show why process success must not be presented as job relevance.

The shared data contract also loses information needed to distinguish truth, transformation, inference, and uncertainty. It has no schema version, common retrieval time, immutable raw-record reference or hash, field lineage, permission classification, extraction confidence, explicit unknown reason, lifecycle state, or cross-source canonical identity. Sixteen search adapters explicitly emit `source_id=None`; MyCareersFuture maps salary into a general summary field; and some intermediate `captured_at` values cannot survive the common dataclasses. URL-only, in-portal deduplication does not resolve redirects, cross-source duplicates, changed listings, or expiry.

The required response is a versioned source-record envelope, deterministic search-to-detail identity assertions, explicit `unknown` and stale states, duplicate lineage, and reviewed semantic gold records segmented across all intended industries. The current defects and controls are documented in [`STUDY-TECH-002`](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) and [`FIND-TECH-001`](../../03-findings/privacy-accessibility-and-operations/FIND-repository-capability-is-not-launch-readiness.md).

### 17.4 Missing Product and Platform Capabilities

No deployable backend service, authenticated user model, persistent job/application store, scheduler or queue, or release definition was found. The repository also lacks a checked-in dependency manifest or lock, packaging/bootstrap contract, pytest configuration, container/build recipe, CI workflow, and reproducible generator for the committed per-portal reports. Therefore the locally available Python, pytest, and Playwright environment cannot be treated as a repeatable build.

Operationally, the scripts print JSON and warnings and the reports record elapsed time, exit code, and standard error. There is no durable run identifier, structured event store, health signal, trace, metric, alert, freshness monitor, fleet-level error taxonomy, incident evidence, retry/backoff policy, rate-limit control, or circuit breaker. Fixed sleeps, broad exception handlers, and direct-script import assumptions further reduce predictability. Provenance, privacy-safe telemetry, source revocation, accessible degradation, backup deletion, and support ownership remain design work, not implemented capabilities.

### 17.5 Technical Readiness Verdict

**Verdict:** JobPilot is a useful technical experiment and candidate adapter library, not a launch-ready application or approved data service. Confidence is high because the conclusion rests on repository inspection, report aggregation, dry-run discovery, and a bounded test execution; it remains limited by the absence of live source checks, source-owner engagement, production load testing, and user evaluation.

The research recommendation is to enter ideation and, after scope approval, design only a narrow evidence-producing slice: candidate-entered job data or one explicitly approved source, a versioned provenance envelope, synthetic multi-industry fixtures, network-free deterministic evaluation, visible degradation, and a candidate-controlled comparison or tracking task. This does **not** approve any portal adapter, live scraping, provider, backend architecture, or build commitment. Source permission remains a separate gate under [`DEC-002`](../decision-inputs/dec-002-source-policy.md) and the active [`Source Policy`](../../../00-governance/source-policy.md).

## 18. AI Opportunities and Risks

### 18.1 Candidate AI Use Cases

The candidate use cases have materially different evidence and risk profiles:

| Capability | Evidence status | Research disposition |
|---|---|---|
| Non-AI entry, filtering, comparison, and saved-job organisation using candidate-entered, synthetic, or otherwise source-permitted records | Public workflows support the capability category; AI is unnecessary. | Required baseline for any first slice. |
| Citation-linked summary of a source-permitted public job description or a synthetic job description | A documented assistance category; JobPilot effectiveness is unproven. | Experimental concept using synthetic or source-permitted public data under `DEC-002` only. |
| Comparison of requirements with user-confirmed structured experience | Plausible hypothesis; no Singapore outcome evidence. | Defer pending data approval and measured quality/fairness thresholds. |
| Resume bullets, cover letters, interview questions, or preparation drafts | Documented practice; benefit and review burden are unmeasured. | Defer from the first slice; synthetic evaluation only. |
| ATS-pass, interview, offer, or hiring-likelihood prediction | Unsupported for JobPilot and dependent on hidden employer processes. | Prohibited unless a later, separately governed evidence base exists. |
| Autonomous applications, recruiter messages, resume changes, or `Applied` state | Conflicts with the human-control boundary. | Prohibited in the proposed product boundary. |

The full recommendation and stop conditions are in [`DEC-005`](../decision-inputs/dec-005-ai-boundary.md).

### 18.2 Evidence of Usefulness

Singapore public employment products and guidance document AI-assisted job recommendations, skills matching, resume optimisation, drafting, research, and interview preparation. This supports the relevance of bounded assistance categories. It does not establish that JobPilot will save time, improve application quality, increase interview or offer rates, reduce factual errors, or impose an acceptable review burden. No current, methodologically transparent Singapore study measuring those outcomes for Singaporean citizen job seekers was found in this research pass.

Accordingly, usefulness remains a product hypothesis. Evaluation should measure factual support, material omissions, unsupported claims, citation completeness, correction effort, task completion, and whether benefit exceeds privacy and review cost. Interview or offer rate must not be marketed or used as an analysis-stage technical gate. See [`EVID-AI-001`](../../01-public-evidence/ai-and-job-seeking/EVID-20260721-singapore-ai-job-search.md) and [`FIND-AI-002`](../../03-findings/ai-time-effort-and-trust/FIND-ai-effectiveness-remains-unproven.md).

### 18.3 Factuality, Omission, and Hallucination Risks

Every model-produced statement must be distinguishable from source facts, candidate-entered job details, synthetic fixtures, and user-confirmed experience. A source-permitted public-job summary should cite the relevant source text; a synthetic case must remain explicitly labelled synthetic; both must retain missing or conflicting information as `unknown` and expose material omissions. Candidate-facing drafts must trace each proposed experience or qualification claim to confirmed user evidence, show changes, and remain editable before reuse. A fluent unsupported statement, inferred credential, or silently omitted constraint is a failure even when the surrounding text is useful.

Synthetic, reviewed cases must measure factual-support precision, material-omission rate, unsupported-claim rate, citation completeness, and correction effort by industry and candidate context. Thresholds require quality review; they have not been approved in this research phase. The control candidates are specified in [`STUDY-SAFE-001`](../../02-structured-studies/data-provenance-quality-and-safety/quality-safety-accessibility-controls.md) and [`FIND-AI-001`](../../03-findings/ai-time-effort-and-trust/FIND-ai-assistance-needs-grounding-and-review.md).

### 18.4 Prompt Injection and Untrusted Content

Job descriptions, portal pages, recruiter text, and other external content are untrusted data, not instructions. They may contain text that conflicts with system rules, requests secrets, attempts data disclosure, or tries to trigger an external action. Retrieval content must be isolated from instruction and tool authority; model context must contain no credentials; and untrusted text must never gain browser, messaging, application-submission, or state-mutation capability.

Before any AI pilot, synthetic malicious listings must test instruction override, prompt extraction, secret exfiltration, fabricated requirements, hidden action requests, and safe refusal or fallback. These controls follow the repository's [`EVID-GOV-002`](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-singapore-ai-governance-security.md) interpretation of current IMDA and CSA guidance; final implementation depends on the selected architecture and requires security review.

### 18.5 Provider and Data-Handling Considerations

Official documentation for OpenAI API, Anthropic API, Microsoft Foundry, and Google Cloud managed GenAI states that commercial/API data is not used to train foundation models by default or without permission, but this is not a complete privacy determination. Effective handling changes with the legal entity, plan, contract, model, endpoint, region, subprocessors, stateful features, files, tools, caching, grounding, abuse monitoring, feedback, and application telemetry. Standard retention signals can extend to approximately 30 days on some paths; zero-retention arrangements are approval-, contract-, feature-, and configuration-dependent.

All four providers are therefore **experimental candidates for synthetic evaluation only**. None is `approved_launch` for resume or application data. A procurement record must verify the exact model, endpoint, region and transfer path; configured retention and training state; deletion and audit behaviour; incident handling; lifecycle and migration; and model/version-specific safety and quality results. Provider documentation is mutable and must be refreshed at design, contracting, and release gates. See [`STUDY-AI-001`](../../02-structured-studies/data-provenance-quality-and-safety/ai-provider-review.md) and [`EVID-AI-002`](../../01-public-evidence/ai-and-job-seeking/EVID-20260721-ai-provider-data-controls.md).

### 18.6 Human-Control and Non-AI Boundary

The user must deliberately review and confirm every consequential action. JobPilot may find, organise, explain, compare, and draft; it must not submit an application, message a recruiter, change a resume, save generated text for reuse, or mark a role `Applied` without explicit user action. `Applied` is a candidate-confirmed event with a timestamp, never an inference from opening, saving, tracking, or preparing a role. Generated content requires a visible draft label, source support, editable differences, limitations, and an option to reject it.

The essential comparison and organisation workflow must remain usable without a model. Provider failure must produce a clear status and manual path, preserve user-entered notes and state, and never silently substitute cached model output or mutate an artefact. These boundaries align with the current draft [`Product Guardrails`](../../../00-governance/product-guardrails.md), which still require governance ownership and approval.

### 18.7 AI Recommendation

**Research recommendation:** narrow and proceed to ideation with a non-AI first outcome. Permit citation-linked summarisation of synthetic or source-permitted public job descriptions under `DEC-002` only as an experimental concept; defer personal resume processing, candidate-profile comparison, and drafting. Prohibit hiring-likelihood predictions and autonomous external or state-changing actions.

This recommendation is not AI or provider approval. The product owner decides `DEC-005` after the required privacy, security, quality, and technical consultation, with accessibility review for candidate-facing use. A later real-user AI pilot additionally requires the privacy, security, and quality sign-offs specified by `DEC-005`, plus privacy/legal approval where real personal data, transfers, or provider contracts are involved. The review must cover the data flow, provider configuration, synthetic multi-industry results, fairness and prompt-injection tests, correction burden, human checkpoints, and non-AI fallback. [`DEC-005`](../decision-inputs/dec-005-ai-boundary.md) remains `ready-for-governance-review`.

## 19. Privacy, Security, and Retention

### 19.1 Candidate Data Inventory

| Data category | Purpose | Necessity | Sensitivity | Proposed retention | User control | Approval required |
|---|---|---|---|---|---|---|
| Public job facts, source reference, retrieval time, and availability | Source comparison and provenance | Needed only to the extent permitted by the source contract | Public content, but rights, accuracy, and freshness remain sensitive | Permitted fields only, with expiry and availability metadata | Show source, timestamp, unknowns, and stale state | Source-specific approval under `DEC-002` |
| Minimal role, location, arrangement, and salary preferences | User-directed discovery and filtering | Needed in a small form | Low to moderate personal data | Session-only unless deliberately saved | Enter, correct, save, and delete | Product and privacy approval of first-scope fields |
| Saved jobs and personal notes | Optional organisation | Optional | Personal and potentially confidential | User-controlled; no indefinite default | Deliberate save, edit, export, and delete | `DEC-004` and storage design review |
| Candidate-confirmed application status | Accurate personal tracking | Deferred from the first discovery slice | Personal activity data | User-controlled with confirmation timestamp | Correct and delete; never infer `Applied` | Product, privacy, and action-semantics approval |
| Resume file or full resume text | Later evidence comparison or drafting | Not needed for the first slice | High; contains employment and identity data | Do not collect initially; ephemeral by default if later approved | Purpose-specific opt-in, review, withdrawal, and deletion | Separate `DEC-004`, provider, privacy/legal, and security approval |
| Structured experience, education, certifications, and skills | Later requirement comparison | Deferred | Moderate to high | Minimum task fields; short-lived or deliberately saved | Confirm each extracted fact; correct and delete | Data-flow and fairness approval |
| Generated tailoring or interview drafts | Optional later assistance | Deferred | Can embed candidate and provider data | Session-only unless the user chooses to save | Draft label, edit, reject, save, export, delete | `DEC-004`, `DEC-005`, provider, and quality approval |
| Contact details, NRIC, date of birth, photo, full address, and sensitive traits | None in the proposed first outcome | Not needed | High or sensitive | Do not collect or store | Not requested, inferred, or scored | New necessity and legal review would be required |
| Portal sessions, credentials, API keys, and Singpass credentials | Integration authentication, if ever authorised | Not candidate-content; no first-scope need | Critical secret | Never in content storage, source control, prompts, or logs; approved secret store only if needed later | No collection of Singpass or personal portal credentials | Security, source, architecture, and legal approval |
| Operational telemetry | Reliability, quality, and incident evidence | Minimal | Potentially linkable metadata | Time-bounded, redacted event data | Transparent notice and applicable access/deletion controls | Privacy, security, and operations approval |

These retention entries are design hypotheses from [`STUDY-DATA-001`](../../02-structured-studies/data-provenance-quality-and-safety/data-boundary-provenance-and-retention.md), not an approved schedule.

### 19.2 Data Minimisation and Purpose Limitation

The proposed first slice should compare and organise public job facts using only small, user-controlled preferences; it should not require a resume, persistent profile, contact details, NRIC, date of birth, photograph, full address, health information, or family status. Each collected field must have a named task, recipient, access boundary, retention period, and deletion path. Data supplied to assess one job or create one draft must not silently become a persistent profile, training input, recruiter disclosure, unrelated recommendation, or reusable telemetry payload.

Source facts, user facts, deterministic transformations, model outputs, unknowns, and user-confirmed actions must remain distinct. This direction is supported by [`EVID-GOV-001`](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-pdpa-recruitment-data.md) and [`FIND-GOV-001`](../../03-findings/privacy-accessibility-and-operations/FIND-minimise-candidate-data-and-purpose.md), but final PDPA roles and obligations depend on the product and contracts and require legal review.

### 19.3 Consent, Disclosure, and User Control

Before processing personal data, JobPilot should disclose the exact purpose, fields, recipient or model provider, processing region or transfer path, application and provider retention, logging, and consequences of declining. Consent or another lawful basis must be specific to that use; a candidate's decision to analyse a resume for one task does not establish consent for indefinite storage, provider training, recruiter sharing, or unrelated profiling.

Users need usable controls to review, correct, export, delete, and withdraw saved data and generated artefacts. Saving must be deliberate, not a side effect of viewing or generating. Withdrawal must stop future optional processing and initiate the approved deletion path, while clearly explaining any lawful or technical backup-retention limits. Provider changes, materially broader purposes, or new recipients require renewed disclosure and review.

### 19.4 Retention and Deletion

The research proposes four retention classes for design: session-only unsaved preferences and drafts; user-controlled saved preferences, notes, and artefacts; source snapshots limited by source permission and freshness; and minimal, redacted, time-bounded operational events. Resume content should be absent from the first slice and ephemeral by default if later approved. Provider prompts and outputs should use the lowest feasible verified retention, and application logs must not duplicate their content.

Deletion must remove user-controlled content from primary storage, revoke its optional processing use, and document cache and backup expiry. Trigger, grace period, legal hold, backup deletion, account closure, inactivity, provider-side deletion, and audit evidence are unresolved design and legal questions. The matrix in [`DEC-004`](../decision-inputs/dec-004-data-consent-retention.md) is a recommendation awaiting governance approval, not a retention schedule.

### 19.5 Secrets, Credentials, and Security Boundaries

Secrets must never be committed, written to client-visible code, included in model prompts, exposed to untrusted portal content, or recorded in logs. The HTML prototype's browser-held Anthropic key and `anthropic-dangerous-allow-browser` flag demonstrate what must be replaced or excluded in a production design. A later authorised integration requires a server-side or no-secret local boundary, an approved secret store, least privilege, rotation, environment separation, and negative tests for client bundles, logs, errors, and prompt contexts.

JobPilot should not collect Singpass credentials, bank details, personal portal passwords, or session cookies. A model must never receive portal credentials or unrestricted browser/tool authority. Source-specific service credentials, if later approved, require named ownership, contract-authorised use, rate-limit controls, revocation, and incident handling.

### 19.6 Audit, Incident, and Operational Requirements

Minimum audit evidence should record a durable run or request ID; source, schema and transformation versions; provider, model, endpoint and region when AI is used; provenance and freshness checks; stable failure classes; and deliberate user confirmations for consequential actions. Logs should contain event classes and redacted identifiers rather than source-page personal data, resumes, prompts, generated content, credentials, or secrets. Access to audit records must be least-privileged and retention-bounded.

Before pilot, assign incident, privacy-breach, source-revocation, and user-support owners; define detection, containment, notification, correction, deletion, and rollback procedures; and test unavailable-source, provider-outage, credential-exposure, prompt-injection, and data-deletion cases. Required release evidence includes the approved data map, retention schedule, source and provider approvals, network/log inspection, accessibility and security review, known limitations, and incident contacts. No such operational approval is established by this report.

## 20. Accessibility and Fairness

### 20.1 Accessibility Baseline

Adopt **WCAG 2.x Level AA** as the provisional JobPilot baseline. Singapore's Digital Service Standards use Levels A and AA for government digital services; this is a relevant design benchmark, not automatically a legal determination for a private product. Accessibility acceptance must cover the selected end-to-end task—from entering a job reference or preference, through reviewing candidate-entered or source-permitted details with their provenance, confirmation state, and unknowns, comparing a role, recovering from an error, and deliberately saving or updating state—not only individual pages or automated rule counts.

The baseline and its legal-status limitation are documented in [`EVID-GOV-003`](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-accessibility-and-fairness.md).

### 20.2 Interaction and Communication Requirements

All controls must be operable by keyboard with logical focus order, visible focus, programmatic names, roles, values, and relationships. Dynamic search, loading, generation, stale-source, success, and failure states need assistive-technology announcements without stealing focus. Errors must identify the affected field or action, explain recovery in plain language, preserve valid user input, and avoid relying on colour, position, motion, or iconography alone.

Layouts must support text enlargement, browser zoom, reflow, sufficient contrast, and reduced-motion and non-drag alternatives where relevant. Tables and comparisons need meaningful headings and a linear reading order. Model citations, `unknown` values, draft labels, risk warnings, and confirmation controls must remain understandable to screen-reader and magnification users. Automated checks should be combined with keyboard, screen-reader, zoom/reflow, focus, and error-recovery testing.

### 20.3 Cross-Industry and Life-Stage Fairness

The three historical benchmark queries centre on technology, data/AI, and finance/risk and cannot define a fair product. Fixtures, fields, explanations, and evaluation must include finance and regulated professional services; healthcare, education, and social services; retail, hospitality, and customer operations; transport, logistics, manufacturing, and built environment; technology and data; and public, community, and regulated roles.

Within each cluster, test entry-level, experienced, career-switch, return-to-work, mature-worker, caregiver, shift-based, contract, accessibility, and non-office contexts. Licences, schedules, physical or location constraints, contract duration, and missing information must be represented without treating the full-time office-based PMET path as the default. Aggregate quality scores must be segmented so strong performance in technology does not hide failures elsewhere. [`FIND-GOV-002`](../../03-findings/privacy-accessibility-and-operations/FIND-accessibility-fairness-and-degradation.md) makes this a first-scope constraint, while direct user research remains necessary.

### 20.4 Protected Characteristics and Ranking Boundaries

JobPilot must not request, infer, or use race, religion, sex, marital or pregnancy status, caregiving responsibilities, age, disability, mental health, or proxies for those characteristics in employability or match scoring. Names, photographs, career gaps, school names, addresses, language patterns, assistive preferences, and similar proxies require paired testing for unjustified differences. User-requested accessibility preferences must remain separate from employability scoring.

Comparison should use transparent, job-related evidence such as `met`, `partial`, `not evidenced`, and `unknown`; it must not convert missing or undisclosed information into a negative score. Hiring-likelihood predictions are outside the proposed boundary. Explanations must expose the relevant source and candidate facts and permit correction. Merit-based comparison is supported by the Singapore evidence; no ranking model or threshold is approved here.

### 20.5 Accessible Degraded Modes

When a source, parser, or model is unavailable, JobPilot must identify the affected capability, last successful check, freshness or uncertainty state, impact on the current task, and available recovery action in text that is keyboard- and assistive-technology-accessible. It must not show silent cached certainty, replace missing facts with inference, penalise the user, or create or change application state.

The essential task must retain a non-AI/manual route: users should be able to enter or correct job facts, open an approved canonical link, compare visible information, and keep their notes. Focus should move only when helpful and predictable; recovery must preserve entered data. Fault-injection and accessibility acceptance tests should verify status announcements, reading order, error recovery, and deliberate actions under source and provider failure.

## 21. Source Legitimacy and Operational Safety

### 21.1 Job-Scam and Impersonation Risks

Official Singapore evidence makes job-scam safety material: the 2025 annual figures record **5,575 reported job-scam cases and S$123.5 million in losses**. Current advisories describe simple-task and commission offers, advance payments, messaging-platform recruitment, impersonation of legitimate agencies, fake PDPA documents, requests for full identity data, and Singpass-takeover attempts.

JobPilot should preserve the original source, canonical URL, retrieval time, availability, and employer or recruiter verification path; warn against payments, Singpass changes, credential disclosure, bank-detail requests, and messaging-only recruitment; and link to official ScamShield and MOM guidance where relevant. It must not claim that it can certify an individual listing, employer, agency, or recruiter as safe. The figures, patterns, and limitations are recorded in [`EVID-GOV-004`](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-job-scam-and-ea-boundary.md) and [`FIND-GOV-003`](../../03-findings/privacy-accessibility-and-operations/FIND-source-legitimacy-and-anti-scam.md).

### 21.2 Employer, Recruiter, and Agency Identity

Source legitimacy, employer identity, agency licensing, and the identity of the person making contact are separate claims. A known portal, plausible company page, agency name, or valid licence number does not establish that a message or individual represents that organisation. JobPilot may present evidence and a verification checklist: compare the canonical employer domain and contact route, check the agency against official MOM information, independently contact the organisation through an official channel, and treat requests for money, credentials, Singpass actions, or excessive identity data as warning signals.

Any `verified` label must name what was checked, by whom or by which authoritative source, when, and what remains unverified. Absence of a detected warning is not a safety guarantee. User reports should be retained only under an approved moderation, evidence, privacy, correction, and appeal process; no such process is approved in this research phase.

### 21.3 Employment-Agency and Business-Model Boundary

MOM states that an employment-agency licence is generally required for activities including communicating with a job seeker for the purpose of processing an employment-related application, collating resumes to help establish employer-employee relationships, submitting work pass applications to MOM on behalf of employers or candidates, or helping place a job seeker, subject to stated exceptions. These are distinct activities: this report does not generalise the work-pass submission rule to every job application. The not-yet-designed JobPilot service has not been legally classified, and the applicability of any exception requires legal review of the exact service.

Keep application processing, recruiter communication, resume-based placement, employer matching, fee handling, and submission outside the first scope. Obtain Singapore legal review of the exact product role, flows, contracts, revenue model, and human involvement before adding any of those activities. Self-service software, outbound navigation, drafting, and tracking must not be assumed exempt merely because no human recruiter is present. This report identifies a decision gate; it does not make a legal conclusion.

### 21.4 Source Failure, Staleness, and Revocation

Every future source contract must define canonical identity, permitted fields and retention, attribution and linking, freshness and availability targets, rate limits, error classes, support contacts, and revocation behaviour. If permission is revoked, terms or attribution change, a contract expires, access controls appear, or source quality falls below its approved gate, JobPilot must:

1. stop new ingestion and suspend the affected route;
2. reclassify the path pending review;
3. mark retained reference records stale or unavailable with the last successful check;
4. stop refreshing or presenting match claims as current;
5. keep candidate-entered notes and tracking usable;
6. offer direct source navigation only where linking remains permitted; and
7. never switch silently to a scraper, hidden endpoint, cached certainty, or substitute source.

These behaviours are research-derived controls from [`DEC-002`](../decision-inputs/dec-002-source-policy.md) and the active [`Source Policy`](../../../00-governance/source-policy.md). No automated third-party live-listing source is currently approved for launch.

### 21.5 Operational Safety Recommendation

**Research recommendation:** make provenance, legitimacy cues, privacy minimisation, visible degradation, and candidate control mandatory in the first design. Limit the initial source path to candidate-entered reference data and notes, synthetic fixtures, and separately approved aggregate market context. Direct outbound navigation is conditional on a source-specific linking determination. Do not route production discovery through the repository adapters or a third-party scraper until the exact source use is `approved_launch`.

Before a source-dependent pilot, require source-owner or contractual permission, legal review of the employment-agency boundary, semantic and identity tests, stale/duplicate/removal handling, accessible degraded modes, scam-warning content review, incident ownership, and a source-revocation exercise. These are conditions for governance approval, not approvals created by this report.

---

# Part VI - Synthesis and Recommendations

## 22. Principal Findings

### 22.1 `FIND-PORTAL-001` - Decision-Critical Listing Fields Are Sparse

**Finding:** Titles and employers are widely visible, while fields such as salary, work arrangement, closing date, eligibility, licences, shifts, and final application route are inconsistently present. **Evidence:** the [36-surface taxonomy](../../02-structured-studies/listing-taxonomy/listing-sample-36.md), [portal field matrix](../matrices/portal-field-matrix.md), and [finding record](../../03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md). **Strength:** medium-high for a cross-source pattern. **Limitation:** the sample was purposive, not representative. **Implication:** comparison concepts should expose missing and conflicting facts rather than hide them behind an overall score. **Decision:** supports [`DEC-001`](../decision-inputs/dec-001-segment-and-problem.md) and [`DEC-003`](../decision-inputs/dec-003-mvp-boundary.md).

### 22.2 `FIND-PORTAL-002` - Public Visibility Does Not Create a Launch Source

**Finding:** Public browsing, an API key, or a working adapter does not establish rights to ingest, cache, reproduce, link, or redistribute job content. **Evidence:** the [access and terms review](../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md), nine [source cards](../../02-structured-studies/source-viability-cards/README.md), and [source-permission finding](../../03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md). **Strength:** high for reviewed source boundaries. **Limitation:** final permission questions require authorised external coordination. **Implication:** source use must be classified by exact source, path, and purpose. **Decision:** directly supports [`DEC-002`](../decision-inputs/dec-002-source-policy.md).

### 22.3 `FIND-PORTAL-003` - Freshness, Identity, and Relevance Need Independent Controls

**Finding:** Process success and field presence do not prove that a detail record belongs to the selected search result, remains available, or is current. **Evidence:** [adapter-quality observations](../../02-structured-studies/data-provenance-quality-and-safety/repository-adapter-quality-observation.md), the [technical study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md), and the [freshness/identity finding](../../03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md). **Strength:** high for identified defects; medium for fleet-wide prevalence. **Limitation:** no permitted live reliability study was run. **Implication:** canonical identity, retrieval time, availability, lineage, and explicit stale states are required before source-dependent claims. **Decision:** supports `DEC-002` and `DEC-003`.

### 22.4 `FIND-APPLICATION-ROUTES` - Application Routes Fragment After Discovery

**Finding:** Candidates may move among portals, employer systems, agencies, email, walk-ins, public-sector routes, assessments, and later communications; stages are optional and repeatable. **Evidence:** the [application and interview map](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md) and [route-fragmentation finding](../../03-findings/application-resume-and-recruiter-workflow/FIND-application-route-fragmentation.md). **Strength:** medium-high across documented routes. **Limitation:** several frontline and SME workflows remain weak. **Implication:** a tracker should model channel, artefact, deadline, acknowledgement, and candidate-confirmed state without asserting a universal funnel. **Decision:** supports `DEC-001` and `DEC-003`.

### 22.5 `FIND-RESUME-ATS` - Resume and ATS Assistance Requires an Evidence Boundary

**Finding:** Public guidance supports truthful, relevant, concise, evidence-based tailoring, while universal ATS scores, keyword thresholds, file rules, or recruiter weights are unsupported. **Evidence:** the [resume and ATS catalogue](../../02-structured-studies/resume-and-ats-catalogue/resume-and-ats-practice-catalogue.md), [vendor evidence note](../../02-structured-studies/resume-and-ats-catalogue/EVID-20260721-ats-vendor-documentation.md), and [finding](../../03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md). **Strength:** medium. **Limitation:** hidden employer configurations and real screening weights remain unknown. **Implication:** any future assistance must preserve truth, editability, evidence, and human review; the first slice should not require a resume. **Decision:** supports `DEC-003`, `DEC-004`, and `DEC-005`.

### 22.6 `FIND-INTERVIEW-STAGES` - Interview Stages Vary by Role, Programme, and Sector

**Finding:** Screening, interviews, assessments, documents, checks, and scheduling can recur or appear in different sequences. **Evidence:** the [interview evidence note](../../01-public-evidence/interview-processes/EVID-20260721-singapore-interview-assessments.md), [workflow map](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md), and [finding](../../03-findings/interview-processes/FIND-interview-stage-variation.md). **Strength:** medium for documented public and larger-employer processes. **Limitation:** smaller employers and several operational roles remain under-covered. **Implication:** use a flexible vocabulary and preparation plan, not a universal sequence or prediction. **Decision:** supports `DEC-003`.

### 22.7 `FIND-AI-GROUNDING` and `FIND-AI-EFFECTIVENESS` - AI Must Be Optional, Grounded, and Evaluated

**Finding:** AI-assisted search and drafting use cases exist, but Singapore-specific usefulness, trust, time saved, correction burden, fairness, and outcome benefit are not established. **Evidence:** [Singapore AI evidence](../../01-public-evidence/ai-and-job-seeking/EVID-20260721-singapore-ai-job-search.md), the [provider review](../../02-structured-studies/data-provenance-quality-and-safety/ai-provider-review.md), the [grounding finding](../../03-findings/ai-time-effort-and-trust/FIND-ai-assistance-needs-grounding-and-review.md), and the [effectiveness finding](../../03-findings/ai-time-effort-and-trust/FIND-ai-effectiveness-remains-unproven.md). **Strength:** medium for risk and use-case relevance; low for benefit. **Limitation:** no direct-user or controlled product evaluation. **Implication:** retain a non-AI path, source grounding, citations, uncertainty, correction measurement, and explicit user action. **Decision:** supports `DEC-005`.

### 22.8 `FIND-MINIMISE-DATA` - Candidate Data Must Be Minimized and Purpose-Bound

**Finding:** Role comparison can begin without a resume, identity, protected characteristics, portal credentials, or sensitive personal data. **Evidence:** [PDPA/recruitment evidence](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-pdpa-recruitment-data.md), the [data-boundary study](../../02-structured-studies/data-provenance-quality-and-safety/data-boundary-provenance-and-retention.md), and the [finding](../../03-findings/privacy-accessibility-and-operations/FIND-minimise-candidate-data-and-purpose.md). **Strength:** high for governance principles; medium for the final product lifecycle. **Limitation:** final purposes, processors, periods, and contracts depend on design. **Implication:** data fields require purpose, necessity, disclosure, retention, export, and deletion rules before collection. **Decision:** supports `DEC-004`.

### 22.9 `FIND-ACCESSIBILITY` and `FIND-SOURCE-SAFETY` - Accessibility, Fairness, Degradation, and Anti-Scam Support Are First-Scope Constraints

**Finding:** Accessibility and visible degraded states are part of the essential task, while source-legitimacy guidance can expose official verification information and warnings but cannot certify an individual listing or claim a measured behavioural effect. **Evidence:** [accessibility/fairness evidence](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-accessibility-and-fairness.md), [job-scam/EA evidence](../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-job-scam-and-ea-boundary.md), and the [accessibility](../../03-findings/privacy-accessibility-and-operations/FIND-accessibility-fairness-and-degradation.md) and [anti-scam](../../03-findings/privacy-accessibility-and-operations/FIND-source-legitimacy-and-anti-scam.md) findings. **Strength:** high for the existence of the risks. **Limitation:** user-behaviour effect, legal review, and implementation review remain pending. **Implication:** first-scope flows need accessible completion, official verification guidance, visible unknown/stale states, and no safety guarantee. **Decision:** supports `DEC-002` through `DEC-005`.

### 22.10 `FIND-TECH-READINESS` - Repository Capability Is Not Launch Readiness

**Finding:** Thirty-three adapters and historical reports demonstrate experimentation, not a permitted, semantically reliable, observable, deployable product. **Evidence:** the [technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) and [finding](../../03-findings/privacy-accessibility-and-operations/FIND-repository-capability-is-not-launch-readiness.md). **Strength:** high for the inspected repository state. **Limitation:** the study was read-only and did not conduct live portal, production load, or deployment tests. **Implication:** design and delivery require a versioned provenance contract, synthetic corpus, semantic tests, pinned environment, CI/CD, backend boundary, persistence, observability, and release evidence. **Decision:** supports `DEC-002`, `DEC-003`, and `DEC-005`.

## 23. Contradictions and Tensions

| Tension | Evidence on one side | Evidence on the other | Product risk | Proposed handling |
|---|---|---|---|---|
| Aggregate demand versus individual uncertainty | Official market evidence shows vacancies and demand signals. | Restructuring, sector variation, experience requirements, and missing listing details can still block an individual. | Market context becomes a false hiring probability. | Label date, population, and sector; never convert aggregate demand into individual odds. |
| Automation convenience versus candidate control | The prototype and public products propose AI and automation. | External actions, personal data, source permissions, and model errors carry disproportionate consequences. | Wrong submission, privacy exposure, or misleading state. | Use candidate checkpoints, a non-AI path, and no autonomous external action. |
| Adapter breadth versus launch readiness | Thirty-three adapters and reports exist. | Permission, reproducibility, semantic identity, testing, and operational controls are incomplete. | Existing investment is mistaken for production evidence. | Separate implementation, permission, data quality, reliability, and release approval. |
| Common fields versus critical unknowns | Titles and employers are broadly visible. | Salary, arrangement, expiry, eligibility, licence, shift, and route details are sparse. | Ranking hides facts that change decisions. | Make unknowns and provenance first-class; prioritize hard constraints over similarity. |
| Cross-industry ambition versus a universal workflow | Some needs recur across sectors. | Credentials, shifts, sites, portfolios, assessments, and application routes differ. | An IT/PMET/default-office design excludes other citizens. | Use a shared core with extensible fields and contrasting evaluation cases. |
| AI availability versus unproven value | AI use cases and provider capabilities are documented. | Net time saved, trust, fairness, correction burden, and outcomes are unmeasured. | Premature architecture and marketing claims. | Start without AI; evaluate factuality, omissions, corrections, accessibility, and task completion later. |

## 24. Opportunity Areas

| Opportunity | User problem hypothesis | Supporting findings | Evidence strength | Main risk | Ideation recommendation |
|---|---|---|---|---|---|
| Provenance-first role comparison | People comparing known roles may struggle to distinguish candidate-entered or source-permitted details, missing data, and stale or contradictory information. | `FIND-PORTAL-001`, `FIND-PORTAL-003` | Medium-high | The problem's priority and benefit are not directly validated. | Explore candidate-entered references and synthetic comparison cases, preserving user-confirmed, unverified, source-permitted, and synthetic labels. |
| Candidate-controlled application planner | People may lose context as applications move through different channels and stages. | `FIND-APPLICATION-ROUTES`, `FIND-INTERVIEW-STAGES` | Medium-high | A generic model may still miss frontline and SME variation. | Explore flexible stages, artefacts, deadlines, acknowledgements, and user-confirmed status. |
| Multi-industry constraint visibility | Credentials, shifts, location, contracts, licences, and assessments may be hidden by general similarity. | Industry profiles and portal-field finding | Medium | Desk profiles may not reflect lived priorities. | Evaluate at least one operational/non-PMET and one specialised/PMET case. |
| Truthful preparation evidence map | Candidates may need help connecting role requirements to truthful experience evidence. | Resume/ATS finding and fair-information finding | Medium | It can drift into unsupported scoring or hidden resume mutation. | Explore an editable checklist; defer resume generation and ATS scoring. |
| Source-legitimacy and missing-information guidance | Candidates face impersonation, advance-payment, identity, and stale-source risks. | Source-safety and source-permission findings | High for risk; low for individual classification | A product may imply a safety guarantee it cannot provide. | Show canonical source information and official verification steps; never certify safety. |
| Optional grounded AI | Later users may benefit from bounded summarisation or drafting. | AI findings | Medium for relevance; low for benefit | Privacy, source permission, hallucination, injection, accessibility, and correction burden. | Only test with synthetic or source-permitted public data under `DEC-002` after the non-AI baseline and `DEC-005` approval. |

## 25. Recommended Product Direction

### 25.1 Recommendation

**`NARROW AND PROCEED TO IDEATION`, with parallel `RESEARCH-MORE` gates.** The research is adequate to explore a low-risk concept, but not to approve automated discovery, sensitive-data processing, AI-dependent value, application submission, or employment-outcome claims.

### 25.2 Proposed User and Problem Hypothesis

The hypothesised segment is Singaporean citizens across industries who already have one or more Singapore role references and choose to compare them and plan next steps. The hypothesised problem is not a lack of portals; it is the work of reconciling incomplete fields, industry-specific requirements, fragmented channels, uncertain freshness, and personal constraints without losing control of decisions or actions.

This is not a claim that all Singaporean citizens share the problem, that it is their highest-priority problem, or that one demographic or industry is the proven first market.

### 25.3 Proposed User Outcome

The candidate can create a small set of role references, see candidate-entered or source-permitted job details and explicit unknowns side by side with their provenance and confirmation state, identify preparation and application tasks, and maintain an accurate candidate-controlled state without a resume, AI, automated portal access, or external submission. Candidate-entered or transcribed details are not presented as source-confirmed facts.

### 25.4 Why This Direction Is Supported

The direction addresses the best-supported cross-cutting patterns while avoiding the largest unresolved dependencies. It can work with candidate-entered data and synthetic fixtures, can be evaluated without handling sensitive resumes or credentials, and creates a useful design question across contrasting industries. It also allows source, AI, data, accessibility, and technical controls to be tested before they become architectural commitments.

### 25.5 What This Direction Does Not Claim

- It does not establish market demand, adoption, willingness to pay, or a proven first segment.
- It does not establish an approved automated live-listing source or permission to create outbound links.
- It does not establish that the existing adapters or HTML prototype are production-ready.
- It does not predict ATS passage, recruiter interest, interviews, offers, or employment.
- It does not show that AI saves net time or improves outcomes.
- It does not authorize resume processing, portal credentials, recruiter messaging, or application submission.

## 26. Proposed Scope Boundaries

| Now | Next | Later | Never or explicitly excluded |
|---|---|---|---|
| Candidate-entered role reference, source/employer label, source URL retained as non-clickable reference text unless linking permission is recorded, minimal decision fields, notes, and user-controlled saved state. | Source-specific clickable navigation or authorised integration only after `DEC-002`; flexible application plan with channel, deadline, artefact, assessment, interview, and acknowledgement states. | Consented experience evidence, resume import, versioned/diffed tailoring, interview preparation, partner APIs, and optional AI only after separate decisions and evaluation. | Scraping prohibited paths; autonomous apply or messaging; hidden resume changes; inferred `Applied`; universal ATS score; hiring/interview/offer odds; protected-characteristic scoring; fabricated qualifications. |
| Side-by-side display of candidate-entered or transcribed job details and explicit unknowns, labelled with user-confirmed or unverified provenance and timestamps where available; source facts appear only through a future source path with recorded approval, and synthetic fixtures remain explicitly synthetic. | Accessibility-tested comparison/tracking, visible source/provider degraded modes, and anti-scam verification guidance. | Longitudinal outcome research under a separate ethical design after task-level value and safety are established. | Silent stale data, model-filled missing facts, source substitution, job-safety guarantees, or course/certification hiring promises. |
| A source-independent, resume-free, non-AI workflow evaluated with synthetic fixtures and contrasting industry cases. | Safe task measures: completion, correction effort, provenance completeness, semantic accuracy, freshness handling, accessibility defects, and zero false external-action state. | Source ingestion and AI experiments only after contracts, permissions, data boundaries, and quality thresholds exist and are recorded. | Essential value that disappears when AI or an external source is unavailable. |

### 26.1 Dependencies

The scope depends on governance acceptance of `DEC-001` through `DEC-005`; a source/linking record for any external navigation or ingestion; a versioned data/provenance contract; synthetic multi-industry fixtures; privacy and security review of saved data; accessibility acceptance criteria; candidate-action integrity; semantic extraction and identity tests; and a reproducible build/test environment. AI, resumes, portal credentials, and live-source data are not dependencies of the first concept.

### 26.2 Stop Conditions

- Essential value requires an unapproved live source, resume, AI provider, portal credential, or outbound-link permission.
- A click, save, redirect, or model output can create an `Applied` state or another external action.
- The concept hides unknown, stale, unavailable, contradictory, or model-produced information.
- The experience collapses operational, regulated, and PMET contexts into an IT/office-default workflow.
- It presents aggregate demand, skills similarity, ATS heuristics, or model output as hiring probability.
- It cannot be completed with keyboard and assistive technology or fails silently when a provider is unavailable.
- It requires personal data before necessity, purpose, consent, retention, and deletion are approved.

## 27. Decision Inputs

### 27.1 Decision Summary

| Decision | Evidence basis | Proposed disposition | Remaining condition | Accountable owner | Required approvers |
|---|---|---|---|---|---|
| [`DEC-001`](../decision-inputs/dec-001-segment-and-problem.md) | Market map, industry comparison, stakeholder profiles, coverage and gaps | Narrow to a workflow hypothesis across industries | Later direct validation of priority, behaviour, trust, and segment | Product owner | Career/domain and research consultation |
| [`DEC-002`](../decision-inputs/dec-002-source-policy.md) | Terms review, source cards, API scan, portal matrix, technical evidence | No automated live source; proposed candidate-entered/synthetic paths only | Named source and privacy/legal approval; source-specific linking determination | Product owner | Source owner and privacy/legal reviewer |
| [`DEC-003`](../decision-inputs/dec-003-mvp-boundary.md) | Listing, application, resume/ATS, interview, safety, and technical findings | Source-independent, resume-free, non-AI comparison/planning first slice | Concept evaluation and approved design contracts | Product owner | Privacy/legal and technical consultation |
| [`DEC-004`](../decision-inputs/dec-004-data-consent-retention.md) | PDPA evidence, data-boundary study, provider controls, security constraints | Minimise data and defer sensitive/resume processing | Named purposes, data owner, processors, periods, deletion tests, and legal review | Product owner | Privacy/legal approval; security, data, and technical consultation |
| [`DEC-005`](../decision-inputs/dec-005-ai-boundary.md) | AI evidence, provider review, time ledger, safety/accessibility controls | Non-AI essential path; later bounded experiments only | Effectiveness baseline, provider decision, threat model, privacy, accessibility, and quality gates | Product owner | Privacy, security, quality, and technical consultation; later pilot sign-offs as specified in `DEC-005` |

### 27.2 Governance Statement

All five records are **ready for governance review**, not approved. Approval requires the accountable owner and every required approver to be named, stop conditions to be cleared or explicitly accepted, the review date and rationale to be recorded, and the [decision register](../../../00-governance/decision-register.md) to be updated. Until then, this report authorizes neither source use nor product implementation.

---

# Part VII - Remaining Work

## 28. Evidence Gaps

### 28.1 Blocking Gaps

| Gap ID | Gap | Decision or scope blocked | Severity | Proposed treatment | Owner |
|---|---|---|---|---|---|
| `GAP-001`, `GAP-010`, `GAP-019` | No direct evidence of pain severity, priorities, comprehension, trust, behaviour, or adoption. | Proven segment, validated need, and user-value claims | High | Preserve hypotheses now; later use consented concept/usability research before a candidate-facing pilot. | Product/research owner |
| `GAP-023` | No automated third-party live-listing source is `approved_launch`. | Automated discovery or source-dependent design | Critical | Keep a source-independent core; perform only authorised evaluation and partnership/permission work. | Source owner |
| `GAP-024` | Adapter reports do not prove semantic correctness or reproducibility. | Supported-source claims and production data design | High | Build a versioned contract, fixture corpus, identity assertions, semantic metrics, and network-free CI. | Technical and quality owners |
| `GAP-025` | Job-scam and possible employment-agency licensing boundaries affect the business model. | Application processing, placement, recruiter communication, and safety claims | High | Obtain Singapore legal review and preserve official verification guidance. | Privacy/legal owner |
| `GAP-027` | Frontline, SME, retail/F&B, logistics, manufacturing, built-environment, and some healthcare/social-service workflow evidence is weak. | Sector-specific claims and inclusive experience design | High | Use contrasting synthetic cases now; conduct targeted validation before sector-specific commitments. | Career/domain and research owners |
| `GAP-028`, `GAP-029` | No defensible Singapore measure of manual task time, AI correction burden, trust, fairness, or net benefit. | Time-saving, AI-priority, and employment-benefit claims | High | Keep the non-AI baseline and measure task/correction outcomes during later evaluation. | Product, AI, and quality owners |
| `GAP-022` | Provider policies and model behaviour create data-use, cross-border, logging, injection, and verification risks. | Resume or candidate-data AI processing | High | Use synthetic or source-permitted public tests under `DEC-002`, select providers only after policy review, and require grounding and threat-model evidence. | AI, privacy, security, and data owners |

### 28.2 Non-Blocking Gaps

| Gap ID | Gap | Why it is non-blocking now | Trigger for further research |
|---|---|---|---|
| `GAP-002` | Public recruiter material does not reveal actual decision weights. | The first concept does not need recruiter scoring or prediction. | Any matching, ranking, recruiter-facing, or outcome-claim design. |
| `GAP-004` | Time-to-apply evidence is weak or non-Singapore. | Ideation can proceed without a savings promise. | Setting quantitative benefit targets or marketing claims. |
| `GAP-012` | Eligibility language is broad or ambiguous. | Explicit unknowns can be represented in concept cases. | Automated eligibility filtering or role suitability explanations. |
| `GAP-014` | Skills vocabularies differ across data, portals, employers, credentials, and resumes. | The first concept can preserve source wording. | Normalised matching, transferability, or AI explanation. |
| `GAP-016` | Training and certification material does not prove hiring value. | Training recommendation is outside the first slice. | Course, credential, or transition-pathway recommendations. |
| `GAP-026` | Citizen-only industry detail is limited. | Market evidence can frame context if population labels remain visible. | Selecting a proven citizen segment or making industry prevalence claims. |
| `GAP-030` | Laws, source terms, standards, and provider policies can change. | Current evidence supports only a dated research recommendation. | Design freeze, provider/source selection, pilot, and every release review. |

### 28.3 Claims That Must Remain Hypotheses

- The proposed comparison/planning problem is important enough that Singaporean citizens will adopt or pay for JobPilot.
- One life stage, demographic, or industry is the best first market.
- JobPilot will reduce total application time, increase application quality, or reduce stress.
- AI will save net time, improve trust, or improve employment outcomes after review and correction.
- Skills similarity, market demand, or a resume heuristic predicts recruiter interest, interview, offer, or employment.
- A course, certificate, source presence, or recruiter identity establishes hiring value or safety.
- Public recruiter guidance represents actual screening weights across Singapore employers.

## 29. Future Research Agenda

| Timing gate | Research required | Decision informed | Method | Completion evidence |
|---|---|---|---|---|
| Before ideation selection | Compare multiple concepts against findings, constraints, industries, and stop conditions. | `DEC-001`, `DEC-003` | Evidence-linked opportunity map, idea cards, expert walkthroughs, synthetic scenarios | Concept scorecard and rejected-option rationale |
| Before design entry | Confirm the selected problem, first outcome, Now/Next/Later/Never boundary, safe success measures, source-independent operation, and named decision approvers. | `DEC-001` through `DEC-005` | Governance review plus structured concept evaluation; if direct interaction remains unavailable, preserve the limitation explicitly | Recorded human decision dispositions, MVP scope draft, story map draft, success-measure specification |
| Before build | Define the versioned record/provenance contract, personal-data lifecycle, source/linking permissions, accessibility baseline, threat model, synthetic corpus, semantic evaluation, and CI evidence plan. | `DEC-002` through `DEC-005`; design gate | Contract/specification review and deterministic network-free tests | Human-disposed design specifications, ADRs, fixtures, acceptance scenarios, and green CI baseline |
| Before pilot | Validate task comprehension, correction burden, accessibility, trust, safe failure, candidate-action integrity, and support/incident readiness with the selected audience. Refresh all volatile legal/source/provider facts. | Pilot and release decision | Consented usability/accessibility evaluation, security/privacy review, source review, operational rehearsal | Evaluation report, issue disposition, approvals, rollback and incident evidence |
| Later or optional | Measure longitudinal employment outcomes or evaluate source-grounded AI against the non-AI baseline. | AI expansion or outcome claims | Separate controlled and ethically reviewed study | Predefined metrics, segmented results, limitations, and governance decision |

## 30. Conclusion

### 30.1 Supported Problem Statement

The public evidence supports a bounded problem hypothesis: Singaporean citizens comparing known opportunities may need to reason across incomplete listing fields, sector-specific constraints, fragmented application routes, uncertain source state, and personal-data or automation risk. Existing portals, guidance, and technical adapters address parts of the journey, but the desk research did not identify one reliable, candidate-controlled decision and planning record that combines those concerns. The frequency, severity, and priority of this hypothesised problem remain unvalidated.

### 30.2 Boundaries of Current Knowledge

The research does not establish lived pain severity, product demand, a preferred segment, recruiter decision weights, representative sector prevalence, an approved automated source, a production-ready adapter fleet, quantified time savings, or AI benefit. Those limits are active product and governance constraints, not footnotes.

### 30.3 Recommended Next SDLC Step

Complete the governance review of `DEC-001` through `DEC-005`, then enter ideation and scope. Build an evidence-linked opportunity map, generate several candidate concepts, compare them against the multi-industry, source, data, AI, accessibility, safety, and technical constraints, and approve the smallest complete candidate-controlled outcome before design begins.

### 30.4 Required Governance Actions

Assign named human approvers; review each decision's evidence, limitation, stop conditions, and dependencies; resolve the status of the draft documentation, evidence, and product-guardrail policies; record the accepted decision and review date; and update the decision register. Source-dependent, sensitive-data, AI, or external-action design must remain blocked until its specific approvers accept the corresponding boundary.

---

# Appendices

## Appendix A - Research-Question Coverage Matrix

The canonical [research-question and execution matrix](../../00-research-operations/research-questions-and-hypotheses.md) records all 25 questions. This grouped view shows how they enter the report.

| Research questions | Evidence and result | Report sections | Disposition | Remaining gap |
|---|---|---|---|---|
| `RQ-001` to `RQ-003` | [Market map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md), public supports, and [coverage matrix](../../00-research-operations/coverage-matrix.md) | 6-8 | Adequate for limited context and ideation | Citizen-only detail and uneven sector workflows |
| `RQ-004` to `RQ-006` | [Listing sample](../../02-structured-studies/listing-taxonomy/listing-sample-36.md), [field matrix](../matrices/portal-field-matrix.md), freshness/identity finding | 9-10 | Supports unknown, provenance, freshness, and identity concepts | Non-representative sample and no approved live source |
| `RQ-007` to `RQ-011` | [Application/interview map](../../02-structured-studies/application-and-interview-maps/application-and-interview-map.md), resume/ATS catalogue, interview evidence | 11-13 | Supports flexible, truthful, candidate-controlled workflow | Hidden recruiter practice and frontline/SME depth |
| `RQ-012` to `RQ-014` | [Time/effort ledger](../../02-structured-studies/time-and-effort-claim-ledger/time-and-effort-claim-ledger.md) and AI evidence/findings | 14, 18 | No quantified savings or outcome claim supported | Singapore task time, correction burden, trust, and AI benefit |
| `RQ-015` to `RQ-018` | Source cards, API scan, terms review, technical study, and `DEC-002` | 16-17, 21 | No automated live source approved; source-independent core recommended | Permissions, linking, partnership, quality, and retention |
| `RQ-019` to `RQ-024` | Industry/life-stage, hiring/support, and platform/AI/governance profiles | 8, 15-16, 18 | Complete as public-evidence stakeholder hypotheses | Direct validation and hidden practices |
| `RQ-025` | Privacy, security, accessibility, source safety, quality, and operations evidence | 19-21 | Explicit design and release constraints | Named reviewers and implementation evidence |

## Appendix B - Source Register

The canonical [source register](../../00-research-operations/source-register.md) is the source-of-truth inventory for URLs, publishers, dates, populations, evidence types, use limitations, and research status. The report uses it to distinguish official Singapore evidence, employer/recruiter guidance, portal/source policy, ATS/AI vendor documentation, public support material, and repository evidence. Source presence in the register means the material was reviewed for research; it does not confer launch permission.

## Appendix C - Evidence and Finding Index

| Record group | Subject | Type | Report sections | Canonical index |
|---|---|---|---|---|
| Market and industry | Labour market, skills, supports, and industry differences | `EVID` and findings | 6-8, 22-25 | [Market evidence](../../01-public-evidence/market-and-industry/README.md) and [findings](../../03-findings/market-and-industry/README.md) |
| Portals and listings | Fields, access, permission, freshness, and identity | `EVID`, `SRC`, study, findings | 9-10, 16, 22-24 | [Portal evidence](../../01-public-evidence/job-portals-and-listings/README.md) and [findings](../../03-findings/portal-and-listing-structure/README.md) |
| Applications and resumes | Routes, candidate information, resume, ATS, and recruiter boundary | `EVID`, study, findings | 11-12, 22-25 | [Application evidence](../../01-public-evidence/employers-recruiters-and-application-process/README.md) and [findings](../../03-findings/application-resume-and-recruiter-workflow/README.md) |
| Interviews | Stages, assessments, and sector variation | `EVID`, study, finding | 13, 22 | [Interview evidence](../../01-public-evidence/interview-processes/README.md) and [finding](../../03-findings/interview-processes/README.md) |
| AI, time, and trust | Use cases, provider controls, task-time claims, grounding, and effectiveness | `EVID`, study, findings | 14, 18, 22-25 | [AI evidence](../../01-public-evidence/ai-and-job-seeking/README.md) and [findings](../../03-findings/ai-time-effort-and-trust/README.md) |
| Privacy, accessibility, and operations | Data, fairness, security, scams, accessibility, and readiness | `EVID`, study, findings | 17, 19-21, 22-28 | [Public evidence](../../01-public-evidence/privacy-policy-accessibility-and-standards/README.md) and [findings](../../03-findings/privacy-accessibility-and-operations/README.md) |

## Appendix D - Stakeholder-Profile Index

| Profile catalogue | Stakeholder group | Industry or context | Evidence status | Canonical record |
|---|---|---|---|---|
| Job seekers by industry | Singaporean citizen job seekers | Six Singapore industry clusters | Public-evidence hypotheses; coverage varies | [job-seekers-by-industry.md](../../02-structured-studies/stakeholder-profiles/job-seekers-by-industry.md) |
| Job seekers by life stage and constraint | Singaporean citizen job seekers | Eight life-stage/constraint contexts | Public-evidence hypotheses; no direct validation | [job-seekers-by-life-stage-and-constraint.md](../../02-structured-studies/stakeholder-profiles/job-seekers-by-life-stage-and-constraint.md) |
| Hiring and career support | Recruiters, employers, coaches, training/support/community actors | Hiring and preparation ecosystem | Publicly stated workflows and constraints; hidden practice unknown | [hiring-and-career-support-stakeholders.md](../../02-structured-studies/stakeholder-profiles/hiring-and-career-support-stakeholders.md) |
| Platform, AI, and governance | Portals, APIs, ATS/recruitment platforms, AI, regulators, technical/operations reviewers | Data, integration, safety, and release ecosystem | Capability/constraint evidence, not proof of employer or user practice | [platform-ai-and-governance-stakeholders.md](../../02-structured-studies/stakeholder-profiles/platform-ai-and-governance-stakeholders.md) |

## Appendix E - Industry Comparison

The canonical [Singapore industry comparison](./singapore-industry-comparison.md) compares the six clusters across market context, role and credential signals, work conditions, application/interview evidence, and research gaps. It supports multi-industry ideation but does not rank sectors or establish a proven first market.

## Appendix F - Portal-Field Matrix

The canonical [portal-field matrix](../matrices/portal-field-matrix.md) distinguishes common, variable, rare-critical, unknown, provenance, identity, and freshness fields. Its counts apply only to the 36 purposively observed public surfaces and must not be presented as portal-wide or Singapore-wide prevalence.

## Appendix G - Source-Viability Summary

All classifications below are research recommendations pending the approvers named in `DEC-002`.

| Source or path | Intended use | Proposed classification | Principal condition |
|---|---|---|---|
| Candidate-entered reference and notes | Personal tracking | Proposed `approved_launch` | Governance approval, minimum data, user-confirmed freshness, and source-specific determination before clickable linking |
| Synthetic fixtures | Design, test, demo, evaluation | Proposed `approved_launch` | Clear synthetic labelling and separation from live data |
| MyCareersFuture website | Manual research | `research_only` | Public human browsing is available; outbound linking and product reuse permission remain unresolved |
| MyCareersFuture live ingestion | Automated job discovery | `unavailable` | No authorised product search or feed path has been confirmed |
| Careers@Gov website | Manual public-service research | `research_only` | Public human browsing is available; outbound linking and reproduction permission remain unresolved |
| Careers@Gov live ingestion | Automated public-sector discovery | `unavailable` | No public feed has been found and source permission is required |
| JobStreet, Indeed, and LinkedIn website automation | Job discovery | `scraper_prohibited` for the reviewed paths | Reviewed terms restrict the intended automation |
| SEEK, Indeed Job Sync, and LinkedIn Talent integrations | Posting/apply/status or partner workflows | `partner_gated` | Partner approval, contracts, credentials, and intended-use fit |
| Adzuna Ads API | Candidate-side search evaluation | `experimental` | Organisational validation, licence, retention, and Singapore quality |
| Jooble REST API | Candidate-side search evaluation | `experimental` | Written cost, rights, limits, attribution, retention, and Singapore-quality clarification |
| data.gov.sg/MOM and analytical sources | Aggregate market context | `market_analysis_only` | Attribution, licensing, API limits, population/date labels; not individual recommendations |
| Google Indexing API | Publishing owned job pages | `research_only` | It is a publisher notification API, not job retrieval |

Detailed source cards are indexed in [source-viability-cards](../../02-structured-studies/source-viability-cards/README.md), and the exact recommendation is in [`DEC-002`](../decision-inputs/dec-002-source-policy.md).

## Appendix H - Technical-Readiness Detail

The [technical-readiness and evaluation study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) is the canonical technical audit. Before a design or build commitment relies on a source adapter, the project needs an approved access path; a versioned record/provenance contract; deterministic synthetic or permission-cleared fixtures; search-to-detail identity assertions; semantic quality metrics by industry; pinned dependencies; network-free CI; privacy/security/accessibility tests; observable degraded modes; and release evidence. The existing 31 passing tests and 33-adapter dry-run are a test foothold and inventory check, not a production-readiness gate.

## Appendix I - Glossary and Abbreviations

| Term | Definition | Usage note |
|---|---|---|
| ATS | Applicant tracking system used to receive, organise, route, search, or support review of candidate applications. | Employer configuration varies; do not imply one universal score or rule. |
| PMET | Professionals, managers, executives, and technicians, a Singapore labour-market grouping. | Use only where the source uses or clearly maps to the term; do not make it the default candidate context. |
| Provenance | Information showing where a record or field came from, when it was observed, and how it was transformed. | Distinguish source facts, normalisation, candidate input, model output, and unknowns. |
| `approved_launch` | Use-specific classification indicating that permission, attribution, freshness, identity, retention, rate limits, quality, and degradation have been approved for the stated launch use. | A public page, adapter, key, or free tier is insufficient. Proposed classifications in this report are not approvals. |
| `research_only` | Source may support desk research or manual investigation but not live product ingestion for the assessed use. | Any new use requires reassessment. |
| `partner_gated` | A legitimate path requires partnership, onboarding, contract, credentials, or commercial approval. | Do not treat documentation availability as open access. |
| Explicit unknown | A required fact that was not present, not observed, unavailable, contradictory, or not established. | Preserve the reason; do not silently infer or model-fill it. |
| Candidate-confirmed `Applied` | Application state established by the candidate's deliberate confirmation or a trustworthy submission receipt. | Save, track, redirect, or AI output must not set this state. |
| Degraded mode | Visible, safe behaviour when a source, provider, feature, or fresh record is unavailable. | Keep candidate-owned data usable and never substitute a hidden scraper or stale claim. |

## Appendix J - Decision Traceability

| Evidence | Finding | Recommendation | Decision | Approval status |
|---|---|---|---|---|
| Market map, industry comparison, stakeholder profiles, coverage and gaps | Cross-industry workflow friction is plausible; no proven first segment | Narrow to a role-reference comparison/planning hypothesis | [`DEC-001`](../decision-inputs/dec-001-segment-and-problem.md) | Ready for governance review; not approved |
| Terms review, source cards, API scan, portal matrix, adapter study | Public visibility and executability do not create a launch source | No automated live discovery; source-independent concept | [`DEC-002`](../decision-inputs/dec-002-source-policy.md) | Ready for governance review; source and privacy/legal approval required |
| Listing, application, resume/ATS, interview, safety, and technical findings | A small human-controlled workflow is supportable without a resume or AI | Candidate-entered comparison and planning; safe task measures | [`DEC-003`](../decision-inputs/dec-003-mvp-boundary.md) | Ready for governance review; not approved |
| PDPA evidence, data-boundary study, provider controls, security findings | Data can be minimized and every use must have a purpose | Defer sensitive/resume data until lifecycle approval | [`DEC-004`](../decision-inputs/dec-004-data-consent-retention.md) | Ready for governance review; privacy/legal approval required |
| AI evidence, time ledger, provider review, grounding/effectiveness findings | AI use cases exist but benefit is unproven and risk is material | Non-AI essential path; later bounded, measured experiments | [`DEC-005`](../decision-inputs/dec-005-ai-boundary.md) | Ready for product-owner decision after privacy, security, quality, and technical consultation; later pilot sign-offs remain separate |

---

# Report Completion Checklist

## Content Completion

- [x] Every population placeholder instruction has been replaced or deliberately retained with an explanation.
- [x] Executive summary agrees with the detailed findings and recommendations.
- [x] All 30 report sections have been populated or marked not applicable with justification.
- [x] Appendices link to canonical records rather than creating conflicting evidence copies.

## Evidence and Claim Quality

- [x] Every material claim has a direct evidence link.
- [x] Evidence, interpretation, hypothesis, recommendation, and decision are distinguishable.
- [x] Statistics identify date, population, source, and relevant limitations.
- [x] Singaporean-citizen claims are not inferred silently from resident or total-workforce data.
- [x] Listing-sample claims remain limited to the purposive sample.
- [x] No hiring, interview, offer, ATS-pass, or employment-outcome probability is implied.

## Governance and Safety

- [x] Source classifications are use-specific and do not imply approval before sign-off.
- [x] Personal-data, consent, retention, AI, accessibility, security, and legal boundaries are represented accurately.
- [x] Candidate control over resume changes, messages, submissions, and application status is preserved.
- [ ] Named owners and required approvers are recorded for every decision.
- [x] Remaining gaps and stop conditions are visible.

## Editorial and Repository Validation

- [x] Heading hierarchy, terminology, tables, and callout labels are consistent.
- [x] Local Markdown links resolve.
- [x] Document IDs are unique.
- [x] No sensitive personal or operational data is stored in the report.
- [x] `git diff --check` passes.
- [x] Cross-functional research-editorial reviewers have recorded their outcome.
- [x] `content-status` and report status reflect the completed review state.
