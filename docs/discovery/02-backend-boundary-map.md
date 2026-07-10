# JobPilot Backend Boundary Map

## Status

This is a derived logical boundary map. It does not prescribe microservices, frameworks, databases, or deployment topology.

## Current Topology

The prototype has no application backend. One HTML page owns UI, state, persistence fallback, provider credentials, provider calls, AI prompts, parsing, ranking orchestration, rendering, and analytics.

```mermaid
flowchart LR
  UI["Browser UI"] --> STATE["Page state / window.storage"]
  UI --> JS["Inline orchestration"]
  JS --> JSAPI["JobStreet frontend endpoints"]
  JS --> MCF["MyCareersFuture endpoint"]
  JS --> AI["Anthropic Messages API"]
  AI --> WEB["Anthropic web search tool"]
```

Evidence: state begins at `jobpilot.html:694`, storage at `jobpilot.html:706`, Anthropic transport at `jobpilot.html:823`, JobStreet at `jobpilot.html:958`, and MyCareersFuture at `jobpilot.html:995`.

## Boundary Principle

The browser should own presentation, user interaction, local form state, and explicit navigation. The backend should own credentials, external integrations, authoritative persistence, orchestration, policy, validation, provenance, auditing, and deterministic analytics.

## Responsibility Map

| ID | Logical backend responsibility | Required ownership |
|---|---|---|
| `BE-01` | Identity and session | Authentication, tenant/user ownership, session expiry, shared-device protection |
| `BE-02` | Profile and resume | Profile CRUD, upload, scanning, extraction, OCR, resume versions, retention, deletion |
| `BE-03` | Job integration | Approved source adapters, connector versions, normalization, provenance, freshness, health |
| `BE-04` | Search orchestration | Query planning, provider fan-out, deadlines, retries, cancellation, partial results, lineage |
| `BE-05` | AI gateway | Provider credentials, task registry, model routing, prompt/schema versions, quotas, validation |
| `BE-06` | Ranking and evidence | Canonical job ranking, score components, grounding, uncertainty, deduplication |
| `BE-07` | Application tracking | Application CRUD, validated state transitions, immutable events, funnel metrics |
| `BE-08` | Privacy and governance | Notice, consent, provider disclosure, export, correction, retention, deletion, audit |
| `BE-09` | Operations | Health, telemetry, correlation, budgets, alerts, circuit state, incident evidence |

These are logical modules and may initially be implemented as a modular monolith.

## Target Interaction

```mermaid
sequenceDiagram
  participant UI as Frontend
  participant API as JobPilot API
  participant Search as Search Orchestrator
  participant Sources as Job Source Adapters
  participant AI as AI Gateway
  participant Store as Durable Store

  UI->>API: Start discovery with profile/resume references
  API->>Store: Create immutable search run
  API->>Search: Execute run
  Search->>Sources: Search approved providers in parallel
  Sources-->>Search: Normalized listings + typed outcomes
  Search->>Search: Canonicalize and deduplicate
  Search->>AI: Rank canonical IDs with grounded evidence
  AI-->>Search: Schema-validated ranking
  Search->>Store: Persist results, provenance, usage, warnings
  API-->>UI: Run status and partial/final results
```

## Backend Requirements

### BE-01 — Identity and session

- Authenticate every hosted request.
- Bind profiles, resumes, searches, applications, generated artifacts, usage, and deletion requests to an owner.
- Enforce ownership in repository queries, not only at route handlers.
- Define session expiry, revocation, account recovery, and shared-device behavior.
- If local-only mode remains, isolate it explicitly from hosted guarantees.

### BE-02 — Profile and resume

- Persist structured target role, location, salary, preferences, and active resume version.
- Accept approved file types with byte limits, content detection, checksum, malware scanning, and idempotent upload.
- Extract text through a provider-neutral document pipeline with OCR fallback, confidence, warnings, and review state.
- Preserve immutable resume versions so AI output can identify the exact input used.
- Support export, correction, replacement, retention expiry, and deletion.

### BE-03 — Job integration

- Encapsulate every external source behind a versioned adapter.
- Persist exact provider query, filters, page, locale, connector version, retrieval time, and typed outcome.
- Normalize provider ID, source job ID, URL, title, company, location, employment type, seniority, salary, skills, description, publication date, and expiry.
- Preserve raw evidence by approved snapshot/digest policy.
- Distinguish provider-confirmed, web-discovered, and unverified records.
- Centralize rate limits, attribution, licensing policy, endpoint changes, and health.

### BE-04 — Search orchestration

- Replace the `singapore` substring with structured geography and provider capability routing.
- Plan deterministic provider queries from role, location, salary, seniority, work arrangement, refinements, and exclusions.
- Assign a run ID and immutable profile/query snapshot.
- Use abortable requests, an overall deadline, per-provider budgets, classified retries, bounded backoff, and circuit breakers.
- Return partial healthy results when one provider or ranking stage fails.
- Support idempotency, cancellation, stale-response suppression, and parent/child refinement lineage.

### BE-05 — AI gateway

- Keep platform provider credentials server-side; encrypt any accepted BYOK secret and never return it.
- Register each AI task with provider/model policy, prompt version, schema version, capabilities, timeout, token budget, search policy, privacy policy, and retry policy.
- Adapt provider-specific messages, tools, citations, errors, and usage into a common contract.
- Validate syntax and semantics before returning output.
- Record model, prompt, schema, tool calls, grounding, tokens, cost, latency, retry count, and stop reason.
- Apply request quotas, cost ceilings, abuse controls, prompt-injection defenses, and privacy minimization.

