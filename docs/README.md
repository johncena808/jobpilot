# JobPilot Product Delivery Workspace

## Purpose

This is the single documentation workspace for taking JobPilot from evidence to a measured release. It is deliberately organised around the development lifecycle, not around the previous HTML prototype or individual engineering specialisms.

```text
01 Analysis and research
  -> 02 Ideation and scope
  -> 03 Design
  -> 04 Delivery
  -> 05 Quality and operations
  -> 06 Evaluation
```

`00-governance` applies at every stage. `99-archive` contains explicitly superseded material only.

## Current phase

**Phase:** 01 — Analysis and research; execution and synthesis complete
**Gate owner:** product owner, with source/privacy/legal/technical reviewers required by decision
**Next decision:** review `DEC-001` through `DEC-005` and approve, narrow, defer, or stop the source-independent comparison-and-planning concept before opening active scope work.

## Documentation rules

- Evidence is not a decision; a decision is not a specification; a specification is not proof of delivery.
- AI-agent analysis or review is not human approval; agents follow [`AGENTS.md`](../AGENTS.md) and the [AI-agent governance policy](./00-governance/ai-agent-governance.md).
- Start a new active artefact from [`_templates`](./_templates/README.md) and give it an ID when its category requires one.
- Link to upstream evidence and downstream work. Do not copy the same facts into multiple documents.
- Never commit resumes, application records, interview recordings, portal credentials, API keys, raw personal data, or production logs.
- Source-adapter status, executable schemas, tests, fixtures, CI workflows, and generated reports stay with the code that owns them. This workspace records policy, decisions, intent, and release evidence.

## Stage gates

| Gate | Required decision |
|---|---|
| Research -> scope | A primary user segment, evidence-backed need and journey, source constraints, and a problem worth solving are recorded. |
| Scope -> design | The MVP outcome, exclusions, measures, risks, and accountable decision are approved. |
| Design -> delivery | The journey, acceptance rules, contracts, safety boundaries, and quality baseline are buildable. |
| Delivery -> beta | Each vertical slice has executable evidence, accessible behaviour, privacy-safe telemetry, and degraded/rollback behaviour. |
| Evaluation -> release | Opt-in user evidence and operational evidence support a release, iteration, or stop decision. |

## Cross-discipline handoff

Every delivery slice links this chain:

```text
NEED -> DEC -> journey/screen -> ADR/contract -> SLICE
-> acceptance evidence -> telemetry/degradation -> release decision
```

This is the common handoff for product, frontend, backend, AI, data, architecture, test, CI/CD, and operations work.
