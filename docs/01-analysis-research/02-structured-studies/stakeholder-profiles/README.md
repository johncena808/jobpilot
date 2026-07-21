# Stakeholder Profiles

Use this study to build explicit, public-evidence stakeholder profiles for the Singapore job-seeking system. Target-user profiles are for Singaporean citizens. Other profiles describe system stakeholders that affect the product boundary. These profiles are not interview-derived personas. They must cite public evidence, state what is known, and preserve what remains unknown.

## Required Profile Groups

| Profile group | Required detail |
|---|---|
| Singaporean citizen job seekers by industry cluster | Goals, constraints, search workflow, application burden, resume and interview needs, skills signals, trust concerns, accessibility needs, decision points, and evidence gaps. |
| Singaporean citizen job seekers by life stage and constraint | Fresh graduate, mid-career switcher, unemployed, employed passive seeker, return-to-work, caregiver, mature-worker, and accessibility needs where public evidence supports distinction. |
| Recruiters and talent-acquisition specialists | Screening workflow, candidate information needs, shortlisting/rejection signals, communication constraints, volume pressure, ATS/tool claims, and unknowns. |
| Employers and hiring managers | Skills in demand, role-definition needs, stated criteria, application-route expectations, assessment/interview patterns, salary/work-arrangement signals, and constraints. |
| Career coaches and employment-support advisors | Advice patterns, candidate-readiness signals, resume/interview guidance, coaching workflow, escalation points, ethical boundaries, and unsupported claims. |
| Training providers, career offices, mentors, and professional communities | Upskilling pathways, graduate/career transition support, credential signals, employability guidance, networking channels, and unsupported outcome claims. |
| Job portal, API, and source owners | Source legitimacy, data fields, access model, free/paid/partner status, freshness, attribution, rate limits, operational constraints, and source-owner terms. |
| ATS and recruitment platform providers | Candidate data flow, recruiter tooling, integration constraints, apply/status concepts, screening claims, and configuration unknowns. |
| AI providers and AI tooling vendors | Model/API boundaries, data-use policies, pricing, privacy constraints, prompt/output risks, factual-support needs, review burden, and evaluation requirements. |
| Governance, compliance, accessibility, security, quality, and operations stakeholders | Data minimisation, consent, retention, accessible behaviour, failure/degradation, monitoring, support, release evidence, and compliance constraints. |

## Job-Seeker Industry Lenses

Create separate profiles where evidence supports meaningful differences:

- financial services, business, and professional services;
- healthcare, education, and social services;
- retail, hospitality, food services, and customer operations;
- transport, logistics, manufacturing, and built environment;
- technology and digital roles;
- public-sector, community-facing, and regulated roles.

## Job-Seeker Life-Stage and Constraint Lenses

Create separate lenses only where public evidence supports the distinction:

- fresh graduates and early-career job seekers;
- mid-career switchers;
- unemployed or actively searching job seekers;
- currently employed passive seekers;
- return-to-work candidates;
- caregivers;
- mature workers;
- job seekers with accessibility needs;
- Singaporean citizen eligibility-sensitive cases where role or sector rules make eligibility visible and relevant.

Non-citizen, PR, work-pass, sponsorship, and quota evidence can be recorded only as context, contrast, source limitation, or employer-eligibility signal. It must not be used as target-user evidence.

## Platform, AI, and Governance Lenses

These profiles may not be primary users, but they shape whether JobPilot can operate safely:

- job portal operators;
- job-source API/feed and aggregator providers;
- ATS and recruitment platform providers;
- AI model/API providers and AI job-search tooling vendors;
- privacy, legal, accessibility, security, QA, CI/CD, SRE, support, and product-operations stakeholders.

## Profile Rules

- Use [stakeholder-profile.md](../../../_templates/stakeholder-profile.md).
- Cite at least two public sources for each major assertion.
- Record `unknown` rather than inventing private workflow or hidden decision criteria.
- Do not store personal profiles, resumes, contact details, or direct personal anecdotes in Git.
- Link user/market profile findings into `DEC-001` before using them for scope.
- Link source-owner, ATS, AI, and governance profile findings into `DEC-002`, `DEC-004`, or `DEC-005` where they affect source, data, or AI boundaries.

## Completed Desk-Research Profiles

- [Job seekers by industry cluster](./job-seekers-by-industry.md)
- [Job seekers by life stage and constraint](./job-seekers-by-life-stage-and-constraint.md)
- [Hiring and career-support stakeholders](./hiring-and-career-support-stakeholders.md)
- [Platform, AI, data, and governance stakeholders](./platform-ai-and-governance-stakeholders.md)

These are evidence lenses rather than fictional personas. `Hypothesis` sections are inputs to later evaluation and do not approve features.
