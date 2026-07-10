# JobPilot AI Task Catalog

## Scope

The prototype contains nine logical AI tasks and seven syntactic `callClaude()` call sites. Five per-job tasks share one generation route, while four plain-text tasks share one refinement route.

## Task Summary

| ID | Task | Web search | Output style | Primary capability |
|---|---|---|---|---|
| `AI-001` | PDF resume extraction | No | Plain text | `CAP-02` |
| `AI-002` | Job ranking and web fallback | Always enabled | JSON | `CAP-03`, `CAP-04`, `CAP-05` |
| `AI-003` | Resume match scoring | No | JSON | `CAP-06` |
| `AI-004` | Company research | Yes | Sectioned plain text | `CAP-06` |
| `AI-005` | Resume tailoring | No | Sectioned plain text | `CAP-06` |
| `AI-006` | Interview preparation | No | Sectioned plain text | `CAP-06` |
| `AI-007` | Application message | No | Plain text | `CAP-06` |
| `AI-008` | Search diagnosis | No | Sectioned plain text | `CAP-08` |
| `AI-009` | Role strategy | Yes | Sectioned plain text | `CAP-08` |

## Observed Shared Claude Client

- Browser-side `POST https://api.anthropic.com/v1/messages` (`jobpilot.html:823`, `jobpilot.html:841`).
- Hard-coded model `claude-sonnet-4-6` and `max_tokens: 1000` for every task (`jobpilot.html:825`).
- One user message; no system message, prompt version, task metadata, temperature, response schema, or provider-neutral options (`jobpilot.html:827`).
- Optional provider-specific tool `web_search_20250305`; search-count instructions are prompt-only (`jobpilot.html:829`).
- API version and dangerous browser header are added only in explicit-key mode (`jobpilot.html:831`).
- A 45-second timeout covers fetch resolution but does not abort the request or govern later response-body parsing (`jobpilot.html:841`, `jobpilot.html:845`).
- Text blocks are concatenated. Citations, tool results, usage, stop reason, model identity, and search metadata are discarded (`jobpilot.html:862`).
- Errors distinguish network, HTTP, unreadable JSON, provider error, and empty text only at message level; no typed retry policy or rate-limit handling exists.
- JSON parsing removes fences, parses broad brace ranges, and attempts array salvage without schema validation (`jobpilot.html:871`).
- Most tasks use `resumeBrief()`, which truncates the resume to 1,200 JavaScript characters (`jobpilot.html:901`).

## Required AI Gateway Contract

Each production AI invocation should use a provider-neutral envelope:

```json
{
  "taskId": "AI-001",
  "promptVersion": "1.0.0",
  "schemaVersion": "1.0.0",
  "inputReferences": {},
  "capabilities": {
    "documentUnderstanding": false,
    "ocr": false,
    "webSearch": false,
    "citations": false,
    "structuredOutput": false
  },
  "limits": {
    "maxInputBytes": 0,
    "maxOutputTokens": 1000,
    "timeoutMs": 45000
  },
  "searchPolicy": {},
  "privacyPolicy": {},
  "idempotencyKey": "",
  "traceId": ""
}
```

Every response should include task, provider, model, prompt/schema versions, validation result, usage, cost, latency, retry count, stop reason, grounding references, warnings, and trace ID.

## AI-001 — PDF Resume Extraction

### Observed contract

- Trigger: selecting a PDF (`jobpilot.html:908`).
- Prerequisite: PDF by MIME/extension and no larger than 8 MiB (`jobpilot.html:925`).
- Data sent: the complete base64 PDF and extraction instruction (`jobpilot.html:929`, `jobpilot.html:936`).
- Prompt intent: preserve roles, employers, dates, skills, certifications, education, numbers, and metrics; condense formatting; compress descriptions above 600 words (`jobpilot.html:938`).
- Output: unstructured plain text.
- Validation: text must exist and contain at least 40 characters (`jobpilot.html:941`).
- Retry/fallback: none; no OCR or local-parser fallback.
- Lifecycle: extracted text enters the textarea and is persisted only after search snapshots the profile (`jobpilot.html:942`, `jobpilot.html:1035`).

