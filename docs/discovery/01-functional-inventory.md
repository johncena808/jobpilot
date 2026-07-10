# JobPilot Functional Inventory

## Scope

This document records the behavior expressed by `jobpilot.html`. External services were not executed, so statements about provider behavior are static observations of the code.

Classification:

- **Observed** — directly implemented in HTML, CSS, or JavaScript.
- **Intent** — promised or strongly implied by interface copy and workflow design.
- **Derived** — behavior a production implementation would need to guarantee.
- **Decision** — unresolved product choice tracked in `05-risks-assumptions-and-decisions.md`.

## Product Intent

JobPilot presents itself as a Singapore-focused job-search command center. Its intended journey is:

1. Connect an AI provider.
2. Enter a target role and candidate profile.
3. Upload or paste a resume.
4. Retrieve current jobs from job sources.
5. Rank jobs against the candidate profile.
6. Refine the search conversationally.
7. Generate per-job application assistance.
8. Track applications and outcomes.
9. Diagnose conversion problems and role strategy.

The product assists with discovery and preparation; it does not submit applications. External listing links, copied generated text, and manual tracker updates are its handoff points (`jobpilot.html:1271`, `jobpilot.html:1304`, `jobpilot.html:1593`).

## Capability Summary

| ID | Capability | Primary outcome |
|---|---|---|
| `CAP-01` | AI provider connection | Establish an AI-enabled browser session |
| `CAP-02` | Candidate profile and resume | Capture and restore the candidate context |
| `CAP-03` | Job discovery | Retrieve jobs from direct providers or web fallback |
| `CAP-04` | Ranking and result review | Present scored, source-aware job matches |
| `CAP-05` | Search refinement | Correct criteria and rerun without repeating results |
| `CAP-06` | Per-job AI tools | Score, research, tailor, prepare, and draft |
| `CAP-07` | Application tracking | Maintain application state and funnel metrics |
| `CAP-08` | Search HQ | Diagnose conversion and reassess target roles |

## CAP-01 — AI Provider Connection

### User outcome

The user connects an Anthropic API key so AI-backed workflows can run (`jobpilot.html:607`).

### Observed behavior

- A password field accepts the key; Enter or the **Connect** button invokes connection (`jobpilot.html:614`, `jobpilot.html:755`).
- Empty values are rejected. Nonempty values must begin with `sk-ant-`; no provider request verifies the credential (`jobpilot.html:735`, `jobpilot.html:740`).
- A format-valid value is retained in `_apiKey`, the field is disabled, and only the final four characters remain visible (`jobpilot.html:745`).
- The key exists only in page memory and is lost on reload (`jobpilot.html:727`).
- AI requests are sent directly from the browser to Anthropic with `anthropic-dangerous-allow-browser` (`jobpilot.html:831`, `jobpilot.html:841`).
- If no key exists, the code assumes a special preview runtime may inject authentication (`jobpilot.html:760`).
- There is no disconnect, replace-key, or reconnect flow without reloading.
- API failures become visible only when a later AI-backed action executes (`jobpilot.html:846`).

### States

`disconnected -> input_error | format_accepted -> request_success | request_failure`

The UI labels `format_accepted` as connected even though the provider has not validated the key.

### Intent and decisions

- Intent: the key stays in memory and is sent only to Anthropic (`jobpilot.html:611`).
- `DEC-01`: deployment mode must distinguish local/BYOK from authenticated hosted operation.
- `DEC-05`: decide whether production uses platform credentials, user credentials, or both.
- The backend must expose provider connection state without returning reusable secrets.

## CAP-02 — Candidate Profile and Resume

### User outcome

The user supplies a target role, resume, salary expectation, and location for all downstream analysis (`jobpilot.html:621`).

### Inputs and validation

