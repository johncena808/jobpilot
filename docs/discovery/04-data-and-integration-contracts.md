# JobPilot Data and Integration Contracts

## Status

Observed contracts describe the prototype and are not safe production schemas. Derived contracts are candidates for architecture review.

## Observed Runtime State

```ts
interface ObservedRuntimeState {
  profile: ObservedSearchProfile | null;
  refinements: string[];
  shownJobs: Array<{ title: string; company: string }>;
  tracked: ObservedTrackedApplication[];
  lastSource: string;
}

interface ObservedSearchProfile {
  role: string;
  resume: string;
  salary: string;
  loc: string;
}
```

Source: `jobpilot.html:695`, `jobpilot.html:1029`.

Storage uses two keys: `jobpilot-tracked` and `jobpilot-profile` (`jobpilot.html:702`). It has no schema version, owner, migration, integrity check, timestamps, or encryption contract.

## Observed Provider Contracts

### JobStreet

```ts
interface ObservedJobStreetListing {
  title: string;
  company: string;
  salaryLabel: unknown;
  type: string;
  teaser: string;      // first 120 characters
  listed: unknown;
  url: string;
  vSource?: "JobStreet";
}
```

Mapping begins at `jobpilot.html:974`.

### MyCareersFuture

```ts
interface ObservedMCFListing {
  title: string;
  company: string;
  salaryMin?: unknown;
  salaryMax?: unknown;
  type: string;
  level: string;
  skills: string[];    // first six
  url: string;
  vSource?: "MyCareersFuture";
}
```

Mapping begins at `jobpilot.html:1011`.

### Observed provider limitations

- No shared schema or runtime validation.
- No retained canonical provider ID across both adapters.
- JobStreet ID survives only indirectly in the constructed URL; the MCF source ID is not retained.
- Publication date is retained only in the JobStreet object and is not ranked or rendered.
- No location normalization, full description, expiry, retrieval timestamp, query record, connector version, raw evidence reference, or typed provider outcome.
- Combined array position becomes the AI provenance key (`jobpilot.html:1090`, `jobpilot.html:1097`).

## Observed Ranking Contract

```ts
interface ObservedRankingReport {
  verdict?: string;
  jobs?: Array<{
    vIndex?: number;
    title?: string;
    company?: string;
    source?: string;
    salary?: string;
    type?: string;
    matchScore?: number;
    why?: string;
    gap?: string;
    url?: string;
    verified?: boolean;
    outputs?: Record<string, unknown>;
  }>;
}
```

Prompt shape: `jobpilot.html:1145`. Provenance mutation: `jobpilot.html:1176`. Rendering mutation: `jobpilot.html:1245`.

The only top-level runtime guard is whether `report.jobs` is an array (`jobpilot.html:1215`).

## Observed Tracker Contract

```ts
interface ObservedTrackedApplication {
  id: string;
  title: string;
  company: string;
  source: string;
  url: string;
  date: string; // tracking date in YYYY-MM-DD
  status:
    | "Saved"
    | "Applied"
    | "Interview"
    | "Offer"
    | "Rejected"
    | "No response";
}
```

Creation: `jobpilot.html:1553`. Status list: `jobpilot.html:1535`.

## Required Domain Model