### Risks

- Complete resume PII is transmitted without a task-specific consent gate.
- “Preserve all content” and “compress” can conflict.
- No page coverage, extraction confidence, fidelity comparison, or omission warning.
- Scanned documents have no OCR path.

### Derived backend requirement

Provide a `DocumentExtractionProvider` abstraction with content detection, checksum, malware scan, OCR, page-level provenance, confidence, warnings, deterministic parser fallback, redacted telemetry, and structured output:

```json
{
  "text": "",
  "pagesProcessed": 0,
  "pageCount": 0,
  "warnings": [],
  "confidence": 0.0,
  "provider": "",
  "requiresReview": false
}
```

## AI-002 — Job Ranking and Web Fallback

### Observed contract

- Trigger: initial search or refinement (`jobpilot.html:1025`, `jobpilot.html:1043`).
- Inputs: role, location, salary, 1,200-character resume prefix, refinements, up to 25 shown title/company pairs, and partial provider summaries (`jobpilot.html:1063`, `jobpilot.html:1107`).
- Direct retrieval: up to 12 JobStreet and 12 MyCareersFuture records in Singapore (`jobpilot.html:1080`).
- Web search: always enabled. Provider-first mode permits one extra web result; fallback mode asks for two or three searches (`jobpilot.html:1131`, `jobpilot.html:1135`).
- Prompt: choose exactly five jobs; score role, seniority, skills, and salary from 0–100; never invent listings or URLs (`jobpilot.html:1143`, `jobpilot.html:1164`).
- Expected output:

```json
{
  "verdict": "",
  "jobs": [
    {
      "vIndex": 0,
      "title": "",
      "company": "",
      "source": "",
      "salary": "",
      "type": "",
      "matchScore": 0,
      "why": "",
      "gap": "",
      "url": ""
    }
  ]
}
```

- Validation: generic JSON extraction only; no exact-count, identity, URL, enum, uniqueness, or evidence validation.
- Provenance: valid positional `vIndex` reattaches selected source fields and marks the result verified (`jobpilot.html:1176`).
- Retry: one immediate full retry for any request or parse exception (`jobpilot.html:1166`).
- Refinement: cumulative text reruns retrieval and ranking; previous results are advisory exclusions only.

### Risks

- Ranking sees partial listings and a truncated resume.
- A model-selected positional index can launder a different title/company as verified.
- Web search evidence and citations are discarded.
- Listing text, resume text, and refinements share one prompt trust boundary.
- Model URLs are not independently verified or scheme-restricted.

### Derived backend requirement

Separate `JobSourceProvider` retrieval from `JobRankingProvider`. Rank canonical job IDs against full or explicitly incomplete normalized evidence. Enforce JSON Schema, canonical identity, deduplication, URL safety, evidence references, freshness, confidence, missing-input warnings, and provider-independent prompt/model versions.

## AI-003 — Resume Match Scoring

### Observed contract

- Trigger: **Score my resume** or Regenerate (`jobpilot.html:1207`, `jobpilot.html:1300`).
- Prerequisite: nonempty resume in the active profile snapshot (`jobpilot.html:1471`).
- Inputs: job title, company, source, optional salary, and first 1,200 resume characters (`jobpilot.html:1349`, `jobpilot.html:1363`).
- Omitted: job description, teaser, skills, employment type, URL, initial ranking rationale, and evidence.
- Prompt: score Skills, Experience, Keywords, and Seniority; provide 3–5 truthful changes; cap projected score at 95 (`jobpilot.html:1367`).
- Expected output:

```json
{
  "current": 0,
  "breakdown": [{"area": "", "pct": 0, "note": ""}],
  "changes": [{"fix": "", "gain": 0}],
  "projected": 0,
  "note": ""
}
```

- Validation: display values are clamped, but dimensions, counts, arithmetic, lengths, and evidence are not checked (`jobpilot.html:1439`).
- Retry: manual Regenerate only.
- Lifecycle: condensed summary remains in memory; full parsed breakdown exists only in the DOM (`jobpilot.html:1494`).

### Risks