| Input | Observed rule |
|---|---|
| Target role | Required only when search starts (`jobpilot.html:1025`) |
| Resume text | Optional for search; required for scoring, tailoring, prep, and role strategy |
| Resume file | Picker accepts PDF, TXT, Markdown, `text/plain`, and PDF MIME (`jobpilot.html:628`) |
| Salary | Optional unparsed free text (`jobpilot.html:636`) |
| Location | Free text; defaults to `Singapore` (`jobpilot.html:640`) |

### Resume ingestion

- TXT and Markdown are read locally and replace the textarea (`jobpilot.html:914`).
- PDF files above 8 MiB are rejected (`jobpilot.html:925`).
- Accepted PDFs are base64-encoded in the browser and sent in full to Claude for text extraction (`jobpilot.html:929`, `jobpilot.html:936`).
- Extraction below 40 characters is treated as unreadable or scanned (`jobpilot.html:941`).
- There is no OCR fallback, malware scan, content sniffing, text-file size limit, checksum, extraction confidence, or extraction review step.
- A live word count is shown for the textarea (`jobpilot.html:1709`).

### Profile state and persistence

- Starting a search snapshots current fields into `S.profile` and attempts to persist the full profile, including resume text (`jobpilot.html:1029`).
- Storage uses host-specific `window.storage`; failure or absence silently falls back to page-memory `memStore` (`jobpilot.html:707`, `jobpilot.html:716`).
- Initialization restores fields from storage, but does not assign the restored profile to `S.profile` (`jobpilot.html:1717`).
- Editing fields or uploading a resume after search changes the controls, not the active profile snapshot. Per-job and Search HQ actions continue using stale `S.profile` until search runs again.
- Most AI tasks receive only the first 1,200 JavaScript characters through `resumeBrief()` (`jobpilot.html:901`).

### States

`empty -> editing -> file_reading | pdf_extracting -> ready -> snapshotted -> restored_visual_only`

File states include `unsupported`, `too_large`, `extraction_failed`, and `loaded`.

### Intent and decisions

- Intent: every insight is based on the resume (`jobpilot.html:625`). The hidden 1,200-character limit contradicts this.
- Intent: the profile is available across sessions. This is not guaranteed in a normal browser.
- `DEC-02`: choose device-local, cloud, or synchronized storage.
- `DEC-06`: define resume formats, extraction, OCR, review, versioning, and deletion.
- `DEC-11`: define retention, export, correction, and deletion service levels.

## CAP-03 — Job Discovery

### User outcome

The user obtains current job candidates for the target role and location.

### Entry and loading

- Search starts from **Find my best fits** or Enter in the target-role field (`jobpilot.html:645`, `jobpilot.html:1700`).
- Only target role is required (`jobpilot.html:1025`).
- The button disables and a `role="status"` region cycles loading messages every four seconds (`jobpilot.html:648`, `jobpilot.html:776`).
- Enter can call `analyze()` even while the button is disabled, so overlapping runs remain possible.

### Provider routing

- A case-insensitive substring check for `singapore` controls direct-provider usage (`jobpilot.html:1075`).
- Singapore searches call JobStreet and MyCareersFuture concurrently for up to 12 records each (`jobpilot.html:1080`).
- Other locations skip both providers and rely on AI web search.
- JobStreet tries current and legacy frontend endpoints sequentially, each with a nominal nine-second timeout (`jobpilot.html:959`, `jobpilot.html:970`).
- MyCareersFuture uses one endpoint with the same nominal timeout (`jobpilot.html:1004`).
- The direct providers receive only the raw role string. Salary, location details, refinements, resume, and exclusions are not translated into provider filters (`jobpilot.html:1085`).
- One successful provider is sufficient to continue in provider-first mode. Provider failures are console-only (`jobpilot.html:1088`).

### Fallback and ranking handoff

- If provider listings exist, the AI is asked to prefer them and may add one stronger web result (`jobpilot.html:1128`).
- If no direct listings exist, the AI is asked to perform two or three web searches across named boards (`jobpilot.html:1135`).
- Search always enables the Anthropic web-search tool, including provider-first mode (`jobpilot.html:1169`).
- A failed AI request or parse is immediately retried once; there is no error classification, delay, or provider fallback (`jobpilot.html:1166`).
- Final failure keeps any previous result cards visible and displays a general error (`jobpilot.html:1197`).

