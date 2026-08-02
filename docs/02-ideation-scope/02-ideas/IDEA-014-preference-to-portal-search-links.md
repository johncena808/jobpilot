---
id: IDEA-014
status: gated
owner: product-owner
last-reviewed: 2026-08-01
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-004
  - ../01-opportunities/opportunity-map.md#opp-006
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-002-source-permission.md
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-003-freshness-identity.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-002-source-policy.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../01-analysis-research/04-synthesis/gaps/pending-research/GAP-003-portal-url-capability-and-permission-inventory.md
---

# IDEA-014 - Preference-to-Portal Search Links

## Candidate Outcome

Let a candidate select job preferences such as target role, keywords,
location, work arrangement, employment type, salary preference, and recency.
JobPilot then presents clearly labelled links to the named portals' own search
pages, using a portal-specific URL template when the preference can be safely
represented. The candidate deliberately opens the portal, controls any further
filters there, and manually pastes promising postings back into JobPilot.

## Research Disposition

This is a distinct, later, gated outbound-navigation concept. Current public
evidence supports that LinkedIn, Indeed, MyCareersFuture, and Jobstreet offer
job searches and filters, and some live search URLs expose query or sort
parameters. It does not establish that every portal filter has a stable,
shareable URL parameter or that every portal permits product-generated links.
Do not claim that a generated link returns all matching jobs, preserves every
preference, or has complete market coverage.

## Constraints to Carry Forward

- Maintain a versioned, source-specific URL-template registry; never apply one
  portal's parameter names, values, or identifiers to another portal.
- Use only a documented and approved linking path for each source. A visible
  URL pattern or successful browser test is not linking permission.
- Display which preferences were encoded, which could not be encoded, and the
  target portal before the candidate opens the link.
- When a preference is unsupported, generate a conservative portal search link
  using only supported inputs and tell the candidate to set the remaining
  filters on the portal. Do not invent parameter values or silently drop a
  material preference.
- The action is user-initiated outbound navigation only: do not load results,
  scrape, ingest, automate clicks, log in, or infer an application state.
- Provide a non-portal fallback, such as an editable search phrase or manual
  search guidance, if a source template breaks, the source blocks linking, or
  no approved template exists.

## Design Prerequisite: Portal URL Capability Inventory

Before designing or building this capability, create and maintain a
portal-by-portal inventory. It is the source of truth for which search links
JobPilot may offer and which candidate preferences each link can represent.
Each row must record:

| Inventory field | Required record |
| --- | --- |
| Portal identity | Source owner, portal brand, base search URL, country/market, and source-policy status. |
| Linking basis | Named approval or restriction, intended outbound-link use, attribution requirement, and review/expiry date. |
| URL template | The tested URL pattern, parameter names, allowed values or IDs, encoding rules, and any state that cannot be represented in a URL. |
| Supported preferences | Role/keywords, location, radius, work arrangement, employment type, salary, recency, industry, experience level, and any portal-specific filters. Mark each as supported, unsupported, partial, or unknown. |
| Verification evidence | Test URL, observed portal result, verification date, tester, logged-in/logged-out condition, and known browser/device limitations. |
| Candidate experience | Labels for encoded and unencoded preferences, expected landing behaviour, fallback search phrase/link, and failure message. |
| Change control | Revalidation cadence, change trigger, owner, and the action to disable a stale or broken template. |

No portal-specific generated link is eligible for design validation or release
until its inventory row is complete, current, source-approved for the intended
linking use, and verified against the target portal. An incomplete row results
in the non-portal fallback, not a guessed URL.

## Validation Questions

- Which exact portal URL templates and filter values are stable enough to
  support, and how will they be revalidated after portal changes?
- Does each source owner permit the intended outbound-link construction and
  attribution?
- Can candidates understand an approximate link versus a fully encoded search,
  including cases where the portal changes its filters after landing?
