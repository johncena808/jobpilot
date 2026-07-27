---
id: STUDY-TECH-002
status: reviewed
owner: technical-research
last-reviewed: 2026-07-21
authority: evidence
method: read-only repository inspection, aggregate report analysis, dry-run discovery, and fixture-free unit-test execution
scope: full-stack, backend, data engineering, QA, CI/CD, observability, and evaluation readiness
limitations: No live portal request, broad scraping, source-permission assumption, production load test, or user study was performed.
links:
  - ./repository-adapter-quality-observation.md
  - ./quality-safety-accessibility-controls.md
  - ../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md
  - ../../../00-governance/source-policy.md
  - ../../../00-governance/product-guardrails.md
---

# Technical Readiness and Evaluation Study

## Research Question

What does the current JobPilot repository prove technically, what remains unproven, and what synthetic evaluation and CI evidence is required before design or build decisions rely on the existing job-source adapters?

## Method and Evidence Date

This study inspected the repository on **21 July 2026** without making live portal requests or modifying adapter code. It examined the shared data classes, all direct portal directories, the bundle runner, committed performance reports, fixtures, tests, repository automation files, and the HTML prototype.

Two bounded checks were run:

- `python -B -m pytest job-portals/careers-gov/tests/test_careers_gov.py -q -p no:cacheprovider` with bytecode writing disabled: **31 tests passed in 0.24 seconds**.
- `python -B job-portals/run_job_portal_bundles.py --dry-run --max-bundles 6` with bytecode writing disabled: the runner discovered **33 adapters** and listed six configured query bundles; no portal request was made.

The adapter code, test file, runner, reports, and HTML prototype were introduced or last changed together in repository commit `ab218d0` on **20 July 2026 at 00:05:21 +08:00**. The committed reports themselves carry generation timestamps from **19 July 2026, 15:24:24 to 15:45:31 UTC**.

## Readiness Verdict

The repository is a useful **technical experiment and candidate adapter library**. It is not evidence of a launch-ready job-hunting application, permitted ingestion service, semantically reliable job dataset, representative Singapore job-market coverage, or validated user value.

| Dimension | Evidence present | Readiness conclusion |
|---|---|---|
| Executable surface | 33 portal directories; each contains `jobsearch.py` and `jobdetails.py`; the dry-run discovers all 33. | Candidate capability exists, but entrypoint presence is not implementation or launch proof. |
| Source permission | A separate source review classifies major portal paths as unavailable, partner-gated, experimental, market-analysis-only, or scraper-prohibited. | Executability does not grant access, retention, redistribution, or launch permission. No listing source is currently established as an approved launch feed. |
| Data contract | All 33 search scripts use `SearchOutput`; all 33 detail scripts use `DetailOutput`. | A shared Python shape exists, but it is not versioned, externally specified, validated, or provenance-complete. |
| Semantic correctness | Reports check process exit and presence of fields. Known samples return unrelated or repeated detail records. | Unproven, with confirmed relevance and identity defects. |
| Industry coverage | Reports test software engineering, data/AI, and finance/risk queries. | Not representative of Singapore citizens across healthcare, education, social services, retail, hospitality, customer operations, transport, logistics, manufacturing, built environment, public, community, and regulated work. |
| Reliability | 63 of 99 recorded searches passed; 27 failed and 9 returned no results. All 63 attempted details reported a pass. | Mixed and fragile; a detail pass does not prove correct or complete content. |
| Automated tests | One portal test file contains 31 passing helper/schema tests. | A narrow unit-test foothold, not adapter-fleet, fixture, integration, semantic, or end-to-end coverage. |
| Reproducible environment | Python, pytest, and Playwright were available on the inspecting machine. | The repository has no dependency manifest, version lock, packaging contract, or environment bootstrap evidence. |
| CI/CD | No checked-in workflow, test configuration, build recipe, container definition, or release evidence was found. | No repeatable CI gate or deployable product path is established. |
| Provenance and lineage | Portal name, URLs, source ID, and some source metadata are available. | Retrieval time, raw-source reference, content hash, field lineage, source permission, confidence, and schema version are missing from the common contract. |
| Observability and operations | Scripts print JSON and warnings; reports record exit code, elapsed time, and stderr. | No durable run ID, structured event store, health signal, trace, metric, alert, freshness monitor, error taxonomy, or incident evidence exists. |
| User value | `jobpilot.html` demonstrates interface ideas and calls portal and Anthropic endpoints from the browser. | Prototype behaviour is inspiration only. It does not establish a secure backend, persistent workflow, accessibility, usefulness, or safe automation. |

