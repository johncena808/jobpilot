# JobPilot Intended User Flow

## Purpose

This is the recommended experience JobPilot should deliver to a job seeker. It takes the prototype's visible intent as input, but it does **not** treat current browser code as the product contract.

JobPilot is a job-search operating workspace. It helps a person find credible roles, make an informed decision about each role, prepare truthful application material, record what happened, and improve the next search. It does not apply or send messages on the person's behalf.

## The Product Contract

The user should always understand:

1. What JobPilot is doing now.
2. Which data sources produced a result.
3. What information is sent to an AI or external provider, and why.
4. Whether a result is source-confirmed, web-discovered, incomplete, or unavailable.
5. What is saved, what is temporary, and how to remove it.
6. That AI scores and recommendations are decision support, not a guarantee of interview or offer outcomes.

The product should never silently change the candidate profile, submit an application, send a message, or present model-generated content as source-confirmed fact.

## Primary Journey

```mermaid
flowchart TD
  A["Open personal job-search workspace"] --> B["Understand privacy, AI use, and data controls"]
  B --> C["Create or review profile and resume"]
  C --> D["Review extracted resume and save a profile version"]
  D --> E["Set a search goal and criteria"]
  E --> F["Run a source-aware discovery search"]
  F --> G["Review verified, web-discovered, and unavailable-source states"]
  G --> H{"What does the user do next?"}
  H --> I["Save or open a listing"]
  H --> J["Refine criteria and create a child search run"]
  H --> K["Open a job decision workspace"]
  K --> L["Research, assess match, tailor, prepare, or draft"]
  L --> M["Review and approve user-owned output"]
  M --> N["Track Saved or Applied with a dated event"]
  N --> O["Update interview, offer, rejection, or no-response events"]
  O --> P["Review deterministic funnel metrics and AI-supported strategy"]
  P --> E
```

## Before the First Search: Establish Trust

### User goal

Understand what JobPilot will do with personal information before adding a resume or enabling AI assistance.

### Required experience

- The user enters a personal workspace, not an anonymous shared browser state.
- Before any document or profile data is sent externally, JobPilot clearly names the recipient, purpose, data category, retention behavior, and available choices.
- The user can proceed with non-AI functionality where practical, or explicitly consent to AI processing for selected capabilities.
- The user can see whether the service uses platform-provided AI credentials or an approved user-owned connection.
- If BYOK exists, the user can inspect connection state, replace it, and revoke it; the secret is never displayed after submission.
- The user can see and access profile, export, and deletion controls from the start.

### Required backend behavior

- Authenticate and scope every hosted workspace to its owner (`BE-01`).
- Record consent with notice version and the specific processing purpose (`BE-08`, `DM-15`).
- Keep platform secrets server-side; store any BYOK secret in a dedicated encrypted connection record (`BE-05`).

### Do not do this

- Do not show a connected state based only on key format.
- Do not claim that data remains only in the app when the service sends it to an AI provider.
- Do not make a resume upload the user's first uncontextualized action.

### Functional ownership

Maps to `CAP-01`, `BE-01`, `BE-05`, `BE-08`, `API-20`, `DM-11`, and `DM-15`.

## Flow 1: Build a Candidate Profile

### User goal

Create a reliable profile that can be used consistently for discovery, match assessment, and application preparation.

### User steps

1. The user enters or confirms target role, location, work arrangement, salary expectation, and optional must-have preferences.
2. The user pastes a resume or uploads an approved file.
3. If a document needs extraction, JobPilot shows progress and then presents extracted text for review.
4. The user corrects extraction mistakes, confirms the text, and saves a named resume version.
5. The user can return to the profile at any time and intentionally choose whether a new search should use the new version.

### Required behavior

- The active profile is one explicit object, not a mix of visible form values and stale session state.
- A resume version records where it came from, when it was created, whether it needs review, and whether it can be used for AI tasks.
- Text, PDF, and scanned-document paths have distinct, visible outcomes. A low-confidence extraction is not silently used.
- The app explains any context reduction or summarization before using it in AI tasks. Prefer structured resume facts or whole approved text over hidden character truncation.
- The user can replace, export, and delete profile/resume data.