- Precise scores and projected gains are ungrounded without job requirements.
- No calibration, reproducibility, evidence spans, or insufficient-evidence state.

### Derived backend requirement

Require a normalized job description and versioned resume, rubric, schema, arithmetic checks, evidence spans into both documents, uncertainty, calibration metadata, and `insufficient_evidence` output.

## AI-004 — Company Research

### Observed contract

- Trigger: Research, Regenerate, or inline Refine (`jobpilot.html:1208`, `jobpilot.html:1311`).
- Inputs: company name, location, target role, and optional truncated prior output/refinement (`jobpilot.html:1388`).
- Omitted: listing URL, job title, canonical company identifier.
- Web search: enabled for initial and refined requests.
- Prompt: two or three searches; output Overview, Culture, Recent, Red Flags, and Fit Verdict under 180 words.
- Validation: none for entity identity, sections, citations, source quality, dates, recency, or word count.
- Lifecycle: current-render memory only; up to 800 characters can feed later tasks (`jobpilot.html:1350`).

### Risks

- Company-name ambiguity and unsupported synthesis of reviews, culture, layoffs, or allegations.
- No citation, retrieval date, source-quality marker, or contradiction handling.
- Incorrect research can contaminate tailoring, prep, and messaging.

### Derived backend requirement

Resolve a canonical company entity and return structured claims, source URLs, publication/retrieval dates, source quality, contradiction state, uncertainty, and safe handling of sensitive allegations.

## AI-005 — Resume Tailoring

### Observed contract

- Trigger: Tailor, Regenerate, or inline Refine (`jobpilot.html:1209`).
- Prerequisite: nonempty active resume.
- Inputs: job identity/salary, first 1,200 resume characters, up to 800 research characters, up to 600 match-summary characters, and optional refinement context (`jobpilot.html:1402`).
- Omitted: actual job description and structured resume facts.
- Prompt: summary, prioritized skills, certs, three rewritten bullets, cuts, and ATS terms under 280 words; never invent experience or credentials (`jobpilot.html:1406`).
- Validation: none for sections, limits, facts, metrics, or claim provenance.
- Lifecycle: current-render memory only.

### Risks

- Generic or invented ATS requirements.
- Truncated resume can omit the strongest evidence.
- Anti-fabrication instructions do not validate subtle overstatement.

### Derived backend requirement

Use immutable structured resume facts and normalized job requirements. Return structured edits with evidence IDs, claim validation, diff/approval state, and warnings for unsupported claims.

## AI-006 — Interview Preparation

### Observed contract

- Trigger: Interview prep, Regenerate, or Refine (`jobpilot.html:1210`).
- Prerequisite: nonempty active resume.
- Inputs: job identity/salary, first 1,200 resume characters, research excerpt, and optional refinement.
- Omitted: job description, competencies, and match-score evidence.
- Prompt: five likely questions, two stories, one weak spot, and three candidate questions under 280 words (`jobpilot.html:1423`).
- Validation: none for counts, relevance, evidence, or unsupported experience.
- Lifecycle: current-render memory only.

### Risks

- Questions and stories are inferred from title and partial resume rather than actual responsibilities.
- Wrong company research may influence preparation.

### Derived backend requirement

Require listing competencies and resume evidence IDs. Return typed question categories, answer-angle evidence, unsupported-topic warnings, optional company citations, and reusable preparation artifacts.

## AI-007 — Application Message

### Observed contract

- Trigger: Draft, Regenerate, or Refine (`jobpilot.html:1211`).
- Resume is optional.
- Inputs: job identity/salary, target role, first 1,200 resume characters or missing marker, research excerpt, and optional refinement (`jobpilot.html:1430`).
- Prompt: under 120 words, direct, specific, no stock opening or flattery, lead with relevant strength, end with one ask.
- Output: unstructured message text.
- Validation: nonempty text only; no word count, banned phrases, channel, claims, tone, or PII validation.
- Lifecycle: memory only with copy-to-clipboard handoff.

### Risks

- Without resume or job description, “general but concrete” can produce unsupported claims.
- No final evidence check before copy.

### Derived backend requirement

