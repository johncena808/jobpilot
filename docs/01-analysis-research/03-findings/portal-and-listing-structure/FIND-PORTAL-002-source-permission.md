---
id: FIND-PORTAL-002
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: finding
links:
  - ../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md
  - ../../02-structured-studies/source-viability-cards/README.md
  - ../../04-synthesis-and-decision-inputs/dec-002-source-policy.md
---

# Public Visibility Does Not Create a Launch Source

## Finding

`verified_public_fact`: MyCareersFuture and Careers@Gov expose public job pages, but their current terms restrict reproduction and other reuse without permission. JobStreet, Indeed, and LinkedIn explicitly restrict automated website access or scraping. Their legitimate APIs are mostly partner-gated posting/apply workflows, not open candidate-side search.

No free, open, ongoing production API for live Singapore listing discovery was confirmed.

## Product Implication

An adapter, hidden endpoint, browser script, search-engine result, or third-party scraper is not a launch permission. Source approval must be use-specific and record access method, attribution, retained fields, canonical identity, freshness, expiry/deletion, rate limits, and degradation.

## Safe Initial Path

The only currently supportable launch method for job tracking is candidate-entered reference data and a source URL, with direct outbound navigation and no automated portal-content ingestion. That path still needs the candidate-data and retention controls in DEC-004.

## Follow-Up

Adzuna and Jooble can be evaluated under controlled terms; SEEK/JobStreet, SWDA/MyCareersFuture, PSD/Careers@Gov, Indeed, and LinkedIn require source-owner engagement for any broader use.