### States

`draft -> uploading -> extracting -> needs_review -> active_version -> superseded | deleted`

### Error paths

- Unsupported, oversized, unsafe, or unreadable document: explain the reason and preserve the existing profile.
- Extraction failure: offer retry, manual paste, or supported OCR path.
- Save failure: clearly state that the profile was not saved; never silently fall back to temporary storage while promising persistence.

### Functional ownership

Maps to `CAP-02`, `BE-02`, `API-01` through `API-05`, and `DM-03` through `DM-05`.

## Flow 2: Define a Search Goal

### User goal

Tell JobPilot what a useful next set of roles looks like.

### User steps

1. The user chooses the active resume/profile version.
2. The user states the target role in plain language.
3. The user confirms structured criteria: geography, remote/hybrid preference, salary range, seniority, and non-negotiables where supported.
4. The user reviews the criteria summary and starts a search.

### Required behavior

- Search criteria remain editable and visible as a complete summary.
- The service parses free text into structured filters only when it can show the interpretation and allow correction.
- Starting a search creates an immutable profile-and-criteria snapshot. Later edits do not mutate an in-flight or completed run.
- The user can run a search without a resume, but the product must label resulting fit guidance as limited and disable or degrade resume-dependent actions appropriately.

### States

`criteria_draft -> validated -> search_requested -> run_created`

### Functional ownership

Maps to `CAP-02`, `CAP-03`, `BE-04`, `API-06`, and `DM-06`.

## Flow 3: Run a Discovery Search

### User goal

Receive a current, useful, and transparent shortlist without needing to understand provider mechanics.

### User experience

- A search run has a visible status: preparing, querying sources, ranking, completed, partially completed, failed, or cancelled.
- The user sees which sources were queried, skipped, unavailable, or rate-limited, without exposing raw infrastructure errors.
- A partial run can still show healthy-source results, clearly labeled as partial.
- The user can cancel a long run. A newer run supersedes an earlier one without allowing late responses to overwrite the newer results.
- Search should use approved job-source integrations first. Web-discovered listings must be visually and semantically distinct from source-confirmed listings.

### Required backend behavior

- Convert criteria into provider-specific queries with structured geography and filters (`BE-03`, `BE-04`).
- Record a run ID, provider attempts, query snapshot, retrieval time, and typed outcomes.
- Use abortable requests, overall and provider deadlines, bounded retries, and source health controls.
- Canonicalize and deduplicate listings before ranking.

### States

`queued -> retrieving -> ranking -> completed | partial | failed | cancelled`

### Error paths

- One source fails: retain the other source's results and state the degradation.
- All preferred sources fail: ask whether the user wants an allowed web-discovery fallback; identify the results as such.
- No jobs match: show the searched criteria, suggest concrete ways to broaden them, and preserve the completed empty run.
- The user starts another search: retain the older run in history, but focus the UI on the newer run.

### Functional ownership

Maps to `CAP-03`, `BE-03`, `BE-04`, `API-06` through `API-10`, and `DM-06` through `DM-09`.

## Flow 4: Review and Decide on Search Results

### User goal

Quickly understand which jobs are worth attention and why.

### Required result card

Every listing should show:

- Title, company, location, employment type, salary when available, and a safe source link.
- Source state: **provider-confirmed**, **web-discovered**, or **incomplete/unverified**.
- Retrieved/published freshness where available.
- A directional fit assessment, its evidence basis, key gap, and missing-information warning.
- A clear action to **Save**, **Open listing**, **Research**, or **Prepare application**.

### Match score rules

- A score is not an odds-of-offer probability unless explicitly calibrated and approved.
- The user must be able to see what evidence contributed to the score and what information is missing.
- Provider facts cannot be replaced by model-generated title, company, salary, URL, or source data.
- If the service lacks the actual job description or sufficient resume evidence, it must say the assessment is limited rather than manufacture precision.

### User choices