### BE-06 — Ranking and evidence

- Rank canonical job IDs rather than model-selected positional indexes.
- Keep provider-sourced identity and source fields immutable through AI ranking.
- Deduplicate by source ID, canonical URL, then normalized title/company/location fingerprint.
- Exclude already shown and tracked canonical IDs deterministically.
- Require complete or explicitly incomplete job evidence and a versioned resume input.
- Return score components, missing-input flags, explanation, evidence spans, uncertainty, and ranking version.
- Provide `insufficient_evidence` rather than false precision.

### BE-07 — Application tracking

- Create Saved and Applied as distinct operations or require explicit initial status.
- Store current application state plus immutable status events.
- Validate allowed transitions, terminal states, and explicit reopen behavior.
- Retain source listing snapshot, applied date, notes, deadlines, and optimistic version.
- Derive metrics from events: submitted, ever interviewed, ever offered, rejected, and no-response cohorts.
- Make creation idempotent by owner and canonical listing.

### BE-08 — Privacy and governance

- Present accurate notice before the first AI or external document transmission.
- Record notice version, purposes, recipients, accepted time, and withdrawal.
- Minimize data per AI task and redact PII from logs.
- Encrypt sensitive data in transit and at rest.
- Enforce retention schedules and support access, correction, export, deletion, and contracted provider deletion.
- Maintain privacy-safe audit evidence without storing raw prompts by default.

### BE-09 — Operations

- Expose liveness, readiness, and protected provider-health diagnostics.
- Emit correlation IDs, typed errors, latency, provider state, retry, token, and cost metrics.
- Set alerts for connector schema changes, elevated fallback rate, invalid AI output, budget exhaustion, and deletion failures.
- Maintain provider runbooks, rollback controls, prompt/model rollout controls, and incident evidence.

## Frontend Responsibilities After Migration

- Render forms, progress, provider degradation, results, provenance, and errors from typed API state.
- Keep only short-lived UI state that can be safely reconstructed.
- Upload through backend-issued operations rather than send documents to AI providers directly.
- Never receive platform provider credentials.
- Validate for usability, while treating backend validation as authoritative.
- Use API-provided canonical HTTPS URLs.
- Announce dynamic status and manage focus accessibly.

## Candidate API Surface

These operations are proposals pending the decisions in `05-risks-assumptions-and-decisions.md`.

| ID | Operation | Purpose |
|---|---|---|
| `API-01` | `GET /v1/me/profile` | Read current profile and active resume reference |
| `API-02` | `PUT /v1/me/profile` | Update structured candidate preferences |
| `API-03` | `POST /v1/resumes` | Upload and begin extraction |
| `API-04` | `GET /v1/resumes/{resumeId}` | Read extraction/version state |
| `API-05` | `DELETE /v1/resumes/{resumeId}` | Delete a resume under retention policy |
| `API-06` | `POST /v1/discovery-runs` | Start an idempotent discovery run |
| `API-07` | `GET /v1/discovery-runs/{runId}` | Read progress, provider outcomes, and results |
| `API-08` | `POST /v1/discovery-runs/{runId}/refinements` | Create a child run with cumulative criteria |
| `API-09` | `POST /v1/discovery-runs/{runId}/cancel` | Cancel provider and AI work |
| `API-10` | `GET /v1/jobs/{jobId}` | Read canonical listing and provenance |
| `API-11` | `POST /v1/jobs/{jobId}/ai-actions` | Run a registered per-job AI task |
| `API-12` | `GET/POST /v1/applications` | List or create tracked applications |
| `API-13` | `PATCH /v1/applications/{id}/status` | Append a validated status event |
| `API-14` | `DELETE /v1/applications/{id}` | Remove or archive an application |
| `API-15` | `GET /v1/application-metrics` | Return deterministic funnel metrics |
| `API-16` | `POST /v1/diagnostics` | Generate diagnosis or role strategy from governed inputs |
| `API-17` | `GET /v1/providers/status` | Read provider capability and degradation state |
| `API-18` | `GET /v1/me/export` | Export user-owned data |
| `API-19` | `POST /v1/me/deletion-requests` | Request account/data deletion |
| `API-20` | `GET/PUT/DELETE /v1/ai-connections/{provider}` | Read state; validate, store, replace, or remove an approved BYOK connection |

## Backend Build Sequence

1. Resolve deployment, identity, persistence, credential, privacy, and source-licensing decisions.
2. Define canonical data contracts and API schemas.
3. Implement identity, profile, resume, and durable storage foundations.
4. Implement approved job-source adapters and normalization.
5. Implement search-run orchestration, provenance, and deduplication.
6. Implement the AI gateway and task registry.
7. Implement ranking and per-job AI tasks against grounded inputs.
8. Implement application events and deterministic analytics.
9. Add privacy workflows, quotas, telemetry, accessibility integration, and operational controls.
10. Integrate the frontend against the typed API and remove browser-side secrets/providers.

## Release Blockers

- Accurate privacy disclosure and consent.
- Hosted identity and ownership boundaries, unless local-only mode is explicitly chosen.
- Server-side credential boundary.
- Durable storage with export and deletion.
- Approved job-source access.
- Canonical IDs, URL validation, provenance, and AI schema validation.
- Abortable runs, quotas, cost controls, and telemetry.
- Accessibility and responsive verification.
