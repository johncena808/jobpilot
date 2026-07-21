---
id: STUDY-APP-INT-001
status: complete
owner: application-workflows
last-reviewed: 2026-07-21
authority: structured-study
links:
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-public-service-application-routing.md
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-employer-selection-flows.md
  - ../../01-public-evidence/interview-processes/EVID-20260721-singapore-interview-assessments.md
---

# Singapore Application and Interview Map

## Common Spine, Optional Stages

```text
discover role
  -> verify employer, eligibility, deadline and source
  -> follow final application channel
  -> authenticate / enter fields / attach requested evidence
  -> candidate confirms submission
  -> acknowledgement and status tracking
  -> screening or initial recruiter contact
  -> optional role-specific assessment(s)
  -> optional interview round(s)
  -> optional checks, documents, medical or workplace trial
  -> offer and candidate review
  -> candidate accepts or declines
  -> onboarding
```

This is a composable map, not a claim that every role follows every stage or uses this order.

## Route Comparison

| Route | Discovery and submission | Publicly documented selection | Candidate artefacts or actions | Industry signal | Confidence and limits |
|---|---|---|---|---|---|
| Careers@Gov / Public Service | Aggregated discovery can redirect to an agency portal and separate login. | Agency review; shortlisted candidates contacted; general four-to-six-week shortlist-notification guidance. | Fields and attachments vary; qualifications can be requested later. | Public sector across multiple job families. | High for routing; agency-specific stages remain unknown. |
| DBS general careers | Employer career channel. | Possible challenge, assessment, case study or talent-advisor contact; interview; checks; offer. | Application, role research, questions, checks. | Financial services and professional roles. | High for declared stages; role variation remains. |
| DBS management associate | Employer programme page. | Online assessment, assessment centre and panel interview before offer. | Timed programme application and in-person assessment activity. | Finance graduate programme. | High for this programme only. |
| OGP | Employer application route. | CV screen plus role-specific phone screen, take-home, coding, technical, case, resume-deep-dive and hiring-manager stages. | Work samples or assessments plus interviews. | Technology and digital public service. | High for published role families; page age and change risk noted. |
| MOE Kindergarten | MOE information page to Careers@Gov. | Possible video assessment, interview, medical, five-day kindergarten experience and proficiency testing; stages may overlap. | Application fields, documents, tests, medical and workplace experience. | Education and regulated child-facing work. | High for the named 2025-2026 exercise only. |
| SIA cabin crew walk-in | Advance online application is encouraged but a physical walk-in route is central. | Walk-in interview; later stages not detailed on the reviewed posting. | Identity, education and role-specific documents in original and copy. | Transport, hospitality and customer service. | High for the 22 August 2026 event; not generalisable to all SIA roles. |
| SingHealth network | Umbrella careers page branches to institution career pages and some contact routes. | Public stage detail sparse. | Channel and institution must be preserved. | Healthcare and support services. | Medium for route fragmentation, low for process stages. |

## Stage Vocabulary for Later Design

| Stage family | Candidate-visible sub-status examples | Guardrail |
|---|---|---|
| Interested | saved, researching, comparing | Never infer application. |
| Preparing | eligibility check, resume review, documents needed, form in progress | Preserve deadline and final submission channel. |
| Submitted | candidate-confirmed submitted, acknowledgement received | Only the candidate or verified receipt can set this. |
| Screening | employer review, recruiter contact, phone screen | Unknown is valid; do not fabricate progress. |
| Assessment | online test, case, coding, roleplay, proficiency test, assessment centre, workplace experience | Store due date, expected effort and role-specific instructions separately. |
| Interview | scheduled, completed, follow-up due, additional round | Allow repeated rounds and multiple participants. |
| Checks | reference, background, qualification, financial-sector check, medical | Treat personal data as stage-specific and sensitive. |
| Decision | offer review, accepted, declined, rejected, withdrawn, expired | Do not equate silence with rejection unless user records it. |

## Coverage and Gaps

The map covers public-sector, financial-services, technology, education, transport/customer-service, and healthcare routing. It lacks adequate stage evidence for retail, food service, hospitality outside aviation, logistics, manufacturing, built environment, social services, SMEs, agency-led hiring, email applications, and informal/walk-in routes beyond the single SIA example.

## MVP Implication

The evidence supports a candidate-controlled application planner and tracker with flexible stages, source-to-channel handoff, deadline/document checklists, and proof of submission. It does not support automatic submission, a fixed funnel, employer-internal status inference, or a universal interview-preparation workflow.
