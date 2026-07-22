---
id: ATS-WP-004
status: ready-for-human-review
owner: product-research-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-005-gaps-assumptions-and-dependencies.md
  - ../../04-synthesis-and-decision-inputs/evidence-gaps.md
---

# Assumption and Gap Register

## Classification

- `blocking`: essential scope cannot proceed safely.
- `validation-required`: concept work may proceed, but candidate-facing pilot or claim is blocked.
- `non-blocking`: does not affect the proposed first outcome.
- `accepted-assumption`: a named human temporarily accepts the uncertainty with a review trigger.
- `out-of-scope`: excluded from the selected outcome and monitored for re-entry.

| Record | Gap or assumption | Initial class | Scope or claim affected | Treatment and trigger | Owner | Human acceptance |
|---|---|---|---|---|---|---|
| `GAP-001/010/019` | No direct evidence of pain severity, priority, comprehension, trust, behaviour, adoption, or willingness to pay. | validation-required | Proven user need, segment, and adoption claims | Keep as hypothesis; conduct consented concept/usability research before candidate-facing pilot. | Product/research | Pending |
| `GAP-023` | No automated third-party live-listing source is approved for launch. | blocking for automated discovery; non-blocking for source-independent concept | Live search, ingestion, or source-dependent design | Use candidate-entered references and synthetic fixtures; separately pursue permission. | Source owner | Pending |
| `GAP-024` | Adapter reports do not establish semantic correctness or reproducibility. | blocking for production source claims | Supported-source and production data design | Versioned contract, gold fixtures, identity assertions, semantic metrics, and network-free CI. | Technical/quality | Pending |
| `GAP-025` | Job-scam and possible employment-agency boundaries affect some actions and claims. | blocking for placement/application processing | Recruiter communication, placement, safety certification, and application execution | Singapore legal review before any affected capability. | Privacy/legal | Pending |
| `GAP-027` | Frontline, SME, and several sector workflows are weakly evidenced. | validation-required | Sector-specific workflow and inclusive-design claims | Use contrasting synthetic cases; later targeted validation. | Career/domain/research | Pending |
| `GAP-028/029` | No defensible JobPilot measure of time saved, AI correction burden, trust, fairness, or outcome benefit. | validation-required | Benefit and AI-priority claims | Establish non-AI baseline and task-level measures before AI evaluation. | Product/AI/quality | Pending |
| `GAP-022` | Provider policy, transfer, logging, injection, and verification risks remain unresolved. | blocking for candidate-data AI | Resume/profile/model processing | Synthetic/source-permitted tests and provider/privacy/security review under `DEC-005`. | AI/privacy/security/data | Pending |
| `GAP-002` | Recruiter guidance does not reveal actual decision weights. | out-of-scope | Matching, ranking, recruiter-facing, and hiring-prediction design | Do not score recruiter interest; reopen only for separately approved research. | Product/research | Pending |
| `GAP-014` | Skills vocabularies differ across sources, employers, credentials, and resumes. | non-blocking | Normalised skills matching | Preserve source wording in first scope; reopen before matching. | Data/domain | Pending |
| `GAP-030` | Laws, terms, standards, and provider policies change. | accepted-assumption candidate | All source/legal/provider-dependent decisions | Refresh before design freeze, provider/source selection, pilot, and release. | Governance owners | Not accepted |

## Acceptance Rule

No AI agent may change `Human acceptance` from `Pending` or `Not accepted` without an attributable instruction from the named human owner. Acceptance must include a date, rationale, expiry or review trigger, and affected decisions.