| ID | Entity | Essential responsibility |
|---|---|---|
| `DM-01` | `UserAccount` | Owner identity, tenant, lifecycle, locale, policy state |
| `DM-02` | `Session` | Authentication method, expiry, revocation, device/session metadata |
| `DM-03` | `CandidateProfile` | Target roles, structured location/salary/preferences, active resume version |
| `DM-04` | `ResumeAsset` | File metadata, checksum, media type, size, storage key, scan/extraction state |
| `DM-05` | `ResumeVersion` | Immutable approved text, source asset, extraction provenance, version and deletion state |
| `DM-06` | `SearchRun` | Immutable criteria/profile snapshot, parent run, state, provider outcomes, timestamps |
| `DM-07` | `ProviderSearchAttempt` | Provider query, filters, timing, connector version, retry, outcome, error |
| `DM-08` | `JobListing` | Canonical cross-source job identity and normalized searchable fields |
| `DM-09` | `JobSourceRecord` | Provider identity, source ID/URL, fetched/published/expiry times, evidence and verification |
| `DM-10` | `RankingAssessment` | Job/resume versions, scores, evidence, uncertainty, model/prompt/ranking versions |
| `DM-11` | `AIInvocation` | Task, provider/model, prompt/schema, inputs, usage, cost, latency, outcome, grounding |
| `DM-12` | `GeneratedArtifact` | Versioned match/research/tailor/prep/message/diagnostic output and approval state |
| `DM-13` | `Application` | Canonical job, current state, applied date, notes, deadlines, optimistic version |
| `DM-14` | `ApplicationStatusEvent` | Immutable from/to state, actor, reason, effective time, idempotency key |
| `DM-15` | `ConsentRecord` | Notice version, purposes, recipients, accepted/withdrawn timestamps and evidence |
| `DM-16` | `UsageLedger` | User/tenant/provider/task request, token, web-search, and monetary usage |
| `DM-17` | `AuditEvent` | Privacy-safe security, policy, deletion, export, and administrative evidence |
| `DM-18` | `DeletionRequest` | Requested scope, provider propagation, status, deadlines, and completion evidence |

## Derived Discovery Contracts

### Discovery request

```ts
interface DiscoveryRequest {
  profileSnapshotId: string;
  role: string;
  location: {
    countryCode: string;
    regionCode?: string;
    city?: string;
    remotePreference?: "onsite" | "hybrid" | "remote" | "any";
  };
  salary?: {
    currency: string;
    minimum?: number;
    maximum?: number;
    period: "hour" | "day" | "month" | "year";
  };
  resumeVersionId?: string;
  refinements: string[];
  excludedCanonicalJobIds: string[];
  resultLimit: number;
  idempotencyKey: string;
}
```

### Provider search attempt

```ts
type ProviderOutcomeStatus =
  | "success"
  | "empty"
  | "skipped_unsupported_region"
  | "timeout"
  | "rate_limited"
  | "http_error"
  | "parse_error"
  | "cancelled";

interface ProviderSearchAttempt {
  attemptId: string;
  runId: string;
  provider: string;
  query: string;
  filters: Record<string, string | number | boolean>;
  page?: number;
  limit?: number;
  connectorVersion: string;
  startedAt: string;
  finishedAt?: string;
  durationMs?: number;
  status: ProviderOutcomeStatus;
  httpStatus?: number;
  retryNumber: number;
  errorCode?: string;
}
```

### Source record

```ts
interface JobSourceRecord {
  sourceRecordId: string;
  canonicalJobId: string;
  provider: string;
  providerJobId?: string;
  sourceUrl?: string;
  canonicalizedUrl?: string;
  queryHash: string;
  connectorVersion: string;
  retrievedAt: string;
  publishedAt?: string;
  expiresAt?: string;
  evidenceType: "provider_api" | "approved_feed" | "web_search";
  verification: "provider_confirmed" | "web_discovered" | "unverified";
  evidenceDigest?: string;
}
```

### Normalized job

```ts
interface NormalizedJob {
  canonicalJobId: string;
  title: string;
  normalizedTitle: string;
  company: {
    name: string;
    normalizedName: string;
  };
  locations: Array<{
    countryCode: string;
    regionCode?: string;
    city?: string;
    remote?: boolean;
  }>;
  employmentTypes: string[];
  seniorityLevels: string[];
  salary?: {
    currency: string;
    minimum?: number;
    maximum?: number;
    period?: "hour" | "day" | "month" | "year";
    displayLabel?: string;
  };
  skills: string[];
  summary?: string;
  description?: string;
  publishedAt?: string;
  expiresAt?: string;
  canonicalUrl?: string;
  sourceRecordIds: string[];
}
```

### Ranking assessment

