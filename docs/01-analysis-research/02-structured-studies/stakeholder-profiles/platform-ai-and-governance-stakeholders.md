---
id: STUDY-STAKE-PLATFORM-001
status: researched
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../job-source-api-and-feed-review/README.md
  - ../data-provenance-quality-and-safety/README.md
  - ../../04-synthesis-and-decision-inputs/dec-002-source-policy.md
  - ../../04-synthesis-and-decision-inputs/dec-004-data-consent-retention.md
  - ../../04-synthesis-and-decision-inputs/dec-005-ai-boundary.md
---

# Platform, AI, Data, and Governance Stakeholders

## Boundary

These profiles capture system interests and constraints. They do not approve any source, integration, AI provider, automated action, data transfer, or production design. Source/provider details must be verified in their owning studies and again before implementation because terms, interfaces, models, pricing, and policies change.

## 1. Job Portal, API, Feed, and Source Owners

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | Government portals, employer career sites, commercial portals, aggregators, and authorised API/feed providers |
| Target-user profile? | No; source and handoff stakeholder |
| Evidence basis | Public portal/help/terms/API material and Singapore fair-advertising context |
| Primary label | `documented_practice`; provider suitability remains `hypothesis` until source review |

### Goals, Workflow, and Information Needs

Source owners publish or distribute vacancies, help job seekers discover roles, route applications, manage employer accounts, maintain freshness, and protect their data/services. Government job portals also support labour-market transparency and public-service recruitment.

They need:

- authorised access consistent with terms, robots/access controls, credentials, rate limits, and commercial arrangements;
- correct attribution, canonical links, provenance, freshness, deletion/expiry, and duplicate handling;
- distinction among live search, labour-market analytics, employer posting, application handoff, and partner integration;
- secure handling of user accounts, candidate data, and application state;
- operational controls for changed schemas, source outages, blocked access, and stale content.

### Constraints and Trust Boundaries

- Public browsing does not imply permission to scrape, republish, persist, or automate applications.
- A free key or research tier does not imply production or commercial use.
- MyCareersFuture's FCF role does not make every listing a citizen-only role or an unrestricted product data source.
- JobPilot must link to the source of truth and must not represent “tracked” as “applied.”

### What JobPilot Might Help With

`hypothesis`: attributable discovery, comparison, and user-controlled handoff could send informed candidates to canonical sources. Source-owner benefit and permission are unvalidated.

### Sources and Limitations

