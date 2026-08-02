---
id: SECTOR-PUBLIC-REGULATED
status: draft
owner: product-research-owner
last-reviewed: 2026-08-02
authority: synthesis
human-approval-required: true
links:
  - ../singapore-industry-comparison.md
  - ../../gaps/pending-research/GAP-004-sector-profile-template.md
  - ../../../00-research-operations/evidence-coding-guide.md
---

# Sector Profile - Public-Sector and Regulated Roles

## Profile Identity

| Field | Record |
| --- | --- |
| Profile ID and name | `SECTOR-PUBLIC-REGULATED - Public-Sector and Regulated Roles` |
| Scope boundary | Singapore Public Service, statutory-board, community-facing, public-purpose, and role-specific regulated contexts. This does not treat the Public Service as a uniform employer or assert that any public, community, security-sensitive, or regulated role shares the same eligibility, clearance, assessment, work arrangement, or professional-registration rule. |
| Related clusters and overlaps | Public-sector digital roles may also use `SECTOR-TECH-DIGITAL`; public-finance/regulatory roles may also use `SECTOR-FINANCE-PROFESSIONAL`; regulated healthcare, education, engineering, and social-service roles require their own role-specific source review. |
| Evidence coverage | Current Public Service Division, Careers@Gov, and Ministry of Health sources for Singapore, retrieved 2026-08-02. MOH professional-board evidence is an example of a role-specific regulated setting, not a rule for all public-sector jobs. |
| Status and reviewer | `draft`; requires accountable product-research and public-service/regulatory subject-matter review before any design-ready use. |

## Role Ecosystem