## Repository Capability Inventory

### Adapter breadth and implementation depth

The direct `job-portals/` inventory contains **33 portal folders**, excluding `shared`. All 33 contain search and detail entrypoints plus `flow.md`, `status.md`, and `performance_report.json`.

Breadth is uneven:

- Eight portal pairs are minimal placeholder implementations of approximately 34 search lines and 30 detail lines: Credit Agricole CIB, DBS, HSBC, HTX, IMDA, Maybank, Tech Careers Smart Nation, and Wellfound.
- Eleven detail entrypoints are under 50 lines; the additional short implementations include GrabJobs, JobsCentral, and NodeFlair.
- Adapter code contains at least **87 fixed `wait_for_timeout(...)` calls**, **186 broad `except Exception` handlers**, and **60 `sys.exit(...)` calls**. These patterns make timing, failure classification, and recovery difficult to evaluate consistently.
- No common retry/backoff, rate-limit, circuit-breaker, adapter-health, or fleet-level metrics framework was found.

The bundle runner at [`job-portals/run_job_portal_bundles.py`](../../../../job-portals/run_job_portal_bundles.py) dynamically imports adapters and runs them sequentially. It defaults to no random seed when selecting detail records, so repeated runs can select different records. It deduplicates by portal and URL, not by normalized cross-source job identity.

### Benchmark evidence

The 33 committed `performance_report.json` files record three query bundles per portal:

1. software engineer / Technology;
2. data scientist / Data and AI; and
3. financial analyst / Finance and Risk.

Aggregate report results are:

| Measure | Recorded result |
|---|---:|
| Search attempts | 99 |
| Search passes | 63 |
| Search no-result outcomes | 9 |
| Search failures | 27 |
| Detail attempts | 63 |
| Detail passes | 63 |
| Detail failures | 0 |
| Details not run after unsuccessful search | 36 |

Nineteen portals recorded three search passes, three were partial, two returned no results for all three bundles, and nine failed every search. Many placeholder adapters failed with `ModuleNotFoundError: No module named 'shared'` when invoked as direct scripts, exposing a working-directory/import-path assumption. eFinancialCareers recorded timeouts, while GrabJobs and NodeFlair recorded no-result outcomes with Cloudflare warnings.

The report's definition of success is too weak for product use:

- Search passes mean exit code zero and a non-empty result list.
- Detail passes mean exit code zero and record the names of emitted fields, not their non-null values or their relationship to the selected search record.
- Seven successful portals reused the same detail URL for all three unrelated bundles: Careers@Gov, CSA Careers, GovTech Careers, JobsCentral, MDDI Career Options, Thoughtworks Careers, and YC Jobs.
- The companion [adapter-quality observation](./repository-adapter-quality-observation.md) records concrete semantic defects: JobStreet returned the same Class 4 driver detail for all three queries, and Careers@Gov returned the same business-process role.

No checked-in generator was found for the exact committed `performance_report.json` format. The current bundle runner emits a different JSON shape to standard output. Therefore, the 33 reports are historical evidence but are not currently reproducible through a documented repository command.

### Test and fixture evidence

Only [`job-portals/careers-gov/tests/test_careers_gov.py`](../../../../job-portals/careers-gov/tests/test_careers_gov.py) is present as a test file. Its 31 passing tests exercise helper functions and schema construction. Although the test module refers to saved HTML fixtures, it does not open or reference the repository fixture files.

Six HTML fixture files exist across four portal folders: Careers@Gov, CSA Careers, GovTech Careers, and MDDI Career Options. They do not yet form a connected, versioned regression corpus for the 33-adapter surface.

### Build, automation, and product evidence

The repository contains no checked-in `pyproject.toml`, requirements file, lockfile, pytest configuration, tox configuration, pre-commit configuration, Dockerfile, Makefile, or GitHub Actions workflow. No deployable backend service, authenticated user model, persistent job/application store, scheduling/queue mechanism, or operational release definition was found.

The single-file [`jobpilot.html`](../../../../prototypes/legacy-single-file/jobpilot.html) asks the user for an Anthropic API key, uses `anthropic-dangerous-allow-browser`, calls Anthropic directly from the browser, and attempts browser-side calls to JobStreet and MyCareersFuture. It also conditionally uses `window.storage`. This demonstrates a prototype interaction, not an acceptable production secret boundary, permitted source integration, durable data model, or backend architecture.