### Reliability limits

- `withTimeout()` rejects but does not abort the underlying request (`jobpilot.html:996`).
- Response-body parsing occurs outside the nominal timeout.
- There is no run ID, idempotency key, cancellation, stale-response guard, or overall deadline.
- Non-Singapore routing, provider-empty results, and provider failure all receive the same fallback label.

### Intent and decisions

- Intent: listings are real, current, and preferably source-confirmed (`jobpilot.html:1164`).
- `DEC-07`: confirm job-source access rights, attribution, freshness, and service expectations.
- The backend must return typed provider outcomes: success, empty, skipped, timeout, rate-limited, HTTP error, parse error, and cancelled.

## CAP-04 — Ranking and Result Review

### User outcome

The user sees up to five best-fit jobs, ranked with a verdict, reason, gap, source, and listing handoff.

### Ranking input

- Candidate input includes role, location, salary, a 1,200-character resume prefix, refinements, and up to 25 shown title/company pairs (`jobpilot.html:1107`, `jobpilot.html:1121`).
- Direct-provider summaries contain title, company, salary, type/level, and either up to six skills or a 120-character teaser (`jobpilot.html:1063`).
- Publication date, source URL, complete job description, and complete resume are not ranking inputs.
- The prompt asks for a 0–100 score based on role match, seniority, skill overlap, and salary alignment (`jobpilot.html:1143`).

### AI response and provenance

- Expected JSON contains a verdict and five jobs with `vIndex`, identity, source, salary, type, score, reason, gap, and URL (`jobpilot.html:1145`).
- JSON is extracted and partially salvageable, but no schema validates field presence, result count, enums, score type, uniqueness, URL, or cross-field integrity (`jobpilot.html:871`).
- For direct listings, the model returns a positional `vIndex`; the browser reattaches source URL, provider, salary, and type and sets `verified=true` (`jobpilot.html:1176`).
- Title and company are not checked against the selected provider record. “Verified” therefore means that the model supplied an in-range index, not that the displayed listing identity was verified.
- Web-search jobs retain model-produced URLs and source labels without independent verification.

### Presentation

- Results display count, target role, refinement count, batch source chip, verdict, and score-sorted cards (`jobpilot.html:1214`).
- Scores are coerced and clamped to 0–100 for display (`jobpilot.html:1246`).
- Cards show title, company, source, optional salary/type, reason, optional gap, actions, and optional listing link (`jobpilot.html:1249`).
- Missing required fields do not invalidate a card; missing title/company become blank and missing/non-numeric score becomes zero.
- Listing links open in a new tab with `rel="noopener"`, but URL scheme and hostname are not validated (`jobpilot.html:1271`).
- Results auto-scroll into view without moving focus or announcing replacement through an ARIA live region (`jobpilot.html:1319`).

### Intent and decisions

- Intent: fit scores are decision support, not guarantees (`jobpilot.html:688`).
- `DEC-10`: define allowed URL schemes/hosts and web-discovered listing policy.
- `DEC-13`: decide whether scores are directional indicators or calibrated probabilities.
- Production results require canonical job IDs, field-level provenance, strict schemas, evidence, uncertainty, and explicit partial/degraded status.

## CAP-05 — Search Refinement

### User outcome

The user corrects the search conversationally without re-entering the full profile.

### Observed behavior

- Free-text refinement is submitted by button or Enter (`jobpilot.html:663`, `jobpilot.html:1703`).
- Blank input only refocuses the field. An active `S.profile` is required (`jobpilot.html:1043`).
- Each refinement is appended to `S.refinements`, displayed as a tag, and treated as cumulative (`jobpilot.html:1049`).
- Refinements override conflicting original profile criteria in the AI prompt (`jobpilot.html:1115`).
- Every refinement reruns direct-provider retrieval and ranking.
- Direct-provider queries still receive only the original role string; refinements influence AI selection rather than provider filters.
- Previously shown title/company pairs are passed as advisory exclusions and retained to a maximum of 25 (`jobpilot.html:1121`, `jobpilot.html:1194`).
- There is no deterministic returned-result duplicate check.
- A failed refinement remains active and visible. There is no edit, remove, undo, or reset control except starting a new top-level search.
- Refinements, shown-job history, and result lineage are page-memory only.