```ts
interface RankingAssessment {
  assessmentId: string;
  canonicalJobId: string;
  resumeVersionId?: string;
  matchScore?: number;
  status: "scored" | "insufficient_evidence";
  components: {
    roleMatch?: number;
    seniorityFit?: number;
    skillsOverlap?: number;
    salaryAlignment?: number;
    locationAlignment?: number;
    freshness?: number;
  };
  why?: string;
  primaryGap?: string;
  missingInputs: string[];
  evidenceReferences: string[];
  uncertainty?: number;
  rankedAt: string;
  modelId: string;
  promptVersion: string;
  rankingVersion: string;
}
```

### Discovery response

```ts
interface DiscoveryResponse {
  runId: string;
  parentRunId?: string;
  status: "queued" | "running" | "completed" | "partial" | "failed" | "cancelled";
  mode: "provider_first" | "hybrid" | "web_fallback";
  partial: boolean;
  profileSnapshotId: string;
  providerAttempts: ProviderSearchAttempt[];
  warnings: Array<{
    code: string;
    message: string;
    provider?: string;
  }>;
  verdict?: string;
  results: Array<{
    job: NormalizedJob;
    ranking: RankingAssessment;
  }>;
  createdAt: string;
  completedAt?: string;
}
```

## Provider Adapter Interface

Every approved job-source adapter should implement:

```ts
interface JobSourceProvider {
  capabilities(): Promise<ProviderCapabilities>;
  health(): Promise<ProviderHealth>;
  search(request: ProviderSearchRequest, signal: AbortSignal): Promise<ProviderSearchResult>;
  getDetails?(providerJobId: string, signal: AbortSignal): Promise<ProviderJobDetails>;
  normalize(raw: unknown, context: NormalizationContext): NormalizedProviderRecord[];
}
```

Required adapter behaviors:

- Own endpoint, authentication, version, locale, pagination, rate-limit, retry, attribution, and schema-change logic.
- Use abortable requests and remain inside orchestration deadlines.
- Return typed empty/degraded/error outcomes rather than throw away context.
- Preserve provider IDs and timestamps.
- Never label a web-discovered record provider-confirmed.
- Emit privacy-safe operational metadata.

## Canonicalization and Deduplication

Apply in order:

1. Exact provider plus provider-job ID.
2. Canonicalized HTTPS URL.
3. Normalized company, title, location, and publication-date fingerprint.
4. Human-review or conservative non-merge when identity remains ambiguous.

Duplicate source records should merge under one canonical job while retaining every source and its field provenance.

## Contract Invariants

- `canonicalJobId` replaces positional `vIndex` at every backend boundary.
- Provider-sourced title, company, URL, salary, and dates cannot be overwritten by model output.
- Every returned job has at least one source record.
- `provider_confirmed` requires matching provider identity and successful source evidence.
- Web-discovered records use a distinct provenance state and visual treatment.
- Scores are finite values in `0–100`, or the assessment is `insufficient_evidence`.
- Result count is enforced server-side.
- Persisted/rendered URLs are canonical HTTPS and pass host policy.
- Any degradation accompanying usable jobs sets `partial=true` and returns warnings.
- Empty, skipped, degraded, failed, and cancelled are distinct outcomes.
- Refinement runs retain immutable parent lineage and profile/query snapshots.
- Shown and tracked exclusions use canonical IDs.
- Sensitive data records identify owner, purpose, retention state, and deletion state.

## Application State Contract

Proposed state flow, pending `DEC-08`:

```text
Saved -> Applied -> Interview -> Offer
Applied -> Rejected | No response
Interview -> Rejected
Rejected | No response -> Applied  only through explicit reopen
```

Metrics derive from events:

- `applications_submitted`: first Applied event.
- `interviews_reached`: ever reached Interview or Offer.
- `offers_reached`: ever reached Offer.
- `interview_rate`: interviews reached divided by submitted.
- Cohorts use applied date and do not lose historical milestones after later transitions.

## Integration Decisions Still Required

- Approved JobStreet/SEEK access mechanism and attribution.
- Approved MyCareersFuture access mechanism and attribution.
- Whether web-discovered listings are stored, displayed only, or require server verification.
- Freshness/expiry SLAs by source.
- Geographic scope beyond Singapore.
- Source snapshot policy and permitted raw-evidence retention.
- AI-provider and web-search provider retention/region controls.