## Data Contract and Provenance Gaps

[`job-portals/shared/__init__.py`](../../../../job-portals/shared/__init__.py) defines the common dataclasses. The shared fields are useful starting points, but the contract lacks:

- a schema identifier and version;
- retrieval/capture time and listing-observed time;
- source permission and launch classification;
- canonical raw-record reference or immutable content hash;
- field-level source lineage and transformation history;
- extraction confidence and explicit `unknown` reason;
- locale, currency, salary period, and normalized enum definitions;
- validation rules for required versus optional fields;
- lifecycle state such as active, expired, removed, or unavailable;
- cross-source canonical identity and duplicate provenance.

The gaps already create inconsistent semantics. Sixteen search adapters explicitly emit `source_id=None`. The MyCareersFuture search adapter maps salary into the generic `summary` field. Some adapters create a `captured_at` value in an intermediate payload, but the shared dataclasses cannot retain it. Field presence in JSON therefore cannot be treated as field correctness.

Before design freeze, the team needs a source-record envelope that distinguishes:

1. source facts copied under an approved policy;
2. normalized fields and their transformation rules;
3. model-produced extraction or inference;
4. candidate-entered information; and
5. unknown, unavailable, stale, or conflicting data.

This study does not select the final storage or service architecture.

## Principal Failure Modes to Evaluate

| Failure mode | Existing signal | Required evidence |
|---|---|---|
| Unrelated detail selected for a search result | Confirmed JobStreet and Careers@Gov examples; repeated URLs across bundles. | Search-to-detail identity assertion using source ID, canonical URL, title/company comparison, and expected mismatch failures. |
| Adapter runs but returns placeholder or partial fields | Key-presence-only detail reports and short placeholder files. | Required-field semantics, completeness distributions, and explicit unknown reasons. |
| Source blocks automation or terms prohibit it | Cloudflare, sign-in walls, and the separate terms review. | Written source approval and an approved integration route before any live CI or product ingestion. |
| Direct-script import depends on working directory | Repeated `No module named 'shared'` benchmark failures. | Packaged import contract tested from a clean environment. |
| Selector drift and timing fragility | Fixed sleeps, CSS selectors, broad exception handling, and timeouts. | Versioned fixtures, deterministic parser tests, classified errors, and permitted canary monitoring. |
| Duplicate or stale listings are treated as current facts | URL-only in-portal deduplication and no common retrieval time. | Canonical identity, observed-at/expired-at semantics, freshness policy, and removal tests. |
| External content manipulates an AI step | Job descriptions are untrusted web content. | Prompt-injection fixtures proving content cannot override instructions, expose secrets, or trigger actions. |
| Silent degradation misleads the job seeker | No fleet health or visible degradation contract. | Explicit availability status, last-checked time, fallback behaviour, and user-facing error acceptance tests. |
| Prototype leaks a provider credential or bypasses a trusted backend | Browser-held Anthropic key and direct cross-origin calls. | Server-side secret boundary or a no-secret local design, threat model, log inspection, and negative tests. |
| Results favour only technology and finance pathways | Three benchmark bundles. | Synthetic multi-industry corpus and stratified quality reporting. |

## Synthetic Evaluation Plan

The next evaluation should be deterministic, network-free, and based on synthetic or permission-cleared fixtures. It is evaluation evidence, not a final architecture.

### Corpus

Create a versioned corpus with at least six Singapore industry clusters already named in the [quality and safety controls](./quality-safety-accessibility-controls.md):

- finance and regulated professional services;
- healthcare, education, and social services;
- retail, hospitality, and customer operations;
- transport, logistics, manufacturing, and built environment;
- technology and data;
- public, community, and regulated roles.

Each cluster should include entry-level, experienced, career-switch, return-to-work, mature-worker, and accessibility contexts. Include positive and negative cases for missing salary, salary-period ambiguity, licences, shifts, contract duration, duplicate postings, changed or expired jobs, redirect changes, inconsistent dates, malicious prompt text, scam indicators, Unicode, very long content, missing sections, and temporary source failure.

Every fixture needs a reviewed golden record with canonical identity, expected source facts, normalized values, explicit unknowns, expected warnings, lifecycle state, retrieval metadata, and permitted transformations. Do not include real candidate personal data.

### Evaluation layers and initial gates

