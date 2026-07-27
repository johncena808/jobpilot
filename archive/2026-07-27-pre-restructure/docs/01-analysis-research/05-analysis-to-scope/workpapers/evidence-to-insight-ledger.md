---
id: ATS-WP-001
status: ready-for-human-review
owner: analysis-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-002-evidence-to-insight-analysis.md
  - ../../04-synthesis-and-decision-inputs/singapore-jobpilot-research-report.md
---

# Evidence-to-Insight Ledger

## Interpretation Boundary

These are research-backed interpretations for concept analysis. They do not establish prevalence, user priority, adoption, willingness to pay, or an approved requirement.

| Insight ID | Evidence-backed condition | Candidate/context consequence | Evidence strength | Product implication for analysis | Limitation or counterpoint | Decisions informed |
|---|---|---|---|---|---|---|
| `INS-001` | Sampled listing surfaces omit or vary salary basis, arrangement, closing date, eligibility, licences, shifts, and application route. | A candidate comparing known roles may make decisions using incomplete or non-equivalent fields. | Medium-high for sampled variance | Explore side-by-side facts with explicit unknown and provenance states. | Purposive sample is not representative; user priority is unvalidated. | `DEC-001`, `DEC-003` |
| `INS-002` | Public visibility, an API key, adapter success, or a free tier does not establish production permission. | A product that depends on automatic discovery may be unavailable or non-compliant at launch. | High for permission principle | Make the essential first outcome source-independent or user-pasted. | Exact permissions require current source-specific owner/legal review. | `DEC-002`, `DEC-003` |
| `INS-003` | Freshness, job identity, duplicate lineage, relevance, and semantic correctness require independent controls. | Candidates can be harmed by stale, mismatched, duplicated, or incorrectly normalised roles. | Medium-high | Preserve source identity, timestamps, unknowns, and visible degraded states. | Production thresholds and representative gold records do not yet exist. | `DEC-002`, `DEC-003` |
| `INS-004` | Application routes fragment across portals, employer sites, email, assessments, and interviews. | Candidates may lose deadlines, artefacts, acknowledgements, and the true state of an application. | Medium-high | Explore a flexible candidate-controlled plan and status record. | Frontline and SME workflows remain weakly evidenced. | `DEC-001`, `DEC-003` |
| `INS-005` | Resume and ATS guidance supports truthful tailoring but not universal scoring or passage guarantees. | Candidates may benefit from organising evidence but can be misled by fabricated scores or hidden changes. | Medium | Consider a later editable evidence map; exclude universal ATS scores and silent tailoring. | Recruiter weights and outcome effects are not known. | `DEC-003`, `DEC-004`, `DEC-005` |
| `INS-006` | Interview and assessment stages vary by sector, role, programme, and employer. | A fixed office/PMET funnel can misrepresent operational, regulated, and non-PMET journeys. | Medium | Use flexible stages and contrasting industry cases. | Sector depth is uneven and not direct-user evidence. | `DEC-001`, `DEC-003` |
| `INS-007` | AI assistance is relevant but JobPilot-specific net usefulness, accuracy, correction burden, fairness, and outcome benefit are unproven. | AI-first value could add privacy and review burden without improving the task. | Medium for relevance; low for benefit | Establish a complete non-AI baseline before bounded experiments. | No suitable Singapore citizen outcome study was found. | `DEC-003`, `DEC-005` |
| `INS-008` | Candidate data must be purpose-limited, minimised, retained deliberately, and deletable. | A resume/profile-first product creates avoidable privacy and security exposure before value is established. | High for obligation; implementation pending | Keep the first slice resume-free and use minimal candidate-controlled fields. | Final PDPA roles and periods require legal review. | `DEC-004` |
| `INS-009` | Accessibility, fairness, source legitimacy, safe degradation, and anti-scam boundaries affect the first interaction. | Candidates can be excluded or misled even in a small comparison/tracking workflow. | High for risk existence | Treat accessible interaction, provenance, official verification guidance, and non-certification as first-scope constraints. | Actual candidate accessibility and trust response are unvalidated. | `DEC-001`, `DEC-003` |
| `INS-010` | Existing adapters and the HTML prototype demonstrate capability, not permission, semantic quality, accessibility, or launch readiness. | Reusing them as requirements or architecture would lock unresolved risks into scope. | High from repository inspection | Use synthetic fixtures and versioned contracts before source integration. | Future validated components may still be reusable after separate review. | `DEC-002`, `DEC-003`, `DEC-005` |

## Coverage Review

- [x] Career/domain reviewer confirms the interpretations do not overstate public evidence.
- [x] Research reviewer confirms confidence and limitations remain attached.
- [x] Product owner confirms no ledger row is being treated as an approved requirement.
- [x] Named human disposition is recorded before `ATS-002` is accepted.
