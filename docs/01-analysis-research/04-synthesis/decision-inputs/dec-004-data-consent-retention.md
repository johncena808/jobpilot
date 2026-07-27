---
id: DEC-004
status: ready-for-governance-review
owner: product-owner
last-reviewed: 2026-07-21
authority: decision-input
links:
  - ../../research-plan.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/README.md
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-pdpa-recruitment-data.md
  - ../../03-findings/privacy-accessibility-and-operations/FIND-minimise-candidate-data-and-purpose.md
  - ../../../00-governance/product-guardrails.md
---

# DEC-004 - Data, Consent, and Retention

## Decision Question

What personal data is genuinely needed, and what can be avoided in a first outcome?

## Evidence Inputs

| Input | Status | Notes |
|---|---|---|
| Data provenance notes | Complete for analysis | Source facts, user facts, derived matches, model output, unknowns, and confirmed actions are separated. |
| Privacy constraints | Complete for analysis | PDPA purpose, notification/consent, accuracy, protection, retention, transfer, access/correction, and breach obligations are relevant. |
| Safety guardrails | Existing and supported | Human control, visible provenance, and visible degradation are consistent with current Singapore AI guidance. |
| Synthetic-data plan | Complete for pre-design evaluation | Multi-industry synthetic resumes/listings must be used before real candidate data. |

## Data Boundary Draft

| Data category | Needed now? | Reason | Consent/control requirement | Retention note |
|---|---|---|---|---|
| Public job facts, source URL, retrieval time, availability | Yes | Core discovery and comparison outcome. | Source policy and attribution; user does not consent on the source's behalf. | Retain only permitted fields with freshness/expiry metadata. |
| Minimal search preferences | Yes | Let the user define a search without a resume. | User-entered, correctable, deletable, and saved only on request. | Session-only unless deliberately saved. |
| Saved jobs and user notes | Optional | Organisation and later comparison. | Deliberate save/edit/delete actions. | User-controlled retention. |
| Application status | Not in first slice | Requires trustworthy action semantics. | `Applied` only after explicit user confirmation. | User-controlled; never inferred from tracking or opening. |
| Full resume and resume file | No for first slice | Creates avoidable privacy and provider risk. | A later purpose-, provider-, recipient-, and retention-specific notice is required. | No collection during first slice; ephemeral-by-default if later approved. |
| Structured candidate experience and generated drafts | Deferred | Could support later evidence comparison and drafting. | Field-level confirmation and review before reuse. | Short-lived or user-controlled save. |
| NRIC, date of birth, photo, full address, contact details, sensitive traits | No | Not needed for discovery, comparison, or matching. | Do not request, infer, or score. | Do not store. |
| Provider prompts, outputs, files, and logs | No real candidate content during analysis | External processing varies by provider, endpoint, region, and feature. | Separate approval after contract and data-flow review. | Lowest feasible retention; application logs must exclude content. |
| Operational telemetry | Minimal | Reliability and quality measurement. | Transparent, redacted, and non-content by default. | Time-bounded aggregate/event data. |

## Decision Owner and Approval

| Role | Responsibility |
|---|---|
| Research lead | Maintain evidence links and limitations. |
| Product owner | Decide the first-scope data boundary. |
| Privacy/legal reviewer | Confirm PDPA roles, notices, contracts, transfers, retention, and deletion before any real personal-data pilot. |
| Technical lead | Produce the design-time data-flow and logging inventory. |

## Stop Conditions

- A first slice requires a resume or identity data to perform basic discovery and comparison.
- The system cannot show whether content is a source fact, user fact, inference, or model output.
- Provider, region, recipient, retention, deletion, or logging behaviour is unknown.
- Secrets, resume text, or prompts can enter application logs or source-control history.
- Deletion, correction, and consent withdrawal cannot be honoured for stored user content.

## Downstream Validation

The final data map, controller/intermediary roles, privacy notice, retention schedule, transfer mechanism, provider contract, deletion behaviour, and incident process remain design- and legal-review requirements. Desk research does not approve them.

## Recommendation

`Narrow and proceed to ideation`: define a resume-free, minimal-preference discovery and comparison outcome first. Defer resume ingestion, persistent candidate profiles, AI processing of personal data, application records, and provider selection until a design-time privacy review and synthetic evaluation are complete.