| Choice | User result |
|---|---|
| Open listing | Leaves JobPilot for the verified/allowed source site in a new tab |
| Save | Adds the role to the user's shortlist; it is not yet an application |
| Prepare application | Opens the job decision workspace |
| Refine search | Creates a child search run; does not erase prior results |
| Hide/not interested | Adds a durable exclusion with an optional reason |

### Functional ownership

Maps to `CAP-04`, `BE-06`, `API-07`, `API-10`, `DM-08` through `DM-10`, and `AI-002`.

## Flow 5: Refine the Search

### User goal

Correct the shortlist without losing what has already been learned.

### User steps

1. The user enters a correction such as "entry level only," "hybrid in Singapore," or "remove agencies."
2. JobPilot shows the interpreted refinement as an editable filter/criterion.
3. The user applies it to create a child search run.
4. The user can compare the new run to the prior run, remove a criterion, or return to prior results.

### Required behavior

- Refinements are versioned criteria, not irreversible prompt text.
- Direct providers receive applicable structured filters, not just the original role string.
- Duplicate suppression uses canonical jobs, not advisory title/company strings.
- Saved, tracked, hidden, and already seen jobs have explicit rules for appearing again.
- Failed refinement leaves the prior completed run intact and offers retry/edit/remove.

### Functional ownership

Maps to `CAP-05`, `BE-04`, `BE-06`, `API-08`, `API-09`, and `DM-06` through `DM-10`.

## Flow 6: Use a Job Decision Workspace

### User goal

Make a grounded decision about one job and prepare truthful, reusable material.

### Entry

The user opens a job from results or the saved shortlist. The workspace binds one canonical job snapshot to one chosen resume version.

### Available actions

| Action | Required user-facing result |
|---|---|
| Match assessment | Evidence-based strengths, gaps, and an honest limited-evidence state where needed |
| Company research | Claims with sources, dates, uncertainty, and careful treatment of reputation-sensitive content |
| Resume tailoring | Proposed edits tied to real resume facts and job requirements; user reviews before reuse |
| Interview preparation | Questions and story angles tied to job competencies and real candidate evidence |
| Application message | A channel-appropriate draft with claims the user can inspect and edit |

### Required behavior

- Each action explains the data it will use and whether an AI or web search will be invoked.
- Outputs retain task, model/prompt version, input resume version, job snapshot, sources, warnings, and timestamp.
- Regenerate creates a new artifact version; it never silently overwrites a reviewed draft.
- Refine creates a child artifact with explicit user instruction and preserved prior version.
- The user can copy, save, rename, delete, or attach an approved artifact to a tracked application.
- JobPilot must not invent qualifications, employers, metrics, or credentials. Claims should link to source resume facts or be labeled as suggestions requiring confirmation.

### Error paths

- Missing resume or job description: explain which action is limited and offer the next useful step.
- AI failure: preserve prior artifacts, show a retryable typed error, and avoid implying that nothing happened.
- Insufficient evidence: return a useful request for missing information, not a fabricated answer.

### Functional ownership

Maps to `CAP-06`, `BE-05`, `BE-06`, `API-11`, `DM-10` through `DM-12`, and `AI-003` through `AI-007`.

## Flow 7: Track the Application Lifecycle

### User goal

Maintain an accurate record of what was considered, applied for, and heard back from.

### User steps

1. The user saves a job while deciding whether to apply.
2. After applying externally, the user records **Applied** with the actual submitted date.
3. The user records interview, offer, rejection, no response, and explicit reopen events as they occur.
4. The user can add notes, deadlines, and links to approved artifacts.

### Required behavior

- **Saved** and **Applied** are distinct states; tracking a listing must not imply that an application was submitted.
- Status changes append immutable events rather than overwrite history.
- The application is idempotently linked to a canonical job and source snapshot.
- The user can correct a mistaken event with a visible audit trail, not silent historical loss.
- Deletion/export behavior is explicit and consistent with the chosen retention policy.

### State model

```text
Saved -> Applied -> Interview -> Offer
Applied -> Rejected | No response
Interview -> Rejected
Rejected | No response -> Applied only through explicit reopen
```

### Functional ownership

