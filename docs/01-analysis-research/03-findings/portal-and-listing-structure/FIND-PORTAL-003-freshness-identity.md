---
id: FIND-PORTAL-003
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: finding
links:
  - ../../02-structured-studies/listing-taxonomy/listing-sample-36.md
  - ../../01-public-evidence/job-portals-and-listings/portal-access-and-terms-review.md
  - ../../01-public-evidence/privacy-policy-accessibility-and-standards/EVID-20260721-job-scam-and-ea-boundary.md
---

# Freshness, Identity, and Semantic Relevance Need Independent Controls

## Finding

`cross_source_pattern`: Posting ages, closing dates, expiry markers, employer names, recruiter names, redirect links, and stable IDs vary by source. Search indexes may expose already-closed pages, and an application may hand off to a portal account or external ATS.

Repository evidence strengthens the risk: the 19 July 2026 JobStreet benchmark marked three detail probes as passed while returning the identical unrelated Class 4 Driver listing for software-engineer, data-scientist, and financial-analyst searches. Careers@Gov repeated one business-process detail result across three queries. Exit-code success did not establish semantic correctness.

Singapore job-scam evidence also makes source identity safety-critical: legitimate agency impersonation and identity-document requests can make plausible-looking listings harmful.

## Product Implication

Every displayed job reference needs:

- source owner and source brand;
- canonical URL and source posting ID where permitted;
- employer versus recruiter/agency identity;
- retrieval time and source-published/updated/closing time, kept distinct;
- availability state with reason and last check;
- query-to-result relevance validation;
- duplicate/redirect lineage;
- a visible unverified or stale state;
- direct source navigation and scam-reporting guidance.

## Stop Condition

Do not recommend or mark a job as available when the canonical source cannot be reached, the result does not match its query/identity, the employer/agency cannot be distinguished, or the source permission is unresolved.
