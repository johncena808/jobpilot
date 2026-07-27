---
id: FIND-TECH-001
status: reviewed
owner: technical-research
last-reviewed: 2026-07-21
authority: finding
confidence: high
evidence_basis: repository inspection, committed performance reports, dry-run adapter discovery, and bounded unit-test execution
limitations: No live source request, production load test, source-owner engagement, or user evaluation was performed.
links:
  - ../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md
  - ../../02-structured-studies/data-provenance-quality-and-safety/repository-adapter-quality-observation.md
  - ../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md
  - ../../../00-governance/source-policy.md
  - ../../../00-governance/product-guardrails.md
---

# Finding: Repository Capability Is Not Launch Readiness

## Finding Statement

The current JobPilot repository proves that a broad set of portal experiments can be discovered and that one narrow unit-test slice executes successfully. It does **not** prove that JobPilot has a permitted job-listing source, semantically correct multi-industry data, a reproducible build and evaluation pipeline, a production backend, safe data provenance, operational readiness, accessibility, or candidate value.

## Evidence

- The dry-run runner discovers 33 portal adapters, each with search and detail entrypoints.
- The 33 reports generated on 19 July 2026 cover only software engineering, data/AI, and finance/risk queries. Of 99 searches, 63 passed, 9 returned no results, and 27 failed.
- All 63 attempted details were labelled `passed`, but the reports check exit success and field names rather than non-null, relevant, correct values. Repeated or unrelated detail records are already documented.
- Only [`careers-gov/tests/test_careers_gov.py`](../../../../job-portals/careers-gov/tests/test_careers_gov.py) exists as a test file. Its 31 helper/schema tests pass, but it does not consume the repository's HTML fixtures.
- The repository has no pinned dependency manifest, test configuration, CI workflow, build recipe, deployment definition, service API, persistent user/application store, fleet observability, or reproducible generator for the committed per-portal reports.
- The shared dataclasses omit schema version, capture time, source permission, raw-record identity/hash, field lineage, confidence, lifecycle state, and cross-source duplicate identity.
- The HTML prototype holds a provider key in browser memory and calls provider and portal endpoints directly. This is interaction evidence, not a production security or backend design.
- The [portal access review](../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md) finds that technical access and legitimate product permission are separate. Major sources reviewed are unavailable, partner-gated, experimental, market-analysis-only, or scraper-prohibited for the assessed paths.

## What the Repository Proves

- There is reusable exploration work in adapters, field shapes, status notes, reports, and prototype interactions.
- A common search/detail vocabulary can be the input to contract design.
- A deterministic, network-free test can run in the current local environment.
- Known failure examples can seed a stronger synthetic evaluation corpus.

## What It Does Not Prove

- Permission to ingest, retain, republish, or automate any listing source at launch.
- Search-to-detail relevance, factual correctness, completeness, freshness, or duplicate identity.
- Coverage of Singapore citizens across the intended industries and candidate circumstances.
- A secure, accessible, reliable, observable, deployable, or supportable application.
- That the prototype workflow reduces candidate effort or improves decisions without creating automation bias.

## Impact on Scope and Sequencing

Treating adapter count or historical `passed` labels as readiness would drive design around an unapproved and unvalidated ingestion surface. It could produce misleading job matches, stale or unrelated role details, prohibited source use, hidden outages, unsafe AI processing, and an MVP biased toward technology and finance roles.

The first design commitment should therefore be conditional on evidence, not on preserving all existing portal implementations.

## Required Decision

Approve only a narrow design-entry slice with:

1. a manual job URL or one explicitly approved source;
2. a versioned source/provenance contract;
3. synthetic, multi-industry Singapore fixtures and reviewed gold records;
4. network-free CI gates for schema, identity, semantic quality, safety, failure handling, and accessibility;
5. visible source and AI degradation; and
6. deliberate candidate control over resume changes, tracking, and application state.

Do not place broad live scraping, autonomous submission, or all-portal normalization in the initial build scope.

## Stop Conditions

Do not begin source-dependent implementation if source permission, allowed fields, retention, attribution, or failure behaviour remains unresolved. Do not call a source adapter supported if it lacks deterministic fixture tests and semantic identity checks. Do not expose candidate data to a provider until purpose, recipient, retention, security, and deletion controls are documented and tested.

The full evidence and evaluation plan is in the [technical-readiness study](../../02-structured-studies/data-provenance-quality-and-safety/technical-readiness-and-evaluation.md).
