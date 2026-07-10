# JobPilot Risks, Assumptions, and Decisions

## Assessment

This is a static scan of the baseline in `00-scan-index.md`; external providers and runtime browser behavior were not executed.

The prototype is not production-ready. The scan identified:

- 1 Critical risk
- 16 High risks
- 12 Medium risks
- 1 Low risk

## Risks and Contradictions

| ID | Severity | Finding and required disposition | Source evidence |
|---|---|---|---|
| `RISK-001` | Critical | The privacy claim says resume and application-log data stay in the app and are not shared, while multiple tasks send resume, profile, salary, location, tracker metrics, and role history to Anthropic. Replace the claim, disclose recipients/purposes/retention, and obtain appropriate consent before transmission. | `jobpilot.html:611`, `jobpilot.html:689`, `jobpilot.html:936`, `jobpilot.html:1107`, `jobpilot.html:1640`, `jobpilot.html:1674` |
| `RISK-002` | High | The full Anthropic API key is held in page memory and sent directly from browser JavaScript using dangerous browser access. Use a server-side AI gateway or an explicitly isolated BYOK mode. | `jobpilot.html:727`, `jobpilot.html:745`, `jobpilot.html:831`, `jobpilot.html:841` |
| `RISK-003` | High | Cross-session persistence copy depends on nonstandard `window.storage`; ordinary-browser fallback is memory-only and loses data on reload. | `jobpilot.html:674`, `jobpilot.html:707`, `jobpilot.html:716` |
| `RISK-004` | High | Profile restoration updates controls but not `S.profile`, creating split-brain state that can reject a visibly restored profile or use stale/missing context. | `jobpilot.html:1029`, `jobpilot.html:1666`, `jobpilot.html:1717` |
| `RISK-005` | High | No authentication, account ownership, tenant boundary, session expiry, or shared-device isolation exists. | `jobpilot.html:702`, `jobpilot.html:760` |
| `RISK-006` | High | AI-provided URLs are HTML-escaped but not scheme/host validated. Unsafe, phishing, or unrelated URLs can be rendered, persisted, and reopened. | `jobpilot.html:817`, `jobpilot.html:1159`, `jobpilot.html:1271`, `jobpilot.html:1594` |
| `RISK-007` | High | Resume, refinements, listing fields, company names, and web content are interpolated without prompt trust separation, enabling prompt injection into ranking and generated artifacts. | `jobpilot.html:1063`, `jobpilot.html:1107`, `jobpilot.html:1115`, `jobpilot.html:1347`, `jobpilot.html:1388` |
| `RISK-008` | High | “Verified” provenance can be laundered: model-selected `vIndex` attaches a source URL and verification flag without confirming title/company identity. | `jobpilot.html:1150`, `jobpilot.html:1176`, `jobpilot.html:1183`, `jobpilot.html:1262` |
| `RISK-009` | High | Full resume text is persisted without clear-profile, clear-resume, export, correction, retention, consent-withdrawal, or provider-deletion workflows. | `jobpilot.html:1035`, `jobpilot.html:1717` |
| `RISK-010` | High | Resume ingestion lacks content detection, text-file size limits, malware scanning, checksum, OCR fallback, extraction confidence, and an explicit review/consent gate before PDF transmission. | `jobpilot.html:908`, `jobpilot.html:915`, `jobpilot.html:925`, `jobpilot.html:936` |
| `RISK-011` | High | “Every insight” conflicts with truncating most resume context to 1,200 characters, potentially omitting relevant roles, qualifications, and evidence. | `jobpilot.html:625`, `jobpilot.html:901`, `jobpilot.html:1111`, `jobpilot.html:1404` |
| `RISK-012` | High | Timeouts reject but do not abort network activity; billable AI/web work may continue, and body parsing sits outside the timeout. | `jobpilot.html:841`, `jobpilot.html:970`, `jobpilot.html:996`, `jobpilot.html:1007` |
| `RISK-013` | High | No operation ID, cancellation, stale-result suppression, or mutex exists. Enter handlers can create overlapping runs and out-of-order state mutation. | `jobpilot.html:1074`, `jobpilot.html:1192`, `jobpilot.html:1700`, `jobpilot.html:1703` |
| `RISK-014` | High | No rate or cost controls exist. Search always enables web search, malformed ranking retries automatically, PDFs can be large, and per-job actions can run concurrently. | `jobpilot.html:823`, `jobpilot.html:925`, `jobpilot.html:1166`, `jobpilot.html:1490` |
| `RISK-015` | High | Interview-rate metrics use current status rather than history; moving an interviewed application to Rejected erases the historical interview. | `jobpilot.html:1535`, `jobpilot.html:1577`, `jobpilot.html:1600` |
| `RISK-016` | Medium | **+ Track** creates Applied although Saved exists; arbitrary transitions have no timestamps, history, reasons, notes, or reopen semantics. | `jobpilot.html:1270`, `jobpilot.html:1535`, `jobpilot.html:1560`, `jobpilot.html:1600` |
| `RISK-017` | Medium | Diagnosis mixes populations: denominator excludes Saved while role titles/date range include all records; date order assumes array order is chronology. | `jobpilot.html:1625`, `jobpilot.html:1628`, `jobpilot.html:1632` |
| `RISK-018` | High | AI JSON receives permissive parsing but no field, schema, length, enum, cardinality, uniqueness, URL, or cross-field validation. | `jobpilot.html:871`, `jobpilot.html:1145`, `jobpilot.html:1177`, `jobpilot.html:1214` |
| `RISK-019` | High | Job-source authorization and production access are unresolved. The prototype uses frontend endpoints while describing them as public/official. Confirm contractual access, attribution, rate limits, and permitted storage before implementation. | `jobpilot.html:598`, `jobpilot.html:688`, `jobpilot.html:958` |
| `RISK-020` | Medium | Job freshness, company research, and market-demand claims lack citations, retrieval timestamps, evidence snapshots, expiry, and scam/domain verification. | `jobpilot.html:1138`, `jobpilot.html:1159`, `jobpilot.html:1388` |
| `RISK-021` | Medium | Observability is console-only: no correlation, provider health, latency, cost, audit, alerting, or privacy-safe failure telemetry. | `jobpilot.html:1093`, `jobpilot.html:1172`, `jobpilot.html:1198`, `jobpilot.html:1547` |
| `RISK-022` | Medium | API-key input, tracker status controls, and remove controls lack robust accessible names; most dynamic output lacks live announcements. | `jobpilot.html:610`, `jobpilot.html:614`, `jobpilot.html:653`, `jobpilot.html:1597` |
| `RISK-023` | Medium | Hidden file input is not a reliable keyboard-focusable upload control; action accordions lack initial `aria-expanded`, `aria-controls`, and associated panel IDs. | `jobpilot.html:191`, `jobpilot.html:628`, `jobpilot.html:1269`, `jobpilot.html:1334` |
| `RISK-024` | Medium | Static color combinations fall below normal-text AA contrast, and reduced-motion handling does not disable global smooth scrolling and all transitions. | `jobpilot.html:18`, `jobpilot.html:19`, `jobpilot.html:25`, `jobpilot.html:233` |
| `RISK-025` | Medium | Static responsive risks include 40px action targets, non-wrapping inline refinement, negative mobile margins, and unbounded long AI text. | `jobpilot.html:381`, `jobpilot.html:382`, `jobpilot.html:546`, `jobpilot.html:567` |
| `RISK-026` | Medium | Persistence failures are silent; profile writes are fire-and-forget, durable storage downgrades to memory, and corrupt tracker data becomes an empty tracker. | `jobpilot.html:716`, `jobpilot.html:1035`, `jobpilot.html:1537`, `jobpilot.html:1545` |
| `RISK-027` | Medium | Connected means prefix-valid only; provider validation, disconnect, replacement, and revocation are absent. | `jobpilot.html:740`, `jobpilot.html:745`, `jobpilot.html:748` |
| `RISK-028` | Medium | No CSP, referrer policy, permissions policy, framing restriction, or dependency-integrity policy is represented; inline handlers complicate strict CSP. | `jobpilot.html:3`, `jobpilot.html:7`, `jobpilot.html:615`, `jobpilot.html:645` |
| `RISK-029` | Medium | Fit and projected scores lack calibration, versioned methodology, uncertainty, bias evaluation, and reproducibility. | `jobpilot.html:688`, `jobpilot.html:1143`, `jobpilot.html:1367`, `jobpilot.html:1381` |
| `RISK-030` | Low | Visible upload copy says PDF/TXT while the picker and handler also accept Markdown. | `jobpilot.html:628`, `jobpilot.html:915` |