**Sourced fact (`verified_public_fact`):** Careers@Gov describes the Singapore Public Service as spanning 16 ministries and more than 50 statutory boards. PSD states that agencies are guided to specify skills and competencies in recruitment advertisements and, where relevant, make the need for specific qualifications clear; candidates may face case studies or practical tasks. This supports agency- and role-specific capture, not a universal screening formula. [Careers@Gov](https://www.careers.gov.sg/who-we-are/the-singapore-public-service/), [PSD skills-based recruitment](https://www.psd.gov.sg/newsroom/academic-qualifications-and-skills-based-recruitment-in-the-public-service/)

**Sourced fact (`verified_public_fact`):** MOH states that registration and regulation of certain healthcare professions are managed by professional boards and that individuals wishing to practise the listed professions must obtain registration and a practising certificate from the relevant board. This is a defined professional-practice rule, not a requirement for every public-service or community-facing role. [MOH healthcare-professionals regulation](https://www.moh.gov.sg/others/health-regulation/healthcare-professionals-regulation/)

**Hypothesis:** Job capture should retain agency, function, public-purpose context, closing date, stated competency, professional requirement, and process wording without transforming values, integrity, citizenship, or clearance language into a score.

## Terminology and Evidence Map

| Term or phrase | Sector meaning and context | Source and evidence label | Possible cross-sector ambiguity | Candidate evidence type | Design implication |
| --- | --- | --- | --- | --- | --- |
| `Public Service` | Careers@Gov describes the Singapore Public Service as 16 ministries and more than 50 statutory boards. | [Careers@Gov](https://www.careers.gov.sg/who-we-are/the-singapore-public-service/), `verified_public_fact` | It is not one employer, one role family, or one recruitment process. | Candidate-confirmed agency/function experience or self-described public-purpose work. | Keep agency and function as separate source fields; do not use only a sector tag. |
| `ministry` / `statutory board` | Organisational contexts named by Careers@Gov. | [Careers@Gov](https://www.careers.gov.sg/who-we-are/the-singapore-public-service/), `verified_public_fact` | An employer can be public-purpose without being either, and a statutory-board role can be operational, professional, technical, or corporate. | Source-stated employer; candidate may manually describe context. | Preserve organisational form as source wording, not a proxy for conditions or eligibility. |
| `competency-based framework` / `skills and competencies` | PSD says the Public Service uses a competency-based framework to guide key employment decisions and agencies are guided to specify skills and competencies in advertisements. | [PSD skills-based recruitment](https://www.psd.gov.sg/newsroom/academic-qualifications-and-skills-based-recruitment-in-the-public-service/), `verified_public_fact` | A competency reference is not a universal rubric, personality assessment, or proof that a candidate has the competency. | Candidate's factual work, project, service, training, or self-described skill evidence. | Map only the source-stated competency to candidate-confirmed evidence; preserve unknown and no-score states. |
| `case study` / `practical task` | PSD names these as assessments candidates may be put through. | [PSD skills-based recruitment](https://www.psd.gov.sg/newsroom/academic-qualifications-and-skills-based-recruitment-in-the-public-service/), `documented_practice` | May also occur in private, technology, consulting, or regulated-profession recruitment. | Candidate may record a preparation preference or a past experience only if later approved. | Treat an assessment as listing/process-specific; do not predict one from agency or role. |
| `professional board`, `registration`, `practising certificate` | MOH's terms for specified regulated healthcare professions. | [MOH healthcare-professionals regulation](https://www.moh.gov.sg/others/health-regulation/healthcare-professionals-regulation/), `verified_public_fact` | Not every community, health-adjacent, or public-service job is a regulated profession; different boards and statutes have distinct conditions. | A candidate's self-described registration reference only; no collection or validation is authorised. | Capture exact named board/statute/requirement if the source states it; do not generalise. |
| `public purpose`, `community-facing`, `security-sensitive`, `regulated` | Focused profile context labels, not standardised eligibility categories. | Profile scope, `hypothesis` | A community-facing role may be public or private; a regulated job may be outside public service; `security` may mean physical, cyber, or clearance. | Candidate-confirmed role context and preference. | Do not automatically assign these labels; require source evidence and candidate correction. |

## Source-Stated Job Constraints

| Constraint or field | Why it may matter in this profile | Example source wording | Capture rule | If absent or ambiguous |
| --- | --- | --- | --- | --- |
| Stated skills, competencies, and qualifications | PSD says agencies are guided to state skills and competencies and clearly indicate the relevance of a specific qualification when required. | "specify skills and competencies" and "their relevance should be indicated clearly" in [PSD's 2025 reply](https://www.psd.gov.sg/newsroom/academic-qualifications-and-skills-based-recruitment-in-the-public-service/). `verified_public_fact` | Preserve each job source's requirement wording and any stated mandatory/preferred distinction. | `unseparated` or `not stated`; do not create a requirement type or assess equivalence. |
| Assessment process | PSD says candidates may be put through case studies and practical tasks. | "may be put through assessments such as case studies and practical tasks" in [PSD's 2025 reply](https://www.psd.gov.sg/newsroom/academic-qualifications-and-skills-based-recruitment-in-the-public-service/). `documented_practice` | Record a named assessment only when a source explicitly states it. | `not stated`; no prediction by agency, title, or seniority. |
| Professional registration and practising certificate | MOH's rule applies to the listed healthcare professions under their respective professional boards. | "must apply to be granted registration and obtain a practising certificate" in [MOH's regulation page](https://www.moh.gov.sg/others/health-regulation/healthcare-professionals-regulation/). `verified_public_fact` | Preserve named profession, board, and source scope; direct the candidate to the authority rather than interpret the rule. | `not assessed`; no claim about recognised qualification, standing, or registration outcome. |
| Citizenship, security, clearance, medical/physical, language, safeguarding, location, or work arrangement | These may be material in individual roles, but no reviewed source establishes a common rule for this broad profile. | No universal source wording found in this desk-research pass. `unverified_claim` | Capture only exact listing wording and source date. | `not stated`; do not infer a personal characteristic, eligibility, or accommodation need. |

## Candidate Evidence and Matching Boundary

**Hypothesis:** Candidate-controlled evidence categories may include factual work history, project or programme delivery, service or stakeholder examples, training, and self-described skills. For a source-stated professional condition, a future approved design could only record that a candidate wishes to consider it; it must not store, verify, or interpret registration, licence, clearance, health, background, citizenship, or other sensitive status without an explicit approved decision.

JobPilot must not infer values alignment, integrity, motivation, public-service suitability, citizenship eligibility, security clearance, physical fitness, professional standing, safeguarding clearance, accommodation need, or likelihood of selection. A public-purpose or regulated title is not evidence of any of those facts.

## Cross-Sector Ambiguities

| Ambiguity | Boundary to preserve |
| --- | --- |
| `public service` / `public sector` | May refer to ministries, statutory boards, public healthcare, public education, outsourced services, or public-facing private organisations. Preserve source organisation and function. |
| `regulatory` / `compliance` | May mean a regulator's role, an internal compliance role, a licensed professional duty, data/privacy compliance, safety, or quality assurance. |
| `security` | May describe physical security, cybersecurity, information handling, operational safety, or a clearance condition. No automatic connection is valid. |
| `community` / `service delivery` | May describe social services, municipal service, customer service, outreach, healthcare, education, or commercial services. |
| `officer` / `executive` | These are broad title terms that occur across public and private employers and do not establish grade, authority, or eligibility. |

## Design Implications

| Workflow area | Shared core | Profile-specific extension | Candidate control and fallback |
| --- | --- | --- | --- |
| Profile capture | Candidate-entered work history, projects, and self-described skills. | Optional agency/function context and source-stated competency wording, held separately from candidate evidence. | Manual review; no sensitive-status collection, verification, or inference. |
| Job capture | Source, employer, title, closing date, location, employment type, requirements, and route. | Agency, organisational form, public-purpose context, explicit assessment, named board, or statutory requirement only when stated. | Original source text plus `not stated`/`unseparated` states. |
| Matching explanation | Requirement-to-evidence comparison. | Source-stated competency can be compared with candidate-confirmed factual examples. | No values, integrity, citizenship, clearance, or professional-standing score. |
| Preferences and planning | Candidate chooses comparison and planning fields. | Candidate may flag a public-purpose, agency, closing-date, assessment, or work-arrangement preference. | Preferences do not establish selection criteria or eligibility. |
| Accessibility | Shared accessible interaction and manual route. | Expose source-stated site, schedule, or role conditions without inferring needs or fitness. | Candidate decides what to consider; undisclosed conditions remain unknown. |

## Evidence Limits and Review

- Current sources support the Public Service's organisational breadth, competency-based recruitment guidance, possible assessment examples, and specific healthcare professional-board rules. `verified_public_fact`
- Agency-specific processes, clearance, citizenship, physical, language, safeguarding, accessibility, and work-arrangement requirements are not generalised by these sources. `unverified_claim`
- The MOH evidence must not be used to interpret or predict conditions for non-healthcare roles, even inside a public-sector employer. `verified_public_fact`
- Refresh when Careers@Gov or PSD materially changes recruitment guidance, when a cited professional board/Ministry changes its requirements, or before any product decision normalises a regulated or public-service term.
- Required reviewer before design-ready classification: named product-research owner plus accountable Singapore public-service and role-specific regulatory reviewers. No approval is recorded.
