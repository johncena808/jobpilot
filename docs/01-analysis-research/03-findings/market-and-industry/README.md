---
id: FIND-MKT-001
status: researched
owner: research-team
last-reviewed: 2026-07-21
authority: finding
links:
  - ../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md
  - ../../02-structured-studies/stakeholder-profiles/README.md
  - ../../04-synthesis/reports/singapore-industry-comparison.md
  - ../../04-synthesis/decision-inputs/dec-001-segment-and-problem.md
---

# Market and Industry Findings

- [FIND-GAP-001 - Direct-user priority validation is not yet executable](./FIND-GAP-001-direct-user-priority-readiness.md)
- [FIND-GAP-004 - Sector profiles establish a design handover, not cross-sector validation](./FIND-GAP-004-sector-profile-library.md)

## Executive Finding

Singapore's labour market remains active but uneven. In March 2026 there were 73,300 vacancies, 1.46 vacancies per unemployed person, and citizen unemployment of 3.1%. These aggregate conditions do not mean matching is easy: demand, restructuring, experience requirements, licences, work conditions, accessibility, and hiring channels vary by sector and role.

Evidence strength: `verified_public_fact` for the market statistics; `cross_source_pattern` for the matching interpretation. See the [evidence map](../../01-public-evidence/market-and-industry/singapore-market-evidence-map.md).

## Findings

### FIND-MKT-001 - Market strength and job-seeker uncertainty coexist

Current demand exceeds the number of unemployed people in aggregate, yet hiring has become more cautious and vacancies eased from late 2025. Retrenchment remained within non-recessionary norms but was concentrated in outward-oriented sectors, and resident six-month re-entry after retrenchment was 60.7%.

- Label: `cross_source_pattern`.
- Product implication: explain freshness and uncertainty; do not promise that aggregate demand produces a suitable role or offer.
- Gap: citizen-only re-entry, search effort, and role-level outcomes.

### FIND-MKT-002 - Industry signals are mixed, not ranked

Financial Services and Health & Social Services contributed to resident employment growth in 2025. Technology-related roles remained in demand despite restructuring and lower resident Information & Communications employment. Retail/F&B showed weaker resident-employment direction even while customer-facing roles remained among top vacancies. Transportation supported recent resident gains, Manufacturing vacancies rose in 1Q 2026, and engineering roles remained in demand.

- Label: `verified_public_fact` for component signals; `cross_source_pattern` for the comparison.
- Product implication: JobPilot should show both positive and negative dated signals instead of assigning a sector-health score.
- Gap: official sector data often refer to residents, not citizens only, and do not show individual job quality or fit.

### FIND-MKT-003 - Experience and skills need structured interpretation

In 2025, 31.5% of vacancies required no prior experience, 20.2% required one year, while 51.1% of PMET vacancies required two to five years. Academic qualifications were not the main hiring determinant for 79.6% of vacancies, but specialised and regulated roles may still require qualifications or licences. Employers reported skills gaps and hard-to-fill specialised roles.

- Label: `verified_public_fact`.
- Product implication: separate experience, demonstrated skills, mandatory qualifications/licences, preferred signals, and unknowns. Do not use qualification or keyword count as a universal filter.
- Gap: how employers interpret adjacent experience and non-traditional evidence by role.

### FIND-MKT-004 - Work conditions can determine suitability

Remote-capable vacancies increased in 2025, but remote-capable does not mean remote-offered. Flexible work comprises flexi-place, flexi-time, and flexi-load, and formal requests do not guarantee approval. Location, shifts, schedule predictability, physical or on-site demands, contract, and salary can be decisive in retail, care, operations, transport, built-environment, public-service, and caregiver contexts.

- Label: `cross_source_pattern`.
- Product implication: keep work-condition fields separate and show missing data explicitly.
- Gap: listing-level completeness and whether advertised arrangements match actual team practice.

### FIND-MKT-005 - Life-stage needs overlap and must not be inferred

Public support differs for fresh graduates, involuntarily unemployed people, mid-career Singaporeans, caregivers/returners, mature workers, and people with disabilities. MOM also documents PMET and non-PMET vacancies plus assisted/local search through WSG, e2i, career centres, events, and Jobs Nearby @ CDC. These paths show that search, training, support, time, accessibility, and work-arrangement needs differ and that a self-service professional-office workflow is not universal. They do not justify demographic personas or automated inference.