- [MOM Fair Consideration Framework](https://www.mom.gov.sg/employment-practices/fair-consideration-framework) - explains MyCareersFuture advertising context; not an API licence.
- [Careers@Gov](https://www.careers.gov.sg/) - official public-sector discovery surface; public availability is not reuse permission.
- [Job source/API review](../job-source-api-and-feed-review/README.md) - internal research index; classifications require provider-specific evidence.

## 2. ATS and Recruitment-Platform Providers

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | Applicant-tracking, recruitment-workflow, assessment, scheduling, and candidate-relationship platforms |
| Target-user profile? | No; workflow and data-processing stakeholder |
| Evidence basis | Public application workflows, PDPC employment guidance, and provider documentation studied elsewhere |
| Primary label | `cross_source_pattern`; employer configuration is `unknown` |

### Goals, Workflow, and Information Needs

ATS and recruitment platforms receive candidate/application data, support configurable forms and statuses, route work among recruiters/hiring managers, integrate assessments or communication, and enforce customer-specific workflow. A public application may move from portal discovery to an employer ATS, requiring repeated data entry and a separate account.

They need:

- structured, valid, consent-compatible candidate data;
- secure identity/account and document handling;
- configurable requisitions, stages, forms, status, and retention;
- integration contracts, field mappings, idempotency, audit, and error recovery;
- accessibility and clear failure/status behaviour for candidate-facing surfaces.

### Constraints and Trust Boundaries

- There is no universal ATS parser, score, keyword threshold, or stage model.
- Vendor claims do not establish how a specific employer configures screening or evaluates a candidate.
- JobPilot must not submit to an ATS, create an account, answer screening questions, or claim completion without explicit user action and an authorised integration.
- Applicant data may include highly consequential identity, contact, history, salary, eligibility, and sensitive information.

### What JobPilot Might Help With

`hypothesis`: user-approved reuse of verified facts and a clear application checklist could reduce re-entry burden. Direct ATS integration is not approved and would require provider, employer, security, privacy, accessibility, and reliability validation.

### Sources and Limitations

- [PDPC selected-topics guidance](https://www.pdpc.gov.sg/guidelines-and-consultation/2020/02/advisory-guidelines-on-the-personal-data-protection-act-for-selected-topics) - recruitment data context, not ATS architecture.
- [PDPC job-applicant templates](https://www.pdpc.gov.sg/help-and-resources/2019/06/sample-clauses-and-templates-for-employees-and-job-applicants) - examples of applicant data categories; not a collection checklist for JobPilot.
- Public employer and provider workflows must be catalogued in the application and ATS studies before any design claim.

## 3. AI Model/API Providers and AI Job-Search Tool Vendors

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | Model/API providers, hosting/inference providers, AI evaluation/safety services, and AI-enabled job-search vendors |
| Target-user profile? | No; processor, technology, and risk stakeholder |
| Evidence basis | Singapore AI governance and personal-data guidance plus provider-specific policies studied separately |
| Primary label | `documented_practice` for governance; any JobPilot capability remains `hypothesis` |

### Goals, Workflow, and Information Needs

AI providers deliver models or tools, publish capability and safety material, meter usage, process prompts/outputs, and change model versions. Their integration interests include supported data types, retention and training policy, region/cross-border processing, access controls, evaluation, abuse prevention, incident handling, and commercial terms.

For JobPilot, provider review must cover:

- whether prompts, files, logs, and outputs are retained or used for training;
- processing location, subprocessors, access, deletion, and contractual controls;
- model/version change, availability, latency, cost, rate limits, and fallback;
- factuality, citation, bias, privacy leakage, prompt injection, harmful content, and evaluation;
- whether the provider supports human-review checkpoints and bounded tool access.

### Constraints and Trust Boundaries

Singapore's AI governance material emphasises explainability, transparency, fairness, human-centricity, accountability, testing, and data governance. The 2026 Agentic AI framework specifically warns about sensitive-data/tool access, erroneous or unauthorised action, automation bias, and the need for meaningful human control.

JobPilot must not let an AI system submit applications, message people, alter resumes, infer protected characteristics, fabricate achievements, or make hiring-likelihood claims. Model output is a draft or analysis requiring evidence and user review, never the source of a personal fact.

### What JobPilot Might Help With

`hypothesis`: bounded AI could explain job text, extract fields with provenance, identify questions, or draft evidence-linked changes. Every use needs a non-AI fallback, confidence/uncertainty, evaluation, and deliberate approval.

### Sources and Limitations

- [IMDA Model AI Governance Framework for Agentic AI](https://www.imda.gov.sg/resources/press-releases-factsheets-and-speeches/press-releases/2026/new-model-ai-governance-framework-for-agentic-ai), published 22 January 2026 - governance guidance, not product approval.
- [IMDA AI Verify and model-governance resources](https://www.imda.gov.sg/how-we-can-help/ai-verify) - evaluation and governance ecosystem; JobPilot still requires use-case tests.
- [PDPC AI personal-data guidance](https://www.pdpc.gov.sg/news-and-events/announcements/2024/03/advisory-guidelines-on-use-of-personal-data-in-ai-recommendation-and-decision-systems-now-available) - data-protection guidance, not legal approval of recruitment automation.

## 4. Privacy, Legal, Fairness, Security, and Compliance Stakeholders

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | Data-protection, legal/compliance, fair-employment, security, risk, and audit owners |
| Target-user profile? | No; governance stakeholder |
| Evidence basis | PDPC, MOM, IMDA, source terms, and internal governance |
| Primary label | `documented_practice` |

### Goals, Workflow, and Information Needs

These stakeholders ensure JobPilot has an explicit purpose and lawful/ethical boundary for collection, processing, retention, provider transfer, source access, AI use, and external action. They need a data inventory, purpose and necessity, consent/notification basis, retention/deletion, access controls, incident handling, auditability, vendor/source review, fair-employment risk assessment, and user rights/support.

### Key Public Constraints

- PDPA provides a baseline for personal-data protection and requires purpose, notification, appropriate consent or applicable exception, protection, retention limits, transfer controls, access/correction, and accountability as relevant.
- PDPC notes that a job applicant generally need not provide NRIC at application unless law requires it.
- Recruitment agencies and employers have their own responsibilities; JobPilot cannot assume their purpose automatically extends to JobPilot's collection or AI processing.
- Fair-employment principles prohibit using non-job-related characteristics such as age, sex, nationality, or race in candidate consideration.

### Trust Boundaries

Minimise personal data; keep resume facts distinct from inferred data; do not store sensitive support/accommodation details by default; provide clear deletion/export/control; never infer or score protected traits; maintain source and model audit trails without logging unnecessary personal content.

### Sources and Limitations

- [PDPC PDPA overview](https://www.pdpc.gov.sg/overview-of-pdpa/the-legislation/personal-data-protection-act) and [data-protection obligations](https://www.pdpc.gov.sg/overview-of-pdpa/the-legislation/personal-data-protection-act/data-protection-obligations) - baseline guidance, not legal advice.
- [PDPC work and job applications](https://www.pdpc.gov.sg/individual/individual-components/work) - NRIC/application distinction.
- [MOM Fair Consideration Framework](https://www.mom.gov.sg/employment-practices/fair-consideration-framework) - fair-employment context.

## 5. Accessibility and Inclusive-Employment Stakeholders

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | People with disabilities and caregivers as experts in their own needs, accessibility specialists, job coaches, inclusive employers, and support organisations |
| Target-user profile? | Citizens within this group are target users; organisations/specialists are system stakeholders |
| Evidence basis | SG Enable and Singapore Digital Service Standards |
| Primary label | `documented_practice`; individual needs remain `unknown` until voluntarily stated |

### Goals, Workflow, and Information Needs

Stakeholders seek accessible discovery, applications, assessments, workplaces, and support without stereotyping or forced disclosure. SG Enable's public employment ecosystem includes job placement, job coaching, employer advice, workplace modification, job redesign, and post-placement support. The Digital Service Standards provide a strong Singapore benchmark for understandable, perceivable, operable, and robust digital interaction.

### Constraints and Trust Boundaries

- Disability, diagnosis, care, health, and accommodation data are sensitive and must be user-controlled and purpose-limited.
- Interface compliance alone does not make a role, assessment, commute, or workplace accessible.
- JobPilot must not infer capability or match quality from disability-related information.
- Keyboard access, semantic structure, text alternatives, clear errors, consistent help, sufficient time, and assistive-technology compatibility should be release gates.

### Sources and Limitations

- [SG Enable inclusive employment](https://www.sgenable.sg/your-first-stop/hiring-employment) and [employer support](https://www.sgenable.sg/your-first-stop/hiring-employment/employers/employ) - ecosystem description, not individual outcome evidence.
- [Singapore Digital Service Standards](https://info.standards.tech.gov.sg/control-catalog/dss/) - mandatory government standard and strong local benchmark; not asserted as JobPilot's legal classification.

## 6. Product Operations, Support, QA, CI/CD, and Reliability Stakeholders

### Profile Boundary

| Field | Value |
|---|---|
| Stakeholder group | Product operations, customer support, QA/test, security operations, data operations, CI/CD, SRE, and incident owners |
| Target-user profile? | No; operational stakeholder |
| Evidence basis | Singapore Digital Service Standards, source/model variability, and JobPilot guardrails |
| Primary label | `cross_source_pattern` and internal governance requirement |

### Goals and Information Needs

These stakeholders need reproducible quality, safe releases, observable source/model health, user support, and recovery without exposing candidate data. Required concerns include:

- source freshness, schema drift, duplicates, expiry, attribution, and blocked access;
- extraction/model accuracy by industry, document type, and accessibility path;
- regression, contract, integration, accessibility, security, privacy, and human-control tests;
- feature flags, provider/source disablement, rollback, graceful degradation, backup/export/deletion, and incident response;
- user-visible status and correction pathways;
- redacted telemetry, retention, role-based access, and audit.

### Trust Boundaries

- A source or AI outage must degrade to transparent manual workflows, not silent stale data or unreviewed substitution.
- Tests and logs should use synthetic or minimised data unless a governed need exists.
- Release success is task quality, provenance, safety, accessibility, and recovery—not application volume or autonomous actions.

### Sources and Limitations

- [Singapore Digital Service Standards](https://info.standards.tech.gov.sg/control-catalog/dss/) - local benchmark for performance, reliability, usability, accessibility, and trust.
- [IMDA AI Verify](https://www.imda.gov.sg/how-we-can-help/ai-verify) - AI evaluation principles and tooling context; not a complete JobPilot test plan.
- [PDPC data-protection obligations](https://www.pdpc.gov.sg/overview-of-pdpa/the-legislation/personal-data-protection-act/data-protection-obligations) - data safeguards; implementation design remains future work.

## Shared Decision Implications

1. Source, ATS, and AI actors require separate approvals; technical access is never sufficient.
2. Human confirmation must sit at significant checkpoints, especially resume change, disclosure, message, application submission, and status change.
3. Provenance must cover the source listing, extracted fields, user facts, generated drafts, model/version, and user approval without retaining unnecessary personal content.
4. Accessibility, privacy, security, graceful degradation, and support are part of the product boundary, not post-build polish.
5. The first scope should remain citizen job-seeker-facing unless evidence separately supports an employer, coach, or institutional workflow.
