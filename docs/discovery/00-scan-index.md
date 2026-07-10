# JobPilot HTML Discovery Index

## Purpose

This package records the functionality expressed by `jobpilot.html` and derives the backend capabilities needed to implement it safely. It is a discovery baseline, not a finalized system architecture.

The documents deliberately separate:

- **Observed behavior** — what the HTML and JavaScript currently do.
- **Product intent** — what the interface copy and workflows appear to promise.
- **Derived requirement** — behavior a production backend would need to provide.
- **Open decision** — a question that cannot be resolved from the prototype alone.

## Scan Baseline

| Field | Value |
|---|---|
| Source | `jobpilot.html` |
| Git branch | `main` |
| Git commit | `b711695decdad2264650695a0878b54aba3d91b1` |
| SHA-256 | `6B9B7E831F1651F49508F8AA91DB08739EC2AE0F12D11181107A609A1D5AE284` |
| File size | 70,005 bytes |
| Physical lines | 1,738 |
| Scan started | 2026-07-10 11:35:55 +08:00 |
| Static scan status | Complete; independently reconciled against source |

All source references in this package refer to that baseline.

## Documents

| Document | Purpose |
|---|---|
| `01-functional-inventory.md` | User journeys, capabilities, state transitions, validation, errors, and observed behavior |
| `02-backend-boundary-map.md` | Backend responsibilities, candidate service boundaries, and frontend/backend ownership |
| `03-ai-task-catalog.md` | AI use cases, inputs, prompts, output contracts, provider requirements, and risks |
| `04-data-and-integration-contracts.md` | Domain entities, internal API candidates, external job-source contracts, and normalization |
| `05-risks-assumptions-and-decisions.md` | Contradictions, risks, assumptions, and decisions requiring confirmation |
| `06-intended-user-flow.md` | Recommended end-to-end job-seeker journey and required user-facing behavior |
| `07-functional-module-map.md` | Reduced four-module functional map derived from the prototype and Job-Hunt workflows |
| `08-module-user-flows.md` | Actor-driven user-flow catalog combining prototype intent with Job-Hunt workflow gates |
| `traceability.md` | Mapping from product capability to source evidence, backend requirement, data, AI, and future tests |

## Identifier Scheme

| Prefix | Meaning |
|---|---|
| `CAP` | Product capability |
| `OBS` | Observed frontend behavior |
| `BE` | Derived backend requirement |
| `API` | Candidate internal API operation |
| `DM` | Domain model or data contract |
| `INT` | External integration requirement |
| `AI` | AI task or provider requirement |
| `NFR` | Nonfunctional requirement |
| `RISK` | Identified risk or contradiction |
| `ASM` | Assumption |
| `DEC` | Open decision |

## Requirement Record

Each detailed record should capture:

1. Stable identifier and classification.
2. User objective and observable outcome.
3. Trigger, prerequisites, inputs, defaults, and validation.
4. Main flow, alternate paths, state transitions, and workflow handoffs.
5. Outputs, provenance, limits, and presentation rules.
6. External dependencies, timeouts, retries, and fallbacks.
7. Data read, created, updated, retained, and deleted.
8. AI task and structured-output requirements, where applicable.
9. Security, privacy, reliability, accessibility, and operational constraints.
10. Exact source evidence, confidence, assumptions, and unresolved decisions.

## Review Rule

Observed behavior is evidence, not architecture. Derived backend boundaries remain proposals until the corresponding open decisions are resolved and accepted.
