# JobPilot Discovery Traceability

## Purpose

This matrix connects prototype evidence to product capabilities and the backend work derived from it. It should be updated whenever a requirement is confirmed, changed, implemented, or superseded.

## Relationship Types

- `derived-from` — a backend or nonfunctional requirement follows from observed behavior or product intent.
- `implements` — an API operation, component, or data entity realizes a requirement.
- `depends-on` — a capability requires another capability, provider, or decision.
- `contradicts` — two claims or behaviors cannot both be treated as true without clarification.
- `validated-by` — a future test or operational check demonstrates the requirement.

## Coverage Matrix

| Capability | Source evidence | Backend requirements | API operations | Data entities | AI tasks | NFRs | Decisions | Acceptance evidence |
|---|---|---|---|---|---|---|---|---|
| `CAP-01` AI provider management | `jobpilot.html:607`, `:729`, `:760`, `:823` | `BE-05`, `BE-08`, `BE-09` | `API-20` | `DM-11`, `DM-15`, `DM-16`, `DM-17` | `AI-REQ-01`–`AI-REQ-10` | `NFR-SEC-01`, `NFR-SEC-03`, `NFR-PRIV-01`, `NFR-COST-01`, `NFR-OBS-01`, `NFR-OPS-01` | `DEC-01`, `DEC-03`, `DEC-05`, `DEC-12` | `AT-CAP-01`: read/validate/revoke connection; secret never returned or logged; provider failure is typed |
| `CAP-02` Candidate profile and resume | `jobpilot.html:621`, `:707`, `:908`, `:1029`, `:1717` | `BE-01`, `BE-02`, `BE-08` | `API-01`–`API-05`, `API-18`, `API-19` | `DM-01`–`DM-05`, `DM-15`, `DM-18` | `AI-001` | `NFR-ID-01`, `NFR-PRIV-01`–`03`, `NFR-DATA-01` | `DEC-01`–`DEC-06`, `DEC-11` | `AT-CAP-02`: upload/extract/review/version/restore/delete; active profile state remains consistent |
| `CAP-03` Job discovery | `jobpilot.html:958`, `:1004`, `:1074`, `:1080`, `:1135` | `BE-03`, `BE-04`, `BE-09` | `API-06`–`API-10`, `API-17` | `DM-06`–`DM-09` | `AI-002` | `NFR-DATA-03`, `NFR-REL-01`–`03`, `NFR-PERF-01`, `NFR-OBS-01`, `NFR-OPS-01` | `DEC-07`, `DEC-10`, `DEC-12` | `AT-CAP-03`: typed source outcomes, partial results, deadlines, cancellation, canonical identity, freshness |
| `CAP-04` Ranking and match review | `jobpilot.html:1107`, `:1143`, `:1176`, `:1214`, `:1241` | `BE-05`, `BE-06` | `API-07`, `API-10` | `DM-05`, `DM-08`–`DM-11` | `AI-002` | `NFR-SEC-02`, `NFR-SEC-04`, `NFR-AI-01`, `NFR-AI-02` | `DEC-10`, `DEC-13` | `AT-CAP-04`: strict schema, immutable source fields, safe URLs, evidence, uncertainty, insufficient-evidence state |
| `CAP-05` Search refinement | `jobpilot.html:1043`, `:1049`, `:1115`, `:1121`, `:1192` | `BE-04`, `BE-06` | `API-08`, `API-09` | `DM-06`–`DM-10` | `AI-002` | `NFR-REL-01`–`03`, `NFR-OBS-01` | `DEC-07`, `DEC-12` | `AT-CAP-05`: immutable parent lineage, cumulative criteria, deterministic exclusions, failed-refinement recovery |
| `CAP-06` Per-job application tools | `jobpilot.html:1206`, `:1327`, `:1347`, `:1469`, `:1512` | `BE-02`, `BE-05`, `BE-06`, `BE-08` | `API-10`, `API-11` | `DM-05`, `DM-08`–`DM-12`, `DM-15` | `AI-003`–`AI-007` | `NFR-PRIV-01`–`03`, `NFR-AI-01`, `NFR-AI-02`, `NFR-COST-01` | `DEC-03`, `DEC-06`, `DEC-11`–`DEC-13` | `AT-CAP-06`: grounded claims, versioned artifacts, regeneration/refinement lineage, copy output fidelity |
| `CAP-07` Application tracking | `jobpilot.html:1535`, `:1550`, `:1568`, `:1577`, `:1600` | `BE-01`, `BE-07`, `BE-08` | `API-12`–`API-15`, `API-18`, `API-19` | `DM-01`, `DM-08`, `DM-09`, `DM-13`, `DM-14`, `DM-18` | None | `NFR-ID-01`, `NFR-PRIV-03`, `NFR-DATA-01`, `NFR-DATA-02` | `DEC-02`, `DEC-08`, `DEC-09`, `DEC-11` | `AT-CAP-07`: validated transitions, immutable events, idempotent tracking, historical funnel metrics, export/delete |
| `CAP-08` Search diagnosis and strategy | `jobpilot.html:1621`, `:1640`, `:1664`, `:1674` | `BE-05`, `BE-06`, `BE-07`, `BE-08` | `API-15`, `API-16` | `DM-03`, `DM-05`, `DM-08`–`DM-14` | `AI-008`, `AI-009` | `NFR-PRIV-01`, `NFR-AI-01`, `NFR-AI-02`, `NFR-OBS-01` | `DEC-03`, `DEC-09`, `DEC-11`–`DEC-13` | `AT-CAP-08`: deterministic metrics, minimum sample, sourced benchmarks/demand, evidence/confidence, retained versions |

