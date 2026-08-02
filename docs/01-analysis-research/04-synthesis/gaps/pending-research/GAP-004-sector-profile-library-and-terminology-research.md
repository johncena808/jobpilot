---
id: PENDING-RESEARCH-GAP-004
status: planned
owner: product-research-owner
last-reviewed: 2026-08-02
authority: plan
human-approval-required: true
links:
  - ../evidence-gaps.md
  - ./README.md
  - ./GAP-004-sector-profile-template.md
  - ../../../03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../reports/singapore-industry-comparison.md
  - ../../reports/sector-profile-library/README.md
  - ../../../02-structured-studies/stakeholder-profiles/job-seekers-by-industry.md
  - ../../../../02-ideation-scope/01-opportunities/problem-to-idea-map.md
  - ../../../../02-ideation-scope/02-ideas/IDEA-016-sector-contextual-role-matching.md
---

# GAP-004 - Sector-Profile Library and Terminology Research

## Research Question

What sector-specific vocabulary, role context, evidence types, constraints,
and workflow differences must the design phase understand so that JobPilot has
a safe shared core without defaulting to a software-engineering or office-job
journey?

## Intended Design-Handover Outcome

Produce a versioned sector-profile library. Each profile must give design a
reviewable view of the role ecosystem, terminology, job-posting language,
candidate evidence, material constraints, and explicit unknowns for one sector
or role family. Use the companion [sector-profile template](./GAP-004-sector-profile-template.md)
for every profile.

The library is a design input, not a universal skills taxonomy, industry
ranking, eligibility engine, or employer-decision model. A profile describes
how terms and constraints may need to be represented; it must not claim that a
candidate is suitable, eligible, safe, or likely to be hired.

## Initial Coverage Plan

Start from the repository's six evidence clusters, then create focused sector
profiles where terminology or constraints materially differ:

| Research cluster | Initial focused profiles |
| --- | --- |
| Technology and digital roles | IT, software, data, infrastructure, security, product, design, and digital operations. |
| Financial, business, and professional services | Finance, audit, risk, compliance, advisory, operations, and professional services. |
| Healthcare, education, and social services | Clinical, nursing, allied health, care, education, social service, administrative, and support roles. |
| Retail, hospitality, food services, and customer operations | Culinary, F&B, hospitality, retail, customer service, outlet, and contact-centre operations. |
| Transport, logistics, manufacturing, and built environment | Aviation and airport operations, engineering, logistics, transport, warehousing, manufacturing, maintenance, production, quality, and built-environment roles. |
| Public-sector, community-facing, and regulated roles | Government, public service, statutory-board, community-facing, security-sensitive, and other regulated roles. |

The first pass does not assert that each profile is internally uniform. A role
such as aviation engineering, healthcare logistics, public-sector digital, or
financial technology may require more than one profile. Capture this overlap
instead of forcing a single label.

## Proposed Method

1. Establish a profile scope using the existing six-cluster comparison and
   identify where a focused profile is necessary because vocabulary, evidence,
   constraints, or job-search workflow differ materially.
2. Gather current, attributable evidence from official regulators, sector
   bodies, competency frameworks, public employers, training or licensing
   authorities, and carefully labelled job-posting samples. Record source date,
   geography, population, evidence strength, and limitation.
3. Extract role-family terms, acronyms, skills, tools, credentials, licences,
   work-condition language, assessment terminology, and source-stated
   eligibility language. Preserve source wording and context.
4. Map each term to its sector meaning, possible ambiguity, evidence type, and
   design implication. Do not treat a word match as proof of a transferable
   skill or equivalent qualification.
5. Identify the job fields that are shared across sectors and the extensions
   that need source-stated representation, such as shift/on-call, site,
   safety, registration, portfolio, clearance, variable pay, equipment,
   language, travel, accessibility, or caregiving constraints.
6. Use contrasting candidate scenarios to test the profile with the job
   capture, preference, matching, and application-planning concepts. Include
   at least one operational/non-PMET context and one specialised, regulated,
   or PMET context.
7. Publish profiles and a cross-profile comparison with explicit unknowns,
   conflicting terminology, and proposed design questions. Obtain the relevant
   human and subject-matter review before treating a profile as design-ready.

## Required Profile Content

- Sector boundary, role families, and overlap with other profiles.
- Sourced terminology, acronyms, tools, skills, credentials, and job-language
  patterns, each with context and evidence label.
- Candidate evidence types that can be recorded without inventing equivalence:
  work history, project, portfolio, licence, certification, registration,
  training, operational exposure, or self-described skill.
- Source-stated role constraints and work conditions that JobPilot should make
  visible, versus details that remain `not stated`, `not assessed`, or outside
  product inference.
- Sector-specific ambiguity and terms that mean different things elsewhere.
- Design implications for profile capture, job capture, matching explanation,
  candidate questions, accessibility, and manual fallback.
- Evidence limitations, unresolved questions, and review/refresh trigger.

## Data and Safety Boundary

Use public, attributable, source-permitted evidence and synthetic or
de-identified scenarios only. Do not collect resumes, professional licences,
health information, disability details, credentials, employer data, portal
credentials, or application accounts from candidates. Do not infer protected
characteristics, eligibility, professional standing, fitness for physical work,
security clearance, or accommodation needs from a role, sector, title, or
candidate profile.

## Completion Criteria

- Each initial focused profile uses the standard template and has dated,
  attributable evidence, a stated scope, and explicit limitations.
- The library demonstrates the shared schema and the sector-specific extensions
  that design must preserve.
- Conflicting or ambiguous terminology is visible; no cross-sector equivalence
  is asserted without supporting evidence and accountable review.
- Contrasting scenarios expose at least one failure mode of an IT/office-only
  workflow and identify the corresponding design safeguard.
- The handover contains a profile index, cross-profile comparison, terminology
  notes, unresolved questions, and refresh triggers.

## Stop Conditions

- Do not represent a public source, job listing, credential, course, or model
  output as authoritative for an entire sector without stated evidence scope.
- Stop any profile claim that requires legal, licensing, medical, accessibility,
  employment-agency, or employer-specific interpretation without an accountable
  qualified reviewer.
- Do not turn sector terminology into an automatic suitability, eligibility,
  salary, hiring-probability, or safety conclusion.
- Do not let a sparse profile become a default for unrelated sectors; retain
  `unknown` and a generic candidate-controlled fallback.

## Decision Impact

This research can provide a bounded design handover for sector-aware data
capture and explanations, and can inform later evaluation fixtures. It cannot
approve a matching taxonomy, portal path, AI model, provider, personal-data
flow, regulated interpretation, production feature, or release.

## Current Execution Disposition

The desk-research phase has produced six draft sector profiles covering the
initial focused areas: technology/digital; finance/professional; public and
regulated; healthcare/education/social services; culinary/hospitality/customer
operations; and aviation/engineering/operations. The profiles establish a
bounded terminology and constraint handover. They do not complete the gap:
contrasting scenario tests, direct-user validation, and accountable
sector-domain review remain required before a profile becomes design-ready.
