---
id: PENDING-RESEARCH-GAP-003
status: planned
owner: source-policy-owner
last-reviewed: 2026-08-02
authority: plan
human-approval-required: true
links:
  - ../evidence-gaps.md
  - ./README.md
  - ../../../03-findings/portal-and-listing-structure/FIND-GAP-003-outbound-link-readiness.md
  - ../../decision-inputs/dec-002-source-policy.md
  - ../../../../02-ideation-scope/01-opportunities/problem-to-idea-map.md
  - ../../../../02-ideation-scope/02-ideas/IDEA-014-preference-to-portal-search-links.md
---

# GAP-003 - Portal URL Capability and Permission Inventory

## Research Question

For each proposed job portal, which candidate-controlled outbound search links
and URL-encoded preferences are observable, stable enough to support, and
permitted for JobPilot's intended use?

## Why This Is Needed

Personal workflows can show that a portal's search query and filters alter the
URL, and reopening that URL can reproduce some search results. That observable
behaviour is useful design evidence, but it is not proof that every filter is
stable, shareable, complete, or permitted for product-generated links. It also
does not authorise retrieval, scraping, result ingestion, login, or automation.

JobPilot needs a portal-by-portal inventory before it can generate reliable
outbound links from candidate preferences. Without it, a link could silently
drop a material filter, use a stale or invalid value, or rely on a source path
that has not been authorised.

## Scope and Boundary

This task evaluates candidate-initiated outbound navigation only. It covers
opening a named portal's own search page with a visible URL template and
showing which preferences were encoded or not encoded. It does not include
scraping, loading or ingesting result pages, automated clicking, authentication,
application submission, portal messaging, or application-status inference.

Record each portal separately. Do not generalise parameters, value IDs,
encoding rules, behaviour, or permission from one portal to another.

## Proposed Method

1. Identify the proposed portal set and intended Singapore-market search use.
   Do not treat a portal as selected or approved merely because it is listed
   for research.
2. For each portal, review the available source terms, documentation, linking
   guidance, API/partner material, attribution requirements, and restrictions
   relevant to product-generated outbound links.
3. Where allowed by the source boundary, conduct a controlled browser
   observation of candidate search and filter changes. Record the starting URL,
   selected filter, resulting URL, observed landing result, date, device or
   browser context, and logged-in or logged-out state.
4. Test one parameter or supported filter at a time. Distinguish keyword,
   location, radius, work arrangement, employment type, salary, recency,
   industry, experience level, and portal-specific filters.
5. Reopen the observed URL in a clean, candidate-visible session where
   permissible, and record whether the intended state persists, partially
   persists, changes, or cannot be assessed. Never bypass access controls,
   CAPTCHAs, robots directives, rate limits, or login requirements.
6. Build a versioned inventory row for each portal, separating observed
   capability from the source-policy decision. An observed URL pattern remains
   `unapproved` until an accountable human records the permitted use.

## Required Inventory Fields

| Field | Required record |
| --- | --- |
| Portal identity | Source owner, brand, market, base search URL, and source-policy status. |
| Intended use | Candidate-initiated outbound link only, with no result retrieval or automated portal action. |
| Linking basis | Relevant source evidence, restriction, attribution requirement, accountable reviewer, and review date. |
| URL template | Tested pattern, parameter name, allowed value or ID, encoding rule, and state not represented by the URL. |
| Preference support | For each preference, mark `supported`, `partial`, `unsupported`, or `unknown`. |
| Observation evidence | Test date, tester, browser/device, session state, test URL, observed landing behaviour, and limitations. |
| Candidate disclosure | Encoded preferences, unencoded preferences, fallback search phrase or link, and broken-link message. |
| Change control | Revalidation cadence, change trigger, owner, and disable action for a stale or broken template. |

## Minimum Evidence To Capture

- Source-policy material and its applicability to the intended linking action.
- One attributed observation per claimed URL parameter or filter value.
- Known conditions that alter behaviour, including login, locale, device,
  browser, redirects, expired values, or portal-side defaults.
- Evidence that a portal accepts, ignores, rewrites, or removes each tested
  parameter.
- Explicit distinction between a tested URL, a stable supported template, and
  an approved production use.
- Missing evidence, failed tests, restrictions, and non-portal fallback.

## Analysis Plan

1. Maintain separate columns for technical observation, candidate experience,
   and permission. A successful URL test cannot fill the permission column.
2. Identify only the smallest reliable subset of preferences for each portal.
   Do not claim full filter parity when a material preference is unencoded.
3. Define the candidate-facing disclosure for partial links, including the
   portal name, filters encoded, filters not encoded, and manual next step.
4. Recommend a revalidation cadence and fail-closed behaviour for template
   changes, redirects, or broken links.
5. Submit the completed inventory as evidence for a source-specific decision;
   do not mark any portal path approved in this research task.

## Completion Criteria

- Each researched portal has a separate inventory row with capability,
  limitation, and source-policy evidence.
- Every supported preference has observed URL behaviour and a documented
  candidate disclosure.
- Each portal is classified as `approved for intended outbound linking`,
  `restricted`, `not approved`, or `unknown`, only through the accountable
  source-policy decision process.
- Unsupported, partial, blocked, or stale templates have a non-portal
  fallback and a disable/revalidation rule.

## Stop Conditions

- Do not automate, scrape, retrieve, ingest, authenticate to, submit to, or
  otherwise mutate a portal as part of this task.
- Stop using a portal path where terms, technical controls, or authorised
  guidance prohibit the intended observation or linking use.
- Do not bypass CAPTCHAs, robots directives, rate limits, access controls, or
  logins.
- Do not claim complete search coverage, permanent URL stability, or source
  permission from a visible parameter, browser observation, or personal
  workflow alone.

## Decision Impact

This task can provide evidence for a later, source-specific outbound-link
decision and the `IDEA-014` design inventory. It cannot approve a portal,
scraping, automated retrieval, data retention, external action, or release.

## Current Execution Disposition

`FIND-GAP-003` records the initial policy review and the minimum evidence
package required for one portal. It found no portal-ready, affirmative
outbound-link path. URL-parameter observation has not been performed because
it follows, rather than establishes, source-specific permission. The gap
therefore remains open and the non-portal fallback remains the only usable
path.
