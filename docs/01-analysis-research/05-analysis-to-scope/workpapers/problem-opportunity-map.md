---
id: ATS-WP-002
status: ready-for-human-review
owner: product-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-003-problem-and-opportunity-framing.md
  - ./evidence-to-insight-ledger.md
  - ../../../02-ideation-scope/01-opportunities/opportunity-map.md
---

# Problem and Opportunity Map

## Framing Rule

Opportunities describe candidate progress, not a required feature, screen, provider, model, or architecture. Their value and priority remain hypotheses until appropriate validation.

| Opportunity ID | Candidate and situation | Problem hypothesis | Desired progress | Insight basis | Main uncertainty | Initial analysis disposition |
|---|---|---|---|---|---|---|
| `OPP-001` | Singaporean citizen comparing two or more known role references | Decision-critical details may be incomplete, inconsistent, stale, or difficult to compare. | Understand comparable facts, unknowns, provenance, and personal implications without invented information. | `INS-001`, `INS-003` | Frequency, priority, and acceptable manual entry burden | Advance to concept generation |
| `OPP-002` | Candidate preparing to apply through varying channels | Deadlines, artefacts, assessments, acknowledgements, and status can fragment after discovery. | Maintain an accurate plan and personally confirm actions and state. | `INS-004`, `INS-006` | Required flexibility across frontline, SME, and specialist hiring | Advance; consider with `OPP-001` |
| `OPP-003` | Candidate interpreting role requirements | Requirements may be difficult to connect to truthful examples without drifting into unsupported ATS or hiring predictions. | Organise editable evidence and identify gaps honestly. | `INS-005` | Resume data need, burden, recruiter relevance, and outcome benefit | Explore as later concept |
| `OPP-004` | Candidate assessing source legitimacy and missing information | Public or copied information may be stale, impersonated, incomplete, or unsafe, while JobPilot cannot guarantee legitimacy. | See provenance, limitations, and official verification steps. | `INS-002`, `INS-003`, `INS-009` | Whether guidance improves decisions without implying certification | Treat as cross-cutting control |
| `OPP-005` | Candidate seeking less effort from job information | AI may summarise or draft, but unsupported output and correction burden can offset benefit. | Obtain bounded help with inspectable support while retaining a complete non-AI path. | `INS-007`, `INS-008` | Net benefit, fairness, privacy, provider, and injection risk | Defer until non-AI baseline and `DEC-005` |
| `OPP-006` | Candidate with different industry, life-stage, access, shift, licence, contract, or location constraints | A generic PMET office workflow may hide material constraints. | Represent and compare role-specific constraints without ranking protected characteristics. | `INS-001`, `INS-006`, `INS-009` | Direct lived priorities across contexts | Treat as evaluation lens for every concept |

## Prioritisation Questions

1. Can the opportunity produce a complete candidate-controlled outcome without an approved source, resume, AI, credentials, or external action?
2. Does it address more than one research finding while preserving industry variation?
3. Can synthetic cases and later consented evaluation test it without outcome claims?
4. Are risks controllable inside the first vertical slice?

## Human Decision Required

The product owner must select the opportunities entering concept generation after career/domain and research review. AI-generated clustering is not user validation or prioritisation evidence.
