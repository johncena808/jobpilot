---
id: OPS-CODE-001
status: active
owner: research-lead
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ../../00-governance/evidence-policy.md
---

# Evidence Coding Guide

## Evidence Labels

| Label | Use when | Scope impact |
|---|---|---|
| `verified_public_fact` | A current primary Singapore source, public portal, official employer page, or reproducible technical observation directly supports the claim. | Can support findings and decision inputs when limitations are stated. |
| `documented_practice` | A relevant public stakeholder source describes a practice with context. | Can support cautious findings; cannot become a universal rule. |
| `cross_source_pattern` | Several independent current public sources point to the same pattern. | Can support a finding if coverage and contradictions are visible. |
| `hypothesis` | The claim is plausible but not sufficiently proven by desk research. | Can go to ideation as a question, not a requirement. |
| `unverified_claim` | The claim is anecdotal, conflicting, outdated, non-Singapore, or vendor-promotional. | Cannot drive scope. Record as a gap or risk. |

## Required Metadata

Every evidence record should include:

- `id`
- `source_url`
- `published_or_retrieved_date`
- `method`
- `stakeholder_lens`
- `streams`
- `industries`
- `evidence_label`
- `confidence`
- `limitations`
- `links`

## File Naming

- Evidence notes: `EVID-YYYYMMDD-source-topic.md`
- Source viability cards: `SRC-source-name.md`
- Findings: `FIND-topic-short-name.md`
- Decision inputs: `dec-001-segment-and-problem.md`

## Evidence Flow

```text
public source -> EVID note -> source register -> structured study
-> FIND record -> synthesis -> DEC input -> ideation/scope
```

## Coding Rules

- Keep facts, quotations, interpretation, and product implications separate.
- Record contradictions immediately rather than smoothing them away.
- Treat vendor claims as vendor claims unless independently supported.
- Do not copy personal profiles, resumes, contact details, application content, or personal screenshots into Git.
- Use `unknown` when a field is absent or unclear; do not infer facts that a user might act on.