### States

`idle -> refinement_added -> provider_search -> ranking -> completed | failed_retained`

### Intent and decisions

- Intent: a cumulative correction loop that avoids showing the same jobs.
- Production requires immutable parent/child search-run lineage, deterministic exclusions, cancellation, and explicit handling of failed refinements.

## CAP-06 — Per-Job AI Tools

### User outcome

Each job card can produce resume scoring, company research, resume tailoring, interview preparation, or an application message (`jobpilot.html:1206`).

### Shared behavior

- Match scoring, tailoring, and interview preparation require a resume in the active profile snapshot. Research and drafting do not (`jobpilot.html:1469`).
- First activation opens the output panel and executes the task. Later activation toggles cached content (`jobpilot.html:1327`).
- Multiple panels may remain open.
- Regenerate repeats the base prompt. The `isRegen` argument has no behavioral effect (`jobpilot.html:1469`).
- Successful plain-text outputs expose inline refinement. Refinement sends up to 900 characters of previous output plus the user note (`jobpilot.html:1512`).
- Match-score refinement is not exposed.
- Failed generation leaves a retryable panel. Failed refinement preserves the old text and appends an error (`jobpilot.html:1504`, `jobpilot.html:1526`).
- Copy uses the Clipboard API with an `execCommand` fallback and reports success even if the final fallback fails (`jobpilot.html:800`).
- Outputs exist only on the current rendered job objects and are lost when results rerender (`jobpilot.html:1245`).

### Tool-specific outcomes

| AI task | Output | Key limitation |
|---|---|---|
| `AI-003` Resume match | Current/projected score, four dimensions, changes, caveat | No actual job description; condensed copy loses full breakdown |
| `AI-004` Company research | Overview, culture, recent events, red flags, fit | No citations, retrieval dates, or company entity resolution |
| `AI-005` Resume tailoring | Summary, skills, certs, rewritten bullets, cuts, ATS terms | Uses truncated resume and no job description |
| `AI-006` Interview preparation | Questions, stories, weak spot, candidate questions | Uses job identity rather than responsibilities/requirements |
| `AI-007` Application message | Message under 120 words | Can run without resume; claims are not validated |

Detailed contracts are in `03-ai-task-catalog.md`.

### Intent and decisions

- Intent: never invent employers, numbers, credentials, or experience (`jobpilot.html:1385`, `jobpilot.html:1414`).
- Decide whether generated artifacts persist, version, and remain associated with tracked applications.
- Production must retain evidence links and validate generated claims against structured resume and listing facts.

## CAP-07 — Application Tracking

### User outcome

The user records job applications, updates their status, and sees basic funnel metrics.

### Record creation and identity

- **+ Track** creates an object containing generated ID, title, company, source, URL, current date, and status (`jobpilot.html:1553`).
- New records begin as `Applied`, despite the available `Saved` status and bookmark-like wording (`jobpilot.html:1560`).
- Duplicate detection uses case-sensitive exact title/company equality (`jobpilot.html:1550`).
- Previously tracked results do not initialize their card buttons as already tracked.

### Status and deletion

- Allowed statuses are Saved, Applied, Interview, Offer, Rejected, and No response (`jobpilot.html:1535`).
- Any status can transition directly to any other status.
- Only the current status is stored; there is no event history, reason, timestamp, note, deadline, or reopen semantic.
- Removal is immediate with no confirmation or undo (`jobpilot.html:1605`).

### Metrics

- Applied = every record not currently Saved.
- Interviews = records currently Interview or Offer.
- Interview rate = current Interview/Offer divided by current non-Saved records.
- Dead = records currently Rejected or No response (`jobpilot.html:1577`).
- Moving an interviewed record to Rejected erases its historical interview from the metric.

