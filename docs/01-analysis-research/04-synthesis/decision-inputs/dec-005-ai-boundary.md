---
id: DEC-005
status: ready-for-governance-review
owner: product-owner
last-reviewed: 2026-08-02
authority: decision-input
links:
  - ../../research-plan.md
  - ../../02-structured-studies/time-and-effort-claim-ledger/README.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/ai-provider-review.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/quality-safety-accessibility-controls.md
  - ../../03-findings/ai-time-effort-and-trust/README.md
  - ../../03-findings/privacy-accessibility-and-operations/FIND-GAP-002-ai-net-benefit-readiness.md
---

# DEC-005 - AI Boundary

## Decision Question

Which AI propositions are safe hypotheses, and which claims are unsupported or unacceptable?

## Decision Status

**Decision status: ready for governance review; not approved.**

The first design baseline must remain usable without AI. AI concepts may be explored as separately gated hypotheses only when they preserve source grounding, user review, non-AI fallback, privacy controls, provider review, and evaluation evidence.

No AI capability, provider, prompt helper, candidate-profile processing, or role-fit matching flow is approved for candidate-facing use by this record.

## Evidence Inputs

| Input | Status | Notes |
|---|---|---|
| AI claim ledger | Adequate for a limited decision | Singapore public sources document assistance use cases, not outcome effectiveness. |
| Review burden notes | Evidence gap | Must be measured with synthetic evaluation and later user research. |
| AI net-benefit readiness finding | Complete for evaluation design | Non-AI baseline, fixture protocol, measures, and stop conditions are defined; no evaluation result or provider choice exists. |
| Factual-support risks | Complete for analysis | Fabricated experience, omitted requirements, prompt injection, stale source facts, bias, and automation bias require tests and controls. |
| Human-control constraints | Existing and supported | Current Singapore agentic-AI guidance supports bounded power, meaningful checkpoints, transparency, and human accountability. |

## AI Boundary Table

| Candidate AI capability | Evidence strength | Required human control | Risks | Recommended disposition |
|---|---|---|---|---|
| Non-AI search, filtering, source comparison, and saved-job organisation | Supported by public workflow evidence; AI not required. | User controls preferences, saved state, and source opening. | Stale or incomplete source data. | `proceed` as the required baseline. |
| Derive and summarize job details from user-pasted text | Use-case relevance is plausible; net benefit and error burden are unproven. | User sees source text, field evidence, unknowns, and can edit/correct output. | Source permission, omission, prompt injection, over-trust. | `gated experiment`; not a `Now` dependency. |
| AI-driven suitability matching against candidate experience/skills | Use-case relevance is plausible; direct JobPilot benefit is unproven. | Field-level breakdown, inspectable gaps/matches, user review and correction. | False mismatch, proxy bias, hallucination, privacy. | `gated experiment`; requires `DEC-004` and provider/security/quality review. |
| Optional Smart AI Prompt Assistant for external tools | Plausible convenience; no product benefit evidence. | User deliberately copies and chooses external processing. | Personal-data disclosure, provider terms, prompt injection, over-trust. | `gated later`; require disclosure and data minimisation. |
| Draft resume bullets, cover letters, interview questions, or preparation notes | Publicly documented practice. | Draft label, source-to-claim traceability, diff, user edit and approval. | Invention, generic language, privacy. | `defer`; resume and provider gates remain unresolved. |
| Predict ATS pass, interview odds, offer odds, or hiring likelihood | Unsupported for JobPilot. | No sufficient control makes an unsupported probability reliable. | Misleading action, unfairness. | `prohibited`. |
| Automatically submit applications or message recruiters without user consent | Conflicts with product guardrails. | Deliberate user action is mandatory. | External harm, wrong role state. | `prohibited`. |
| Automatically submit applications, message recruiters, change a resume, or mark `Applied` | Conflicts with product guardrails and current governance direction. | Deliberate user action is mandatory. | External harm, privacy, wrong role, false application state. | `prohibited` in the proposed product boundary. |
| General-purpose model access to portal sessions, credentials, or unrestricted browser tools | No user-value evidence in analysis. | Not applicable for first scope. | Data exfiltration, prompt injection, unauthorised action. | `prohibited` for first scope. |

## Provider Position

OpenAI API, Anthropic API, Microsoft Foundry, and Google Cloud managed GenAI are `experimental` candidates for synthetic evaluation only. Provider policies differ by endpoint, stateful feature, region, contract, retention control, logging, feedback, files, caching, and grounding. No provider is `approved_launch` for resume or application data during analysis.

## Evaluation Gate

Before any AI capability reaches a real-user pilot, require:

1. synthetic cases covering all six industry clusters and life-stage/accessibility contexts;
2. thresholds for factual-support precision, material omission, unsupported claims, citation completeness, correction effort, and safe degradation;
3. paired fairness tests that change non-job-related attributes or proxies without changing experience;
4. prompt-injection and data-exfiltration tests using hostile listing text;
5. provider/model/version/region/endpoint and data-retention record;
6. a non-AI fallback that completes the same essential user task;
7. explicit product-owner, privacy, security, and quality sign-off.

## Stop Conditions

- The capability cannot show source support or uncertainty.
- The model can act externally or mutate user artefacts without deliberate confirmation.
- Real resumes are required before privacy and provider approval.
- Evaluation relies on interview or offer outcomes that the research cannot establish.
- A model/provider outage prevents the essential workflow from completing safely.

## Downstream Validation

Direct research must establish whether Singaporean citizen job seekers understand the assistance, can correct it, trust it appropriately, and receive enough benefit to justify review and privacy cost. Desk research cannot establish those outcomes.

## Recommendation

`Narrow and proceed to ideation`: design the first outcome to work without AI. Permit only source-grounded job-description summarisation as an experimental concept using synthetic or source-permitted public data under `DEC-002`. Defer personal resume processing and drafting, and prohibit autonomous application actions and hiring-likelihood predictions.
