---
id: IDEA-013
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-004
  - ../01-opportunities/opportunity-map.md#opp-005
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md
  - ../../01-analysis-research/04-synthesis/matrices/portal-field-matrix.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-002-source-policy.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
---

# IDEA-013 - URL-Based Job Retrieval and Structured Capture

## Candidate Outcome

Let a candidate supply a job-posting URL and, where that exact source path is
authorised, retrieve the page, preserve the retrieved source representation,
and derive a reviewable structured job record. The result should make loading
status, source identity, retrieval time, extracted fields, missing fields, and
field-level evidence visible to the candidate.

At capture time, the retrieved representation is also the basis for the
current job-availability state. When the source explicitly shows that the
role is open, closed, expired, redirected, or unavailable, retain that state,
its supporting evidence, and the retrieval time. Do not infer expiry merely
from a posting age, an absent closing date, or a failed page load.

When retrieval cannot produce a usable posting, show an explicit failure
result: `Failed to retrieve job posting`. Keep the submitted URL visible and,
where safely known, explain whether the page was blocked, unsupported,
unavailable, required sign-in, or did not contain a recognisable job posting.
Offer the candidate the paste-first capture path instead of presenting partial
or guessed details as a successful capture.

## Research Disposition

This is a separate later, gated concept from paste-first capture. A browser
automation tool such as Playwright, an HTTP client such as curl, or another
retrieval mechanism can demonstrate technical feasibility, but it does not
create permission to access, ingest, retain, reproduce, or parse a source.
Every source and access method must pass a use-specific source, legal, privacy,
security, quality, and product approval gate before any implementation or
release.

## Constraints to Carry Forward

- Evaluate each source URL and retrieval method independently; never treat a
  successful page load as source permission.
- Retain the canonical URL, redirect lineage, source owner and brand, job ID
  where available, retrieval timestamp, and availability state with each
  captured record.
- Preserve the raw retrieved representation or an approved evidence reference
  so users can inspect where each extracted field came from.
- Show loading, blocked, unavailable, stale, and incomplete outcomes clearly;
  do not silently fall back to a scraper, substitute source, or guessed field.
- Use `Failed to retrieve job posting` as the visible terminal result when no
  usable job record can be retrieved; pair it with a safe reason category and
  the option to paste the job text and retain the URL as a reference.
- Keep extracted and AI-derived fields reviewable, editable, attributable, and
  distinct from source-explicit values and unknowns.
- Do not automate login, bypass access controls, collect credentials, or run
  a path whose terms prohibit the intended access or extraction.

## Design Prerequisite: Reference-Integrity Scenarios

Use concrete candidate journeys to design duplicate and changed-reference
handling before implementation. The design must cover at least:

1. Capturing the exact same URL again.
2. Capturing different URLs that identify the same source, job ID, and role.
3. Capturing the same employer and title where the location, job ID, or
   employment terms show that the roles are different.
4. Revisiting a captured URL after its details, redirect target, or
   availability state change.
5. A redirect to a generic search, sign-in page, or a different role.
6. A page that is closed, expired, removed, blocked, or cannot be checked.

For each scenario, define the source evidence, comparison signals, candidate
review screen, permitted automatic action, manual resolution, and how the
original capture remains preserved. No design may silently merge records or
replace a prior record with later retrieved content without candidate review.

## Validation Questions

- For which named source and intended use is URL retrieval expressly allowed?
- Can the approved path return enough stable, attributable data to form a
  useful record without hiding field variance or freshness uncertainty?
- Does the user still complete the essential workflow when retrieval is
  blocked, fails, or is unavailable?
- Can the candidate distinguish an exact duplicate, a possible duplicate, a
  changed version of the same role, and a genuinely separate role?