## Assumptions Embedded in the Prototype

| ID | Assumption |
|---|---|
| `ASM-01` | Runtime supplies nonstandard `window.storage` and possibly injected AI authentication. |
| `ASM-02` | JobStreet and MyCareersFuture endpoints permit browser CORS access and intended production reuse. |
| `ASM-03` | One trusted person uses each browser origin; account and shared-device isolation are unnecessary. |
| `ASM-04` | The model follows schemas, chooses the correct positional source, and returns safe URLs. |
| `ASM-05` | Current tracker status is enough to reconstruct historical funnel performance. |

## Required Product and Architecture Decisions

| ID | Required decision | Why it blocks implementation |
|---|---|---|
| `DEC-01` | Choose deployment mode: local/BYOK, authenticated hosted service, or both with explicit boundaries. | Determines identity, credential, persistence, and privacy architecture. |
| `DEC-02` | Choose profile/tracker system of record: device-local, cloud, or synchronized hybrid. | Determines data ownership, conflict resolution, and offline behavior. |
| `DEC-03` | Approve accurate privacy notice, purposes, recipients, consent, and withdrawal. | Current copy contradicts actual transmission. |
| `DEC-04` | Define authentication, tenant isolation, session lifetime, shared-device behavior, and recovery. | Hosted persistence cannot be safely designed without ownership. |
| `DEC-05` | Decide platform-owned credentials, BYOK, or both. | Defines AI gateway and secret storage. |
| `DEC-06` | Define resume source of truth, accepted formats, extraction/OCR review, versions, and deletion. | Resume drives nearly every AI task. |
| `DEC-07` | Confirm job-source access rights, attribution, freshness SLAs, and permitted storage. | Provider adapters cannot be productionized safely without this. |
| `DEC-08` | Confirm tracker initial state, valid transitions, terminal states, and reopen semantics. | Data model and APIs depend on the state machine. |
| `DEC-09` | Define funnel metrics, cohorts, no-response threshold, and ever-reached versus current-state semantics. | Current metrics are historically incorrect. |
| `DEC-10` | Approve URL schemes/hosts and policy for AI-discovered listings. | Required to prevent unsafe links and false provenance. |
| `DEC-11` | Set retention periods and export, correction, access, and deletion service levels. | Required for data lifecycle design. |
| `DEC-12` | Set user/provider quotas, cost budgets, retry limits, and web-search eligibility. | Required for operational and financial safety. |
| `DEC-13` | Decide whether fit scores are directional or calibrated; prohibit probability wording if uncalibrated. | Defines scoring, evaluation, and user-facing claims. |
| `DEC-14` | Set accessibility target, supported browsers, minimum viewport, zoom, and assistive-technology coverage. | Required for UI acceptance criteria. |