| Layer | Evidence to produce | Initial gate before a design relies on it |
|---|---|---|
| Contract | Machine-readable schema tests and compatibility report. | 100% of accepted records validate; incompatible changes require an explicit version change. |
| Provenance | Mandatory source envelope and field-lineage assertions. | 100% of source-derived fields carry the required record-level provenance; no fabricated source facts. |
| Parser | Per-adapter fixture tests for content extraction. | Deterministic output from the same fixture; material omission and invalid normalization are reported. |
| Search/detail identity | Golden relationship tests. | Zero known unrelated-detail substitutions; mismatches fail rather than silently pass. |
| Duplicate/freshness | Cross-source identity, expiry, removal, and conflict cases. | Duplicate lineage is retained; expired or unavailable listings are never presented as freshly verified. |
| Semantic comparison | Reviewed requirements, responsibilities, salary, location, and work-arrangement labels. | Report precision, recall, omission, and unsupported-claim rates by industry; thresholds are set only after a reviewed baseline. |
| Safety and privacy | Prompt-injection, secret-leak, unsupported-resume-claim, and PII-overcollection cases. | External text cannot issue instructions or actions; unsupported facts and unnecessary personal data are rejected. |
| Failure/degradation | Timeout, block, malformed payload, partial record, and provider outage injection. | Every expected failure receives a stable class and visible degraded state; no silent success. |
| Accessibility and user control | Keyboard, screen-reader, focus, status, zoom/reflow, clear-error, and explicit-action checks. | No critical WCAG 2.x AA blocker in the selected end-to-end task; no application-state mutation without deliberate user action. |

All metrics should be segmented by industry and candidate context. A high aggregate score must not hide a weak cluster. Interview or offer rate is not a valid technical gate for this evaluation.

## CI Evidence Plan

### Pull-request lane: deterministic and network-free

A clean CI environment should install from a pinned dependency contract and produce:

1. formatting, lint, syntax, type, and import checks;
2. schema compatibility and contract tests;
3. unit and fixture parser tests for every adapter claimed as supported;
4. search/detail identity, duplicate, freshness, and semantic golden tests;
5. prompt-injection, unsupported-claim, privacy, and degraded-mode tests;
6. deterministic rerun hashes for the same fixture corpus;
7. secret scanning, dependency vulnerability review, licence inventory, and a software bill of materials;
8. JUnit results, coverage, a machine-readable quality report, provenance-completeness report, and adapter support matrix as build artifacts.

CI must not call third-party portals, contain user credentials, or log resume/personal data. A test that requires an unapproved live source cannot be a merge gate.

### Scheduled permitted-source canary: only after approval

If a source later receives written approval, a separate rate-limited canary may test minimum connectivity, contract shape, freshness, and known listing identity. It should use a dedicated account where required, redact logs, retain only approved fields, publish source-health history, and stop automatically on permission, authentication, block, or rate-limit changes. Canary success supplements fixture evidence; it does not replace semantic or user evaluation.

### Release evidence

Before any candidate-facing pilot, archive the dependency lock, test and coverage results, quality report by industry, provenance matrix, accessibility report, privacy/security review, source approvals, known limitations, rollback procedure, and incident owner. These are release inputs, not a mandate for a particular CI/CD platform.

## Evidence Required Before Design or Build Commitment

The following questions remain open and should be converted into explicit design-entry criteria:

1. Which listing source, if any, is approved for the exact access, fields, retention, attribution, and user journey?
2. What is the versioned canonical record and which fields are source fact, normalization, inference, candidate input, or unknown?
3. What synthetic corpus and reviewed gold labels represent Singapore citizens and the selected industries?
4. What baseline semantic quality is achievable, where does it fail, and what user-visible fallback applies?
5. What candidate data is necessary for the first slice, where is it processed, who receives it, and when is it deleted?
6. What application actions remain strictly candidate-controlled under the [product guardrails](../../../00-governance/product-guardrails.md)?
7. What accessibility acceptance criteria apply to the selected end-to-end task?
8. What operational owner, support boundary, availability target, data-freshness target, and incident process are proportionate to the pilot?
9. Which prototype interactions are supported by user evidence rather than inherited from the HTML?

## Recommendation

Proceed to design only through a **narrow, evidence-producing slice**: a manual job URL or one explicitly approved source, a versioned provenance envelope, synthetic multi-industry fixtures, deterministic evaluation, and a candidate-controlled comparison/tracking task. Do not design the first release around all 33 adapters, treat the historical report's `passed` value as semantic validation, or schedule live scraping in CI.

Source viability remains governed separately by the [Singapore portal access review](../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md) and [source policy](../../../00-governance/source-policy.md).
