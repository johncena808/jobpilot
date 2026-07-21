---
id: OPS-DEC-CHECK-001
status: draft
owner: unassigned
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