### Persistence and accessibility

- The UI promises on-device cross-session persistence (`jobpilot.html:674`).
- Actual durability depends on `window.storage`; failures silently degrade to memory and corrupt data silently becomes an empty tracker (`jobpilot.html:1537`, `jobpilot.html:1545`).
- Status selects are unlabeled. Remove controls rely on a multiplication symbol and `title` (`jobpilot.html:1597`).
- There is no pagination, sorting, filtering, import, export, notes, or size limit.

### Intent and decisions

- Intent: tracker history provides evidence for Search HQ.
- `DEC-08`: define the application state machine and initial status.
- `DEC-09`: define funnel metrics and no-response semantics.
- Production metrics must derive from immutable status events, not current state.

## CAP-08 — Search HQ

### User outcome

The user asks why applications are not converting and whether another target role would offer better odds.

### Search diagnosis (`AI-008`)

- At least one tracked record is required, including a Saved-only record (`jobpilot.html:1621`).
- Inputs include current status counts, up to 12 role titles, inferred date range, target role, and truncated resume (`jobpilot.html:1625`).
- The denominator excludes Saved, but role titles and date range include all records.
- The AI is asked to compare conversion against “typical” rates without web search or a supplied benchmark (`jobpilot.html:1640`).
- Output is plain text in a shared, non-persistent HQ panel.

### Role strategy (`AI-009`)

- Requires `S.profile` and its resume, so visually restored fields alone do not enable it (`jobpilot.html:1664`, `jobpilot.html:1717`).
- Inputs include target role, location, truncated resume, and up to ten tracked role titles (`jobpilot.html:1674`).
- The AI is asked to search current demand and propose adjacent roles and skills (`jobpilot.html:1680`).
- Search citations, query details, counts, and retrieval dates are discarded.
- Output overwrites diagnosis in the shared HQ panel and is not persisted.

### Intent and decisions

- Intent: provide direct, evidence-based corrective advice while admitting insufficient evidence.
- Define minimum sample size, benchmark source, cohort logic, and confidence requirements.
- Decide whether diagnosis and strategy outputs are retained, timestamped, copied, compared, or converted into new refinements.

## Cross-Cutting User Experience

### Error and recovery

- Loading is announced through `role="status"`; errors, replaced results, generated outputs, tracker changes, and HQ output are not live-announced.
- Provider degradation is mostly hidden behind console warnings and a generic web-fallback label.
- Persistence failures do not reach the user.
- Most AI tasks rely on manual regeneration; only ranking automatically retries.

### Keyboard and accessibility

- Enter shortcuts exist for API key, target role, search refinement, and inline output refinement.
- API key and tracker status controls lack accessible labels.
- The upload control is a label targeting a `display:none` input and is not reliably keyboard focusable.
- Dynamic accordions lack initial `aria-expanded`, `aria-controls`, panel IDs, and region labeling.
- Static CSS includes normal-text color combinations below WCAG AA and incomplete reduced-motion handling.

### Responsive behavior

- Layout rules target 560px, 640px, and 900px breakpoints.
- Profile fields, API key controls, result actions, tracker rows, metrics, and HQ actions reflow.
- Static risks remain around 40px controls, non-wrapping inline refinement, negative mobile margins, and unbounded generated text.

## Functional Acceptance Themes

Future acceptance criteria should verify:

1. Current profile state is explicit and consistent across restore, edit, search, and AI actions.
2. Every external transmission has accurate disclosure, consent, minimization, and audit evidence.
3. Job results retain canonical identity, source evidence, freshness, and URL safety.
4. Search runs are cancellable, idempotent, ordered, and visibly degraded when providers fail.
5. AI outputs are schema-valid, evidence-grounded, versioned, and honest about insufficient data.
6. Application metrics remain historically correct across status transitions.
7. All dynamic operations work with keyboard and assistive technology.