- Label: `documented_practice`.
- Product implication: ask users for optional goals and constraints; minimise sensitive data; allow non-linear histories and accessible workflows.
- Gap: direct citizen-user evidence about which supports, fields, and workflows are useful.

### FIND-MKT-006 - Skills translation is useful but high-risk

SkillsFuture provides taxonomies and mobility analysis across job roles, but its 2025 report uses posting data through 2023. Employer listings, official skills frameworks, credentials, and resumes use different terms. A similarity signal cannot prove readiness, interest, salary acceptability, accessibility, or hiring likelihood.

- Label: `verified_public_fact` for the source/method; `hypothesis` for individual use.
- Product implication: every mapping needs source, date, evidence, confidence, and a user correction path.
- Gap: validated crosswalks and user/employer understanding across the six clusters.

### FIND-MKT-007 - Public-sector and regulated roles need explicit eligibility and values without scoring people

Public Service recruitment publicly emphasises competencies, experience, job alignment, assessments, and values. Specialised roles across finance, health, education, engineering, law, security, and public service may have professional, statutory, citizenship, or clearance conditions.

- Label: `documented_practice`.
- Product implication: represent stated mandatory requirements exactly, but do not infer clearance, integrity, protected traits, or eligibility.
- Gap: agency/employer-specific process and which requirements are public at discovery time.

### FIND-MKT-008 - The evidence supports a workflow problem, not an employment-outcome claim

The strongest cross-profile opportunity is accurate comparison and preparation across fragmented sources, fields, skills language, work conditions, and application channels. Desk research does not establish pain severity, willingness to use JobPilot, resume-tailoring time saved, interview rate, or employment impact.

- Label: `cross_source_pattern` for fragmentation; `hypothesis` for product value.
- Product implication: a first concept should measure task completion, correction burden, evidence quality, provenance, accessibility, and human-confirmed actions rather than application or interview volume.
- Gap: later evaluation with intended Singaporean citizen users remains required.

## Opportunity Hypotheses for Ideation, Not Approved Scope

| Opportunity hypothesis | Who may benefit | Evidence basis | Must be validated before scope |
|---|---|---|---|
| Normalise experience, salary, employment type, location, schedule, flexibility, credential, and application-route fields. | All profiles, especially caregivers and operational/on-site seekers. | Cross-industry public evidence. | Field completeness, user priority, and source permission/freshness. |
| Explain role requirements as mandatory, preferred, evidenced, adjacent, missing, or unknown. | Graduates, switchers, specialised and regulated-role seekers. | Skills/experience demand and taxonomy mismatch. | Accuracy, comprehension, correction burden, and non-discrimination. |
| Maintain a user-confirmed search/application activity record. | Active and unemployed seekers, passive seekers. | Fragmented routes and public active-search activities. | Status model, privacy, usability, and proof that it reduces effort. |
| Draft evidence-linked resume changes with explicit approval. | Users tailoring across roles or industries. | Role-specific evidence need. | Factuality, privacy, accessibility, review burden, and no automatic changes. |
| Surface missing work-condition questions before application. | Caregivers, returners, disabled users, shift/on-site workers. | FWA, inclusion, and sector evidence. | Whether questions help and whether data can be obtained legitimately. |
| Export a user-controlled brief for a career coach or support provider. | Switchers, unemployed people, graduates, returners, disabled users. | Public support workflows. | Stakeholder/user acceptance, consent, data minimisation, and no sensitive defaults. |

## Recommended DEC-001 Position

Proceed only to a narrow ideation problem statement:

> Singaporean citizens searching across Singapore job sources may need a safer way to compare role requirements and work conditions, connect them to evidence they can substantiate, and keep track of user-confirmed next steps. Public evidence supports the complexity and variation of the workflow, but not its severity or the value of a specific JobPilot solution.

Do not select an IT-only segment. Use at least one PMET/regulated or specialised context and one non-PMET/operational context in any later concept evaluation so that the data model and workflow are not silently biased toward office-based technology jobs.

## Stop Conditions

- Source data cannot retain canonical link, date, and provenance.
- Listing fields are presented as known when absent or ambiguous.
- Resident evidence is represented as citizen-only evidence.
- Skills similarity, market demand, or AI output is shown as hiring likelihood.
- JobPilot changes a resume, discloses data, sends a message, submits an application, or changes application state without deliberate confirmation.
- Accessibility, privacy, source policy, or graceful degradation is deferred outside the product boundary.
