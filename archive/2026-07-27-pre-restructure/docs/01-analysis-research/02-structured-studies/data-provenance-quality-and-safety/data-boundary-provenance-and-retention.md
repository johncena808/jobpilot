---
id: STUDY-DATA-001
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
links:
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-pdpa-recruitment-data.md
  - ../../04-synthesis-and-decision-inputs/dec-004-data-consent-retention.md
---

# Data Boundary, Provenance, and Retention

## Data-Minimisation Matrix

| Data category | First discovery-and-comparison slice | Provenance | Default handling | External AI allowed during analysis? |
|---|---|---|---|---|
| Public job facts and source URL | Needed | Source URL, source ID, retrieval time, availability state | Store with freshness metadata; never silently overwrite source facts with inference. | Synthetic/public listing text only, after prompt-injection controls. |
| Search preferences such as role, location, work arrangement, salary range | Needed in a small, user-controlled form | User entered | Retain only when user saves; allow correction and deletion. | Not needed by default. |
| Saved-job state and notes | Optional | User action | Store only after deliberate user action. | No. |
| Candidate-confirmed application status | Deferred from first discovery slice | User confirmation plus timestamp | Never infer `Applied`; allow correction/deletion. | No. |
| Resume file or full resume text | Not needed for first discovery-and-comparison slice | User supplied | Do not collect initially; later use requires separate notice, controls, and decision approval. | No real resumes during analysis. |
| Structured experience, education, certifications, skills | Deferred | User supplied or user-confirmed extraction | Field-level source and correction; minimise to the requested task. | Synthetic evaluation only until DEC-004 and DEC-005 approval. |
| Generated tailoring or interview draft | Deferred | Model/provider/version, prompt template, source inputs, generation time | Mark as draft; require review; set short retention or user-controlled save. | Synthetic evaluation only. |
| Contact details, NRIC, date of birth, photo, full address | Not needed | User supplied if ever required by a destination | Do not collect in JobPilot's first scope. | Never. |
| Health, disability, race, religion, sex, marital/pregnancy/caregiving status | Not needed for matching or scoring | Not applicable | Do not request, infer, or score. User-requested accessibility preferences must remain separate from employability scoring. | Never. |
| Credentials, portal sessions, API keys | Not user-content data; high-risk secrets | System/user configuration | Never commit or log; secret-store only if a later approved integration requires them. | Never include in prompts. |
| Operational telemetry | Minimal | System generated | Use event classes and redaction; exclude resume text, prompts, source-page personal data, and secrets. | Aggregated non-content metrics only. |

## Provenance States

| State | Meaning | Presentation rule |
|---|---|---|
| `source_fact` | Direct field from a named source. | Show source and retrieval time. |
| `user_fact` | Entered or confirmed by the user. | Allow correction and deletion. |
| `derived_match` | Deterministic comparison or transformation. | Explain inputs and rule. |
| `model_output` | Generated or classified by an AI model. | Label model-assisted and require review. |
| `unknown` | Missing, unclear, stale, or contradictory. | Never fill silently. |
| `user_confirmed_action` | User deliberately confirmed an external or status-changing event. | Store action and timestamp; do not infer. |

## Retention Hypothesis for Design

- Public listing snapshots: retain only fields permitted by the source policy, with retrieval and expiry/availability metadata.
- Unsaved preferences and generated drafts: session-only by default.
- Saved preferences, notes, and artefacts: user-controlled, deletable, with a stated retention period.
- Resume content: absent from the first slice; later retention disabled by default unless saving is explicitly requested.
- Provider prompts/outputs: stateless endpoint and lowest feasible retention; application logs must not duplicate content.
- Deletion: remove user-controlled content from primary storage and document backup expiry before launch.

This is a design input, not an approved retention schedule.