Maps to `CAP-07`, `BE-07`, `API-12` through `API-15`, and `DM-13` through `DM-14`.

## Flow 8: Learn From the Search in Search HQ

### User goal

Use real search history to decide what to improve next, without being misled by small samples or invented benchmarks.

### User experience

1. JobPilot first shows deterministic metrics: submitted applications, ever reached interview, offers, response timing, and current funnel by cohort.
2. If the sample is too small, it says so and recommends collecting more evidence rather than diagnosing causes.
3. The user may request a diagnosis. AI interpretation clearly separates measured facts, hypotheses, and suggested actions.
4. The user may request role strategy. Market-demand claims include source/date/coverage and confidence, and recommendations identify the resume evidence behind them.
5. The user can turn an approved strategy recommendation into a new search goal or refinement.

### Required behavior

- Metrics derive from immutable application events, not current statuses.
- Benchmarks are sourced, geography/role-specific where possible, and omitted when not defensible.
- Diagnoses and strategy outputs are saved as versioned artifacts, not overwritten in one shared panel.
- Each output exposes its data range, sample size, source evidence, uncertainty, and generation date.

### Functional ownership

Maps to `CAP-08`, `BE-05`, `BE-06`, `BE-07`, `API-15`, `API-16`, `AI-008`, and `AI-009`.

## Persistent State Versus Temporary UI State

| Must persist as a user-owned record | May remain temporary UI state |
|---|---|
| Profile and resume versions | Open accordion panels |
| Consent and connection state | Loading animation/message |
| Search runs, criteria snapshots, provider outcomes | Input focus and scroll position |
| Canonical job/source snapshots and saved/hidden preferences | Unsaved draft text clearly marked as draft |
| Approved generated artifacts and their versions | Transient notification banners |
| Applications and status events | Expanded result-card layout |
| Export/deletion requests and audit evidence | In-flight progress display |

## Cross-Flow Failure Rules

- Preserve the last successful user-owned record when a new operation fails.
- Never overwrite a completed search, generated artifact, or application event in place without explicit versioning or confirmation.
- Distinguish user-cancelled, provider-degraded, empty-result, invalid-input, privacy-blocked, and system-failed states.
- Show actionable recovery: retry, change criteria, edit input, switch source policy, wait for provider recovery, or continue without the unavailable feature.
- Keep all external-source and AI failures out of generic messages when a safe explanation is possible.

## End-to-End Acceptance Criteria

1. A user can understand and control external AI processing before uploading a resume.
2. A saved profile and active resume version are consistently used across search, per-job tools, and Search HQ.
3. Every search result shows identity, provenance, freshness state, and safe handoff link.
4. A partial source failure still returns healthy results with visible degradation.
5. Refining creates a recoverable child run and never erases an earlier completed run.
6. Every generated artifact is grounded, versioned, reviewable, and never automatically submitted or sent.
7. Saved and Applied are distinct; historical funnel metrics remain correct after status changes.
8. Diagnosis and strategy disclose sample size, evidence, confidence, and limitations.
9. The user can export or delete the personal data and artifacts the system stores.
10. The complete journey is usable with keyboard and assistive technology, and all important state changes are announced.

## Decisions This Flow Depends On

- `DEC-01` through `DEC-06`: deployment, identity, storage, privacy, credentials, and resume lifecycle.
- `DEC-07`: approved job-source access and attribution.
- `DEC-08` and `DEC-09`: tracker state machine and metric semantics.
- `DEC-10`: URL and web-discovery policy.
- `DEC-11` and `DEC-12`: retention/deletion and usage budgets.
- `DEC-13`: fit-score semantics.
- `DEC-14`: accessibility and supported-browser target.

## Relationship to Existing Discovery Documents

- The current prototype behavior remains in `01-functional-inventory.md`.
- Backend ownership remains in `02-backend-boundary-map.md`.
- AI task detail remains in `03-ai-task-catalog.md`.
- Data and integration contracts remain in `04-data-and-integration-contracts.md`.
- Risks and decisions remain in `05-risks-assumptions-and-decisions.md`.

This document is the user-experience contract that those technical documents should serve.