Define communication channel, hard length and phrase constraints, configurable tone, claims-to-evidence validation, PII controls, and structured `{message, claimsUsed, warnings}` output. Any future send action must require explicit user approval.

## AI-008 — Search Diagnosis

### Observed contract

- Trigger: **Diagnose my search** (`jobpilot.html:1621`).
- Prerequisite: at least one tracked record.
- Inputs: current application counts, inferred date range, up to 12 role titles, target role, and truncated resume (`jobpilot.html:1625`).
- Prompt: compare against typical conversion, provide three reasons/fixes and one weekly action under 250 words (`jobpilot.html:1640`).
- Web search: disabled; no benchmark dataset is supplied.
- Validation: none for sample sufficiency, arithmetic, benchmark, confidence, sections, or causal evidence.
- Lifecycle: transient shared HQ panel.

### Risks

- Current-state metrics lose historical interviews and mix Saved records into role/date context.
- Tiny samples can receive authoritative causal explanations.
- “Typical” conversion can be invented.

### Derived backend requirement

Compute metrics deterministically from immutable events, enforce minimum samples, supply versioned benchmark data where used, separate observations from hypotheses, require confidence/evidence, and minimize resume fields sent.

## AI-009 — Role Strategy

### Observed contract

- Trigger: **Am I targeting the right roles?** (`jobpilot.html:1664`).
- Prerequisite: active profile and resume snapshot.
- Inputs: target role, location, first 1,200 resume characters, and up to ten tracked role titles (`jobpilot.html:1674`).
- Omitted: salary, outcomes, application dates, companies, listing descriptions, and quantitative market data.
- Web search: enabled with prompt-only instruction for one or two searches.
- Prompt: verdict, three better-odds roles, demand check, skills/certs with learning time, and trade-off under 250 words (`jobpilot.html:1680`).
- Validation: none for citations, counts, taxonomy, learning-time claims, demand, or resume evidence.
- Lifecycle: transient shared HQ panel.

### Risks

- Market demand is opaque because search traces and citations are discarded.
- Adjacent-role fit uses a truncated resume and lacks reproducible listing-volume evidence.

### Derived backend requirement

Separate quantitative `MarketDemandProvider` data from `CareerStrategyProvider` interpretation. Retain searches, sources, dates, counts, geography, normalized role taxonomy, resume evidence, uncertainty, and privacy-minimized query generation.

## AI Provider and Quality Requirements

| ID | Requirement |
|---|---|
| `AI-REQ-01` | Maintain a versioned task registry with approved providers/models, prompt, schema, limits, timeout, retry, and search policy |
| `AI-REQ-02` | Negotiate document, OCR, web-search, citation, structured-output, region, and retention capabilities |
| `AI-REQ-03` | Contain provider-specific models, headers, tools, errors, and response blocks inside adapters |
| `AI-REQ-04` | Validate JSON Schema plus task-specific semantic invariants; reject or explicitly repair invalid output |
| `AI-REQ-05` | Return source IDs, URLs, dates, evidence spans, claim mappings, confidence, and warnings |
| `AI-REQ-06` | Keep credentials backend-only; constrain URLs, inputs, outputs, quotas, and abuse |
| `AI-REQ-07` | Minimize fields, record consent, redact PII, encrypt storage, and enforce retention/deletion |
| `AI-REQ-08` | Use typed retryability, bounded backoff, idempotency, cancellation, circuit breakers, and controlled fallback |
| `AI-REQ-09` | Record trace, latency, usage, cost, model/provider/version, tools, validation, retry, and grounding coverage |
| `AI-REQ-10` | Regression-test extraction fidelity, ranking grounding, scoring calibration, factual consistency, injection resistance, and privacy leakage |

## AI Release Blockers

1. Browser-side provider credential exposure.
2. False privacy/non-sharing copy.
3. Missing actual job descriptions for job-specific tasks.
4. Discarded search citations and provenance.
5. No prompt-injection trust separation.
6. No semantic schema validation.
7. No provider abstraction, versioning, quotas, or cost controls.
8. No evidence/calibration contract for fit and projected scores.
