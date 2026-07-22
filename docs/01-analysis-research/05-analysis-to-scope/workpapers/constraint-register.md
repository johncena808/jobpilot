---
id: ATS-WP-003
status: ready-for-human-review
owner: governance-owner
last-reviewed: 2026-07-22
authority: synthesis
human-approval-required: true
links:
  - ../tasks/ATS-004-constraints-and-guardrails.md
  - ../../../00-governance/product-guardrails.md
  - ../../../00-governance/source-policy.md
  - ../../../00-governance/ai-agent-governance.md
---

# Constraint Register

| Constraint ID | Area | Mandatory boundary for concept analysis | Prohibited or stop condition | Evidence/authority | Required human reviewer | Verification candidate |
|---|---|---|---|---|---|---|
| `CON-001` | Source permission | Essential value uses manual copy-paste of job text, source labels, and URL/reference text, plus synthetic fixtures for design and tests. | Unapproved source substitution, scraping, automated linking, or unconfirmed third-party portal action | `DEC-002`; Source Policy | Source owner; privacy/legal | Source-independent completion and source-boundary tests |
| `CON-002` | Provenance | Distinguish source fact, candidate input, synthetic data, transformation, model output, stale state, and unknown. | Invented or silently normalised missing facts | Product Guardrails; portal findings | Product; quality | Provenance and unknown-state scenarios |
| `CON-003` | Candidate action | Candidate explicitly confirms `Applied` and every external action. | Save, track, click, redirect, draft, or model output creates an action state | Product Guardrails | Product; quality | Zero false-action acceptance tests |
| `CON-004` | External action | No autonomous application, messaging, credential use, or portal mutation in the first scope. | Any unconfirmed state-changing call | `DEC-003`; Product Guardrails | Product; security; legal | Network and interaction boundary tests |
| `CON-005` | Personal data | First-scope data stays to role references, pasted job text, notes, and candidate-controlled application state. Candidate skill/experience profiles are deferred. | Indefinite profile storage, resume ingestion, or candidate-data AI without retention policies and consent | `DEC-004`; Evidence Policy | Privacy/legal; data; security | Data inventory and deletion test design |
| `CON-006` | AI | The essential path works without AI. Any AI extraction, matching, prompt helper, or drafting workflow is a gated experiment with source grounding, human review, and provider controls. | Unconfirmed autonomous apply/messaging, predicting false hiring odds, or making AI the only usable path | `DEC-005`; AI-Agent Governance | AI; privacy; security; quality | Grounded evaluation, non-AI fallback, and prompt-injection tests |
| `CON-007` | Accessibility | Golden, exception, and degraded paths support keyboard, screen reader, zoom/reflow, status, and error recovery. | Inaccessible essential interaction or silent failure | Accessibility finding; `DEC-003` | Accessibility owner | WCAG-based acceptance scenarios |
| `CON-008` | Fairness | Represent contrasting industries and life-stage constraints without protected-trait scoring. | IT/office default presented as universal; protected characteristic ranking | Accessibility/fairness finding | Career/domain; accessibility; legal | Segmented synthetic cases |
| `CON-009` | Source legitimacy | Provide attributable official verification guidance and limitations. | Certify a listing, recruiter, source, or job as safe | Source-safety finding | Source; legal; product | Content and claim review |
| `CON-010` | Semantic quality | Preserve identity, duplicates, freshness, rare-critical fields, and visible degraded modes. | Current adapter success represented as launch quality | Technical-readiness study | Architecture; data; quality | Versioned fixture and identity tests |
| `CON-011` | Claims | Measure task performance and harm guardrails before outcome claims. | ATS pass, recruiter interest, interview, offer, employment, or guaranteed time-saving claim | `DEC-003`; evidence gaps | Product; research; legal | Claim-to-evidence audit |
| `CON-012` | AI-agent authority | Agents may draft and review but cannot approve, accept risk, or claim stakeholder validation. | Agent marks a decision approved or fills a human approval slot | AI-Agent Governance; `AGENTS.md` | Governance owner | Repository governance validator |

## Review State

All rows are proposed controls extracted from current research and governance. Required humans must confirm applicability and final acceptance criteria before Gate C.
