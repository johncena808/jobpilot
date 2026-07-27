---
id: DEC-002
status: ready-for-governance-review
owner: product-owner
last-reviewed: 2026-07-22
authority: decision-input
links:
  - ../../research-plan.md
  - ../../00-research-operations/source-register.md
  - ../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-job-scam-and-ea-boundary.md
  - ../../02-structured-studies/source-viability-cards/README.md
  - ../../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md
  - ../matrices/portal-field-matrix.md
---

# DEC-002 - Proposed Launch Source Policy

## Decision Question

Which Singapore sources are public, policy-compatible, attributable, fresh enough, legitimate, and technically viable for each intended use?

## Recommended Disposition

**Decision status: ready for governance review; not approved.**

For the initial design baseline, the research supports a source-independent model:

1. **Manual entry and paste-first role records**: guide users to paste or enter job text, source labels, source URLs, and decision fields, while clearly showing user-confirmed, unverified, source-permitted, stale, and unknown states.
2. **Synthetic fixtures for design and tests**: use labelled synthetic records for layouts, contracts, demos, and regression tests.
3. **Source and automation work remains gated**: live ingestion, scraping, automated linking, and source-specific navigation require a separate recorded decision with named source, privacy/legal, security, quality, and product approval.

No automated scraping attempt, source substitution, or outbound-link behaviour is approved by this record. Any human-approved exception must name the source path, intended use, accepted risk, expiry or review trigger, and affected artefacts in the decision register.

## Evidence Inputs

| Input | Status | Result |
|---|---|---|
| Source register | Researched | Official terms/API sources and repository evidence registered. |
| Source viability cards | Complete for nine source paths | No automated live-listing source is launch-approved. |
| API and feed review | Researched | Adzuna/Jooble remain experimental; major portal APIs are partner/posting/analytics paths. |
| Portal access and terms | Reviewed | Public browsing does not establish ingestion, caching, or redistribution rights. |
| Listing taxonomy | 36 public-surface observations | Field variance and rare decision-critical constraints confirmed; sample is not statistically representative. |
| Repository adapters | Reviewed | 33 runnable adapters/reports exist; semantic detail mismatches show pass status is not readiness. |
| Scam and EA boundary | Reviewed | Source identity, agency identity, applicant-data minimisation, and legal/business-model review are launch gates. |

## Proposed Use-Specific Source Classification

Every classification in this table is a research recommendation pending the approvers named in the decision gate. `Proposed approved_launch` is not permission to build or release the path.

| Source/path | Intended use | Proposed classification | Reason | Launch implication |
|---|---|---|---|---|
| Candidate-entered source reference, reference fields, and personal notes | Personal job tracking | Proposed first-slice path | User-directed input; no automated source-content ingestion | Retain only minimum user-entered data; show that freshness is user-confirmed; store the URL as reference text and render it as a link only when `linking_permitted` is recorded for that source. |
| Synthetic listings/fixtures | Design, tests, demos, evaluation | Proposed evaluation path | No portal rights or personal-data dependency | Clearly label synthetic; never mix with live search. |
| data.gov.sg MOM vacancy datasets | Market context | `market_analysis_only` | Official open data with citation/licence and documented API limits | May support attributed aggregate context, not individual recommendations. |
| MyCareersFuture website | Manual research/direct navigation | `research_only` | Public browsing; no authorised product search/feed found | No ingestion, caching, reproduction, or automated linking until permission. |
| MyCareersFuture live ingestion | Job discovery | `unavailable` | Terms/authorised API unresolved | Block production adapter. |
| Careers@Gov website | Manual research/direct navigation | `research_only` | Public official pages | No ingestion/reproduction until permission. |
| Careers@Gov live ingestion | Public-sector discovery | `unavailable` | No public feed and permission required | Block production adapter. |
| JobStreet website automation | Job discovery | `scraper_prohibited` | Terms prohibit automated access/search/collection except via supplied interfaces | Retire production scraping plan; disable existing adapter from product routing. |
| SEEK API / JobStreet | Posting/apply/hirer integration | `partner_gated` | Integration request, approval, credentials, partner use cases | Future partnership investigation; not first-scope search. |
| Indeed website automation | Job discovery | `scraper_prohibited` | Terms prohibit automated/bulk/agentic access and extraction without permission | Disable existing adapter from product routing. |
| Indeed Job Sync | Job posting lifecycle | `partner_gated` | Partner ATS purpose only | Not a discovery source. |
| Indeed Hiring Lab | Labour-market analysis | `market_analysis_only` | Aggregate indices, not individual jobs; Singapore coverage unconfirmed | Use only after coverage and attribution verification. |
| LinkedIn website automation | Job discovery | `scraper_prohibited` | Explicit anti-scraping/automation rules | Disable existing adapter from product routing. |
| LinkedIn Talent APIs | Posting/apply/status workflows | `partner_gated` | Partner/API agreement required | Not open search. |
| Adzuna Ads API | Candidate-side job search | `experimental` | Documented search API and quota, but 14-day organisational validation and licence/SG-quality gaps | Low-volume permitted evaluation only; no launch retention. |
| Jooble REST API | Candidate-side job search | `experimental` | Search API and fields exist; cost, limits, rights, retention, provenance, and SG quality unclear | Written clarification before any probe; no launch use. |
| Google Indexing API | Publishing owned job pages | `research_only` | Free notification API, not retrieval | Irrelevant to first-scope discovery. |
| Scraper APIs targeting JobStreet, Indeed, LinkedIn, or another source whose reviewed terms prohibit the intended automation | Job discovery | `scraper_prohibited` | Vendor access does not override the named source owner's terms | Exclude the reviewed prohibited path; classify every other vendor/source combination separately before procurement or architecture use. |