## Production Nonfunctional Requirements

| ID | Requirement |
|---|---|
| `NFR-SEC-01` | Keep platform credentials server-side; encrypt BYOK credentials and never expose them after submission. |
| `NFR-SEC-02` | Enforce HTTPS-only URL parsing, canonicalization, and source-host allowlists before rendering or persistence. |
| `NFR-SEC-03` | Deploy strict CSP, HSTS, framing restrictions, Referrer-Policy, Permissions-Policy, and content-type protections. |
| `NFR-SEC-04` | Treat resumes, listings, refinements, and web results as untrusted model data; validate all structured outputs. |
| `NFR-ID-01` | Authenticate hosted requests and enforce owner/tenant scope at the data-access layer. |
| `NFR-PRIV-01` | Present recipient-, purpose-, field-, and retention-specific notice before first external AI transmission. |
| `NFR-PRIV-02` | Encrypt sensitive data in transit and at rest; redact credentials and PII from logs. |
| `NFR-PRIV-03` | Support profile, resume, application, and generated-output export, correction, and deletion. |
| `NFR-DATA-01` | Version persisted schemas and provide atomic migration, corruption detection, and recoverable backups. |
| `NFR-DATA-02` | Store immutable application-status events and derive current status and metrics from history. |
| `NFR-DATA-03` | Preserve job source ID, fetched time, expiry, canonical URL, connector version, and evidence reference. |
| `NFR-REL-01` | Abort superseded work and suppress stale responses with operation IDs and concurrency control. |
| `NFR-REL-02` | Apply end-to-end deadlines including body reads and retry only classified idempotent failures with bounded backoff. |
| `NFR-REL-03` | Degrade by source: one provider failure cannot erase healthy results, and degradation must be visible. |
| `NFR-PERF-01` | Set measurable p95 targets for source retrieval, first result, completed ranking, and each AI action. |
| `NFR-COST-01` | Enforce request, token, document, and web-search budgets per user/tenant with hard ceilings. |
| `NFR-OBS-01` | Emit correlation IDs and privacy-safe latency, error, provider, validation, retry, token, and cost telemetry. |
| `NFR-AI-01` | Version provider, model, prompt, schema, search policy, and grounding evidence for every generated artifact. |
| `NFR-AI-02` | Evaluate extraction fidelity, ranking quality, hallucination, injection, harmful bias, calibration, and privacy leakage. |
| `NFR-A11Y-01` | Meet WCAG 2.2 AA for keyboard operation, names, focus, announcements, contrast, and reduced motion. |
| `NFR-RWD-01` | Verify 320–1440px layouts, 200% zoom, and reflow without clipping, overlap, or horizontal scrolling. |
| `NFR-OPS-01` | Maintain provider runbooks, health dashboards, alerts, incident/privacy response, rollback, and model/prompt rollout controls. |

## Release Blockers

1. Resolve `DEC-01` through `DEC-13`; define `DEC-14` before frontend acceptance.
2. Correct privacy copy and add governed disclosure/consent before external transmission.
3. Replace browser-side platform secrets and add identity for any hosted mode.
4. Implement durable versioned storage, export, correction, retention, deletion, and application events.
5. Enforce URL safety, canonical provenance, prompt trust boundaries, and semantic AI schemas.
6. Confirm job-source contractual access.
7. Add quotas, cost control, abortable operations, typed degradation, and telemetry.
8. Validate accessibility and responsive behavior in supported browsers.

## Recommended Decision Order

1. `DEC-01` deployment mode.
2. `DEC-04` identity and `DEC-02` persistence.
3. `DEC-05` credential ownership and `DEC-03` privacy disclosure.
4. `DEC-07` source access and `DEC-10` URL/provenance policy.
5. `DEC-06` resume lifecycle and `DEC-11` retention/deletion.
6. `DEC-08` tracker state and `DEC-09` metrics.
7. `DEC-13` scoring semantics and `DEC-12` budgets.
8. `DEC-14` accessibility/support target.