## Risk-to-Decision Traceability

| Risk cluster | Risks | Required decisions | Primary requirements |
|---|---|---|---|
| Deployment, identity, and credentials | `RISK-002`, `RISK-005`, `RISK-027` | `DEC-01`, `DEC-04`, `DEC-05` | `BE-01`, `BE-05`, `NFR-SEC-01`, `NFR-ID-01` |
| Persistence and profile state | `RISK-003`, `RISK-004`, `RISK-026` | `DEC-02`, `DEC-06`, `DEC-11` | `BE-02`, `BE-07`, `NFR-DATA-01`, `NFR-REL-01` |
| Privacy and lifecycle | `RISK-001`, `RISK-009`, `RISK-010`, `RISK-011` | `DEC-03`, `DEC-06`, `DEC-11` | `BE-02`, `BE-08`, `NFR-PRIV-01`–`03` |
| Job source and provenance | `RISK-006`, `RISK-008`, `RISK-019`, `RISK-020` | `DEC-07`, `DEC-10` | `BE-03`, `BE-06`, `NFR-SEC-02`, `NFR-DATA-03` |
| AI grounding and quality | `RISK-007`, `RISK-018`, `RISK-029` | `DEC-13` | `BE-05`, `BE-06`, `NFR-SEC-04`, `NFR-AI-01`, `NFR-AI-02` |
| Reliability and cost | `RISK-012`, `RISK-013`, `RISK-014`, `RISK-021` | `DEC-12` | `BE-04`, `BE-09`, `NFR-REL-01`–`03`, `NFR-COST-01`, `NFR-OBS-01` |
| Tracker correctness | `RISK-015`, `RISK-016`, `RISK-017` | `DEC-08`, `DEC-09` | `BE-07`, `NFR-DATA-02` |
| Accessibility and responsive behavior | `RISK-022`–`RISK-025` | `DEC-14` | `NFR-A11Y-01`, `NFR-RWD-01` |
| Browser policy and dependencies | `RISK-028` | `DEC-01`, `DEC-14` | `BE-09`, `NFR-SEC-03`, `NFR-OPS-01` |
| Interface consistency | `RISK-030` | `DEC-06`, `DEC-14` | `AT-CAP-02`, `NFR-A11Y-01` |

## Completion Criteria

- Every capability has source evidence and at least one observable acceptance outcome.
- Every backend requirement traces to a capability, risk, or confirmed decision.
- Every AI task names its input, output, grounding, provider, and failure contract.
- Every sensitive data flow traces to storage, retention, deletion, and consent requirements.
- Every open contradiction is linked to a decision record.
- Every confirmed requirement eventually traces to an automated test or an explicit manual verification.