## Decision Evidence Map

| Evidence role | Direct records | Decision use |
|---|---|---|
| Source access and policy evidence | [`portal-access-and-terms-review.md`](../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md); [`SRC-MCF`](../../02-structured-studies/source-viability-cards/SRC-MCF.md); [`SRC-CAREERSGOV`](../../02-structured-studies/source-viability-cards/SRC-CAREERSGOV.md); [`SRC-JOBSTREET-SEEK`](../../02-structured-studies/source-viability-cards/SRC-JOBSTREET-SEEK.md); [`SRC-INDEED`](../../02-structured-studies/source-viability-cards/SRC-INDEED.md); [`SRC-LINKEDIN`](../../02-structured-studies/source-viability-cards/SRC-LINKEDIN.md) | Permission, linking, partner, prohibited-access, and intended-use boundaries. |
| Candidate API/feed evidence | [`SRC-ADZUNA`](../../02-structured-studies/source-viability-cards/SRC-ADZUNA.md); [`SRC-JOOBLE`](../../02-structured-studies/source-viability-cards/SRC-JOOBLE.md); [`candidate-api-source-scan.md`](../../02-structured-studies/job-source-api-and-feed-review/candidate-api-source-scan.md) | Experimental status and clarification/probe sequence. |
| Market-data and non-retrieval evidence | [`SRC-DATAGOV-MOM`](../../02-structured-studies/source-viability-cards/SRC-DATAGOV-MOM.md); [`SRC-GOOGLE-INDEXING`](../../02-structured-studies/source-viability-cards/SRC-GOOGLE-INDEXING.md) | Separates aggregate context and publisher notifications from individual-job discovery. |
| Findings and technical evidence | [`FIND-PORTAL-002`](../../03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md); [`FIND-PORTAL-003`](../../03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md); [`technical-readiness-and-evaluation.md`](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md) | Prevents adapter existence or process success from being treated as source approval or semantic readiness. |
| Coverage and limitations | [`coverage-matrix.md`](../../00-research-operations/coverage-matrix.md); [`evidence-gaps.md`](../gaps/evidence-gaps.md) | Limits the source sample and records permission, quality, and live-integration gaps. |

## Launch Source Contract

Any future `approved_launch` source must provide an owner-approved record for:

- exact authorised access method and intended use;
- Singapore coverage and target-user relevance;
- cost, commercial permission, authentication, and credential ownership;
- canonical source owner, source brand, job ID, canonical URL, and redirect lineage;
- allowed retained/displayed fields, retention duration, deletion, caching, and model-training restrictions;
- required attribution, branding, outbound linking, and user disclosure;
- source-published, updated, closing, retrieval, and availability-check timestamps;
- duplicate, scam, recruiter/agency, employer-identity, and semantic relevance controls;
- rate limits, quota monitoring, revocation, incident contacts, and support path;
- closed/stale job handling and a user-visible degraded mode;
- tests for relevance, field mapping, freshness, expiry, provenance, and safe failure.

## Degraded Mode

If a launch source fails, or if permission is revoked, terms or attribution requirements change, a contract expires, or new access controls appear, JobPilot must immediately suspend and reclassify that path until it is reviewed again:

1. stop new ingestion from that source;
2. mark cached/reference records stale or unavailable with the last successful check;
3. avoid making or refreshing match claims from stale content;
4. keep candidate notes and tracking usable;
5. offer direct source navigation only where linking is permitted;
6. never switch silently to a scraper, hidden endpoint, or substitute source.

## Source Acquisition Sequence

1. **Adzuna evaluation:** accept the documented 14-day test boundary; run a low-volume Singapore coverage/provenance study; delete evaluation data as required; obtain production terms before further use.
2. **Jooble clarification:** obtain written cost, rights, retention, attribution, rate-limit, canonical-source, and Singapore-coverage answers before a key/probe.
3. **Government-source outreach:** ask SWDA/MyCareersFuture and PSD/Careers@Gov about authorised partner feeds and outbound-link use.
4. **SEEK partnership assessment:** determine whether a candidate-facing JobPilot integration is eligible and whether any authorised discovery endpoint exists.
5. **Independent source-security review:** verify employer/agency identity and assess whether JobPilot's planned placement/application assistance could trigger Singapore employment-agency licensing obligations.

External outreach is outside this desk-research phase and requires project authority.

## Stop Conditions

Do not approve a source when:

- terms, source-owner permission, or commercial use are unclear;
- Singapore coverage is unverified;
- the source only posts jobs or supplies analytics but is being represented as live search;
- canonical identity, attribution, freshness, availability, or deletion cannot be implemented;
- result relevance cannot be validated;
- the source requires scraping/automation that its terms prohibit;
- source failure would silently degrade into stale or misleading recommendations;
- applicant/identity data is requested before its necessity and lawful purpose are established.

## Decision State

`NARROW / RESEARCH-MORE` for automated live discovery. Candidate-entered tracking and synthetic-data work are proposed first-slice paths for design analysis, but product implementation, clickable linking, automated source use, and portal ingestion require named governance approval and decision-register alignment.
