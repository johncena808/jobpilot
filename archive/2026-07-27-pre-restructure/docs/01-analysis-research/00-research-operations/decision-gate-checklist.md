---
id: OPS-DEC-CHECK-001
status: active
owner: governance-owner
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ../04-synthesis-and-decision-inputs/dec-001-segment-and-problem.md
  - ../04-synthesis-and-decision-inputs/dec-002-source-policy.md
  - ../04-synthesis-and-decision-inputs/dec-003-mvp-boundary.md
  - ../04-synthesis-and-decision-inputs/dec-004-data-consent-retention.md
  - ../04-synthesis-and-decision-inputs/dec-005-ai-boundary.md
---

# Decision Gate Checklist

Use this checklist before moving research into ideation, design, or delivery. Each decision must show evidence, limitations, ownership, and stop conditions.

## Decision Authority

Role ownership may be assigned to a named person later, but the accountable role must not remain ambiguous.

| Role | Accountable or responsible work |
|---|---|
| Research lead | Maintains the evidence register, coverage, confidence, contradictions, gaps, and traceability. Prepares but does not approve product scope. |
| Product owner | Accountable for `DEC-001`, `DEC-003`, and `DEC-005`; decides whether to proceed, narrow, research more, or stop. |
| Source owner / integration lead | Responsible for technical source evidence in `DEC-002`, including identity, freshness, fields, degradation, and operational feasibility. |
| Privacy and legal reviewer | Required approver for `DEC-002` permission/terms and `DEC-004` data, consent, retention, transfer, employment-agency, and regulatory boundaries. |
| Technical, security, accessibility, and quality leads | Consulted on feasibility, threat controls, WCAG, evaluation, failure modes, release evidence, and safe degradation. |
| Project sponsor | Resolves unresolved risk acceptance and confirms material scope or funding commitment after required reviewers sign off. |

Research may be marked `ready-for-governance-review` when its evidence gate is met. A decision becomes `approved` only when its accountable owner and every required approver are named, stop conditions are cleared, the review date is recorded, and the decision register is updated. Absence of an assigned human approver is not approval.

## Required Decision Metadata

| Field | Required? | Notes |
|---|---|---|
| Decision owner | Yes | Accountable for preparing the decision input. |
| Approver | Yes | Person or role that can approve, narrow, defer, or stop. |
| Review date | Yes | Date of decision review. |
| Evidence records | Yes | Link to `EVID-`, `SRC-`, `FIND-`, structured studies, and coverage rows. |
| Limitations | Yes | Include desk-research limits and known gaps. |
| Stop conditions | Yes | State what prevents approval. |
| Downstream validation needed | Yes | State what remains a hypothesis after desk research. |

## Per-Decision Checklist

| Decision | Must show before approval |
|---|---|
| `DEC-001` - segment and problem | Singaporean citizen target-user evidence, stakeholder profiles, market/industry coverage, problem limits, and claims requiring later validation. |
| `DEC-002` - launch sources | Source classification, terms/permission, attribution, freshness, identifiers, rate limits, fallback behaviour, and whether each source is launch-approved or research-only. |
| `DEC-003` - MVP boundary | Human-controlled outcome, exclusions, safe early success measures, dependencies, and unsupported claims kept out of scope. |
| `DEC-004` - data/consent/retention | Personal-data necessity, consent/control, retention, privacy constraints, synthetic-data boundary, and cross-border/provider concerns. |
| `DEC-005` - AI boundary | AI provider policy review, model-output verification plan, prompt-injection risks, synthetic tests, review burden, and unacceptable automation claims. |

## Research Completion Tracking

| Decision | Research input status | Required approvers before product approval | Current gate result |
|---|---|---|---|
| `DEC-001` | Ready for governance review | Product owner | Narrow workflow segment may enter ideation; demographic/industry priority remains a hypothesis. |
| `DEC-002` | Ready for governance review | Product owner, source owner, privacy/legal reviewer | Candidate-entered references/synthetic fixtures only; no automated third-party live source approved. |
| `DEC-003` | Ready for governance review | Product owner; privacy/legal and technical consultation | Source-independent, resume-free, non-AI comparison/planning boundary. |
| `DEC-004` | Ready for governance review | Product owner and privacy/legal reviewer | Narrow to minimal, resume-free first slice; no real personal-data AI pilot. |
| `DEC-005` | Ready for governance review | Product owner; privacy, security, quality, and technical consultation | Non-AI baseline; AI experiment only with synthetic or source-permitted public data under `DEC-002`; autonomous actions prohibited. |

## Evidence-to-Decision Traceability

| Decision | Primary evidence chain | Remaining blocking evidence |
|---|---|---|
| `DEC-001` | Market map -> industry/life-stage and system profiles -> market/application findings -> industry comparison -> synthesis. | Direct need, priority, and adoption validation; named product owner. |
| `DEC-002` | Terms/access review -> 36-listing sample -> source cards/API scan -> portal findings -> repository semantic-quality evidence. | Source-owner permission/partnership, permitted evaluation, legal review, and named source/privacy approvers. |
| `DEC-003` | Portal field matrix -> application/interview map -> resume/ATS catalogue -> technical evaluation -> `DEC-002`, `DEC-004`, and `DEC-005`. | Concept/user validation, design contracts, and named approvers. |
| `DEC-004` | PDPA/recruitment evidence -> provider controls -> data/provenance study -> privacy findings -> guardrails. | Final data flow, legal roles, notices, contracts, retention/deletion, and named privacy/legal approver. |
| `DEC-005` | Singapore AI practice -> IMDA/CSA governance -> provider review -> safety evaluation plan -> AI findings. | Model/provider/configuration choice, synthetic thresholds, direct review-burden evidence, and named quality/security/privacy approvers. |

## Source Classification Values

Use these labels in source and API decisions:

- `approved_launch`
- `research_only`
- `partner_gated`
- `market_analysis_only`
- `scraper_prohibited`
- `experimental`
- `unavailable`
- `retired`

## Safe Early MVP Measures

Prefer measures that can be evaluated before employment outcomes are proven:

- task completion for user-controlled workflows;
- evidence quality and citation completeness;
- source freshness and availability accuracy;
- reduced manual comparison effort;
- user review burden;
- extraction or explanation error rate;
- human-confirmed resume or application actions;
- safe degradation when source, AI, or data quality is insufficient.
