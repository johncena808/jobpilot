---
id: EVID-TECH-001
status: reviewed
owner: research-team
last-reviewed: 2026-07-21
authority: evidence
source_url: repository://job-portals
published_or_retrieved_date: 2026-07-21
method: reproducible repository inspection of adapter files and benchmark reports
stakeholder_lens: source owners, data engineering, backend, QA, operations
streams: source feasibility, data quality, technical feasibility
industries: technology, data and AI, finance and risk
evidence_label: verified_public_fact
confidence: high
limitations: Reports are dated 2026-07-19, cover only three query bundles, and do not establish current source permission or full semantic accuracy.
links:
  - ../../04-synthesis-and-decision-inputs/dec-002-source-policy.md
  - ./quality-safety-accessibility-controls.md
---

# Repository Adapter Quality Observation

## Method

On 2026-07-21, a read-only PowerShell inventory examined direct folders under `job-portals/`, Python entrypoints, and `performance_report.json` files. The MyCareersFuture and JobStreet Singapore reports were inspected in full. No live portal request was made in this research step.

## Observations

- The repository contains 33 portal directories with Python files and 33 performance reports.
- The MyCareersFuture report, generated 2026-07-19, records three successful searches and three successful detail probes for software engineer, data scientist, and financial analyst. The sampled detail titles correspond to each query family.
- The JobStreet Singapore report, generated 2026-07-19, records all three searches and detail probes as `passed`, but every detail probe returns the same unrelated Class 4 driver listing for the three different query families.
- Both reports expose a broad common output shape, including title, company, location, description, requirements, responsibilities, salary, employment type, work arrangement, application method/URL, source ID, canonical URL, date posted, and warnings.

## Interpretation

Executable code, exit code zero, non-empty search results, field presence, and a benchmark `passed` status do not establish semantic correctness, query relevance, permitted access, current listing availability, or launch readiness. Quality gates must validate content relationships, not just transport and schema success.

## Decision Implication

- Existing adapters are candidate technical assets only.
- Add semantic assertions for query/detail consistency, canonical identity, duplicate detection, source URL, listing availability, and required-field meaning.
- Source approval remains separate from implementation status and performance.
- The 33-adapter inventory is broader than the likely first scope and should not drive an all-source launch decision.
