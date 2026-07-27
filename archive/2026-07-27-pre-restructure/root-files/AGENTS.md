# JobPilot AI-Agent Governance

These instructions apply to every AI agent working anywhere in this repository.

## Authority order

1. The user's current explicit instruction.
2. Active human-approved decisions and governance rules under `docs/00-governance/`.
3. Approved specifications.
4. Decision inputs, findings, plans, workpapers, prototypes, and ideas.

Lower-authority material must never silently override higher-authority material. `jobpilot.html`, repository adapters, market research, and AI-generated analysis are evidence or hypotheses, not approved requirements or production architecture.

## Human-only decisions

AI agents may research, analyse, draft, compare, test, and recommend. They must not:

- mark a decision, scope, source, provider, legal position, privacy boundary, security exception, or release as approved;
- change an artefact to `approved` or record a decision as accepted without the user's explicit instruction and a named accountable human approver;
- treat another AI agent's review as human approval or independent stakeholder validation;
- waive a stop condition, conceal an unresolved gap, or infer permission, consent, source rights, legal compliance, or user demand;
- promote a hypothesis, recommendation, prototype behaviour, adapter capability, or model output into a requirement without a linked decision.

When approval evidence is absent, agents must use `planned`, `draft`, `in-review`, `ready-for-governance-review`, `deferred`, or `blocked`, as appropriate.

## Lifecycle and traceability

Follow the active sequence:

`01-analysis-research -> 02-ideation-scope -> 03-design -> 04-delivery -> 05-quality-operations -> 06-evaluation`

`00-governance` applies throughout. Agents must:

- preserve the distinction between observation, interpretation, finding, recommendation, decision, specification, implementation, and evaluation evidence;
- link every proposed opportunity and scope item to findings and decision records;
- record evidence strength, limitations, assumptions, dependencies, rejected options, and stop conditions;
- keep intermediate analysis in `docs/01-analysis-research/05-analysis-to-scope/` and authoritative scope outputs in `docs/02-ideation-scope/`;
- build delivery backlogs as cross-functional vertical slices, not isolated frontend, backend, AI, data, or testing queues.

## Product and data controls

Agents must enforce the active source, product, evidence, and AI-agent governance documents. In particular:

- `Applied` is candidate-confirmed and must never be inferred from save, track, open, redirect, draft, or model activity.
- No external application, message, portal action, or other state-changing operation may occur without deliberate user control and separately approved scope.
- Source facts, candidate-entered facts, deterministic transformations, model output, inference, synthetic data, stale data, and unknowns must remain distinguishable.
- Unapproved portal access, scraping, source substitution, credentials, personal data, resumes, provider processing, and autonomous AI actions are outside the first scope.
- Essential product value must remain available without AI and without an external source.

## Repository operations

- Work on `main` only and do not create worktrees or branches unless the user explicitly changes this instruction.
- Do not commit, push, open a pull request, publish, or contact external parties unless the user explicitly requests it.
- Preserve unrelated user changes and never rewrite history or use destructive Git commands.

## Required validation

Before claiming analysis-to-scope work is complete, run:

```powershell
& ./scripts/validate-analysis-to-scope.ps1
git diff --check
```

A passing automated check proves structural consistency only. It is not human approval of evidence, decisions, scope, safety, legality, source use, or product readiness.
