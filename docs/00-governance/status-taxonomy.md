---
id: GOV-STATUS-TAXONOMY
status: active
owner: product-owner
last-reviewed: 2026-07-27
authority: policy
human-approval-required: true
links:
  - ./documentation-rules.md
  - ./decision-register.md
  - ./restructure-migration-ledger.md
---

# Status and Authority Taxonomy

This vocabulary keeps an artifact's workflow state separate from its authority.
Moving a file does not promote it.

## Statuses

| Status | Use |
|---|---|
| `active` | Current index, policy, or maintained operating surface. |
| `draft` | Work has begun but is not ready for a review gate. |
| `planned` | Work is intentionally scheduled but not started. |
| `researched` | Research work is complete within its stated evidence boundary. |
| `in-review` | A review is actively underway. |
| `ready-for-human-review` | Analysis is packaged for review by a named human. |
| `ready-for-governance-review` | A decision input is ready for human governance disposition. |
| `reviewed` | A review was completed; this is not approval. |
| `approved` | A named accountable human approved the artifact or decision. |
| `accepted` | A named accountable human accepted the artifact for its stated use. |
| `complete` | The stated work is complete; it may still be non-authoritative. |
| `deferred` | Intentionally retained for later consideration. |
| `gated` | Blocked from advancement until named conditions are met. |
| `blocked` | A current blocker prevents progress. |
| `superseded` | Replaced by a newer artifact or decision. |
| `archived` | Historical record; no longer active. |

## Authority Labels

| Authority | Meaning |
|---|---|
| `evidence` | Direct observation, source material, fixture, or repository evidence. |
| `structured-study` | A bounded comparison or research study. |
| `finding` | An evidence-backed interpretation with limits. |
| `synthesis` | A cross-source interpretation or comparison. |
| `decision-input` | A recommendation prepared for human disposition. |
| `decision` | A decision recorded by a named accountable human. |
| `specification` | A binding design or contract linked to an approved decision. |
| `plan` | An execution or research plan; not approval. |
| `record` | A traceability or operational record. |
| `research-operations` | Research setup, registry, method, or run information. |
| `idea` | A non-binding product possibility. |
| `prototype-evidence` | Behaviour or questions observed in a prototype. |
| `policy` | A governing rule set that applies across lifecycle stages. |

## Legacy Status Mapping

- `ready-for-review` maps to `ready-for-human-review` unless the artifact is a
  governance decision input, in which case use `ready-for-governance-review`.
- `executed` is a legacy research-operation status; use `researched` or
  `complete` with the run evidence when the artifact is next updated.
- `research-backed-hypothesis` describes the content of a hypothesis; pair it
  with a workflow status such as `draft` or `researched`.
- `complete` describes work completion and does not mean `approved`.
- `reviewed` describes a completed review and does not mean `accepted`.
- `approved` and `accepted` require a named human and a dated decision record.

Agents must use `draft`, `planned`, `in-review`, `ready-for-human-review`,
`ready-for-governance-review`, `deferred`, `gated`, or `blocked` when approval
evidence is absent.
