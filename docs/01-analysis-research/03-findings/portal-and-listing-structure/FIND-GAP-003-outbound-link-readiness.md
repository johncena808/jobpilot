---
id: FIND-GAP-003
status: draft
owner: source-policy-research-worker
last-reviewed: 2026-08-02
authority: finding
human-approval-required: true
links:
  - ../../04-synthesis/gaps/pending-research/GAP-003-portal-url-capability-and-permission-inventory.md
  - ../../04-synthesis/decision-inputs/dec-002-source-policy.md
  - ../../04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ../../04-synthesis/decision-inputs/dec-004-data-consent-retention.md
  - ../../02-structured-studies/source-viability-cards/README.md
  - ../../02-structured-studies/source-viability-cards/SRC-MCF.md
  - ../../02-structured-studies/source-viability-cards/SRC-CAREERSGOV.md
  - ../../02-structured-studies/source-viability-cards/SRC-JOBSTREET-SEEK.md
  - ../../02-structured-studies/source-viability-cards/SRC-INDEED.md
  - ../../02-structured-studies/source-viability-cards/SRC-LINKEDIN.md
  - ../../02-structured-studies/source-viability-cards/SRC-ADZUNA.md
  - ../../02-structured-studies/source-viability-cards/SRC-JOOBLE.md
  - ../../02-structured-studies/source-viability-cards/SRC-DATAGOV-MOM.md
  - ../../02-structured-studies/source-viability-cards/SRC-GOOGLE-INDEXING.md
  - ../../../02-ideation-scope/02-ideas/IDEA-014-preference-to-portal-search-links.md
---

# Visible Search URLs Do Not Establish Outbound-Link Readiness

## Finding

`evidence-bounded finding`: A visible search URL or a candidate's successful
manual search is technical observation only. It can show that a portal accepted,
rewrote, or ignored a parameter in that observed context; it cannot establish
that the parameter is stable, complete, shareable, or permitted for
product-generated outbound links.

The current evidence is insufficient to design or validate a portal-specific
`IDEA-014` link for any named portal. The first-slice source policy remains
source-independent: candidate-entered reference text and a source URL may be
kept as reference data, but source-specific clickable navigation requires a
separate recorded approval. [`DEC-002`](../../04-synthesis/decision-inputs/dec-002-source-policy.md)
does not approve automated linking, and [`IDEA-014`](../../../02-ideation-scope/02-ideas/IDEA-014-preference-to-portal-search-links.md)
requires a complete, current, source-approved, portal-specific inventory row
before design validation or release.

## Evidence Scope And Limitations

This desk-research finding reviewed the pending `GAP-003` task, `IDEA-014`,
the nine completed [source viability cards](../../02-structured-studies/source-viability-cards/README.md),
and the current `DEC-001` through `DEC-005` decision inputs. It also checked
the official terms or policy pages cited below. No portal search page, listing,
account, credential, application flow, API, or automation was accessed in this
work.

The evidence does not test URL parameters, result fidelity, redirects,
logged-in behaviour, market coverage, commercial terms, attribution wording,
or partner eligibility. A statement that a permission was not identified in
the reviewed public material is an evidence gap, not proof that no permission
exists.

## Four Separate Questions

| Question | What the evidence can establish | What it cannot establish | JobPilot control |
| --- | --- | --- | --- |
| Visible URL behaviour | A browser observation may show that a named parameter was present, rewritten, removed, or retained for one test. | Permission, contractual stability, filter completeness, result accuracy, or behaviour in another session, market, device, or portal version. | Record it as `observed`, never as `supported` or `approved` by itself. |
| Outbound-link permission | Current official terms, documented linking guidance, or written source-owner permission can define whether JobPilot may generate a hyperlink to the specified portal route. | Retrieval, copying, caching, displaying portal content, automated access, or an approval for another route or source. | Require permission for the exact source owner, market, route class, product use, attribution, and review period. |
| Retrieval and retention | A source agreement may state what requests, fields, redirects, logs, attribution, caching, and deletion are allowed. | Permission to retain candidate preferences or portal content merely because a link is rendered. | Do not prefetch, resolve, validate, snapshot, or store destination content. Keep candidate-entered preferences session-only unless deliberately saved under `DEC-004`; keep an unapproved template only as governed research evidence, never as a product-exposed route. |
| Automation | A candidate's deliberate click can be distinguished from JobPilot operating a portal session. | That a generated URL is allowed, or that scripted URL checks, redirect following, browser control, or repeated probes are harmless or permitted. | Generate no network request before the candidate acts; no automated click, portal-page load, login, filter change, link-health crawl, or result ingestion. |

Rendering an `href` from candidate-entered preferences may avoid a portal
request before the click, but it is still a product-generated linking use. The
source owner, not the URL's visibility, determines whether that use is allowed.
Once a URL is opened, the destination portal can receive the URL and its query
values; those values can reveal job-search preferences. The product must not
place resume, identity, protected, or other sensitive information in a portal
URL, and must disclose the destination and encoded preferences before the
candidate opens it. [`DEC-004`](../../04-synthesis/decision-inputs/dec-004-data-consent-retention.md)
keeps preferences session-only unless the candidate deliberately saves them.

## Current Portal Readiness

| Portal or source path | Permission evidence relevant to product-generated links | Retrieval, retention, and automation evidence | Readiness for an `IDEA-014` portal-specific link |
| --- | --- | --- | --- |
| MyCareersFuture | Its terms say caching and links to the website or content are prohibited unless authorised, and require prior written permission for hyperlinking, framing, or similar activities. [MyCareersFuture terms](https://employer.mycareersfuture.gov.sg/terms-of-use) | The viability card has no authorised search API or product reuse terms. Public browsing does not authorise ingestion, caching, or automated access. | `not ready`: obtain written permission that expressly covers the proposed search-link route and use. |
| Careers@Gov | Its terms require prior permission before hyperlinking to or framing the website or its content, and reserve the right to disable unauthorised links. [Careers@Gov terms](https://www.careers.gov.sg/terms-of-use/) | The existing card records no public listing-search API or retention/expiry agreement. Its site terms also permit access restrictions. | `not ready`: obtain written PSD/PMO permission for the exact route and product use. |
| JobStreet / SEEK | JobStreet terms prohibit linking to content or information unless permitted, and limit use of website material to personal, non-commercial use unless expressly permitted. [JobStreet terms](https://sg.jobstreet.com/terms) | The terms prohibit automated access, query, search, copying, collection, mining, or harvesting unless a supplied interface permits it. The SEEK API is a partner-gated hiring integration, not evidence for candidate search links. | `not ready`: a partner/API route or written permission must specifically cover candidate-facing generated search links. |
| Indeed | The reviewed terms do not supply a positive permission for JobPilot's generated deep-search links; this is an unresolved evidence gap, not a prohibition finding. | The terms prohibit unauthorised automated access, data mining, extraction, copying, framing, and automated submissions. [Indeed terms](https://sg.indeed.com/legal?hl=en_SG) | `unknown and not ready`: obtain an official written answer for the generated-link use before design validation. |
| LinkedIn | The reviewed prohibited-software guidance is not a positive linking licence; no source-specific permission for generated search links was identified in this desk review. | LinkedIn prohibits third-party software that scrapes, changes appearance, or automates website activity. [LinkedIn prohibited-software guidance](https://www.linkedin.com/help/linkedin/answer/a1341387/prohibited-software-and-extensions) | `unknown and not ready`: obtain an authorised partner or written source-owner route before design validation. |
| Adzuna and Jooble APIs | Their API documentation may govern API responses or display, but is not evidence that a separate portal search URL or an underlying listing source may be linked to without restriction. | Both cards remain `experimental`; Adzuna has attribution and removal conditions, while Jooble's attribution, retention, source-rights, pricing, and Singapore-quality evidence are unresolved. | `not ready`: treat API retrieval/display rights and portal-link rights as separate evidence tracks. |
| data.gov.sg MOM vacancy data and Google Indexing API | Neither is a portal-search-link authority: MOM data is aggregate market context, and the Indexing API is for verified site owners' publishing notifications. | Their documented access does not provide live individual job retrieval or a third-party portal-navigation path. | `out of scope` for `IDEA-014` portal links. |

The first three rows contain express link restrictions. The Indeed and LinkedIn
rows remain unknown because the materials reviewed establish automation limits
but do not provide the affirmative, route-specific permission `GAP-003`
requires. Neither situation can be converted into permission by a successful
browser test, a known URL shape, a redirect, or a source adapter.

## Minimum Evidence Required Per Portal Before Design

No item below may be substituted with evidence from another portal, an
unofficial parameter list, an existing adapter, a search-engine result, or a
successful manual click. The evidence package must contain all of the
following for one named portal:

1. **Current policy record.** An official terms, linking, API, affiliate, or
   partner document URL; the source owner and market it applies to; page
   version or last-updated date; retrieval date; relevant quoted/paraphrased
   clause; and an explicit statement of whether it covers a product-generated
   search link rather than only human browsing or content use.
2. **Affirmative route-specific permission.** A current official policy or
   written source-owner confirmation that identifies JobPilot, permits the
   candidate-initiated outbound link, and states the allowed base/search route,
   query construction, commercial status, attribution/branding, click or
   referral handling, restrictions, expiry, and revocation contact. Silence,
   a generic website licence, an API key, or anti-scraping terms are not this
   evidence.
3. **URL-template specification.** A source-issued specification or an
   approved observation plan that records the base URL, every parameter name,
   encoding rule, allowed value or identifier, locale/market requirement,
   redirect behaviour, and every material preference the URL cannot represent.
   Candidate preferences must be mapped one by one, not inferred from another
   portal.
4. **Permitted, candidate-visible technical observation.** Only after the
   permission record allows it, one controlled observation for each claimed
   parameter/value: start URL, selected preference, final displayed URL,
   landing state, logged-in/logged-out state, date, browser/device, and whether
   the portal retained, rewrote, ignored, or removed the parameter. Capture
   only the minimum evidence needed to assess the URL, not listing content.
5. **Preference and privacy record.** A field-level list of values JobPilot
   may place in the URL, prohibited values, URL/log/referrer exposure, any
   candidate disclosure or consent requirement, JobPilot telemetry, and
   retention/deletion rule. This must align with [`DEC-004`](../../04-synthesis/decision-inputs/dec-004-data-consent-retention.md): no resume, identity, sensitive, or inferred data in the URL; session-only preferences unless deliberately saved.
6. **Non-retrieval and automation boundary.** A tested implementation contract
   showing that template selection and rendering make no portal request, and
   that the only navigation is a deliberate candidate action. It must prohibit
   prefetching, redirect resolution, link-health crawling, portal DOM access,
   filter automation, login, result ingestion, and portal-content persistence.
7. **Candidate disclosure and fallback.** The exact portal name, encoded and
   unencoded preferences, material limitation, manual next step, editable
   search phrase, and non-portal fallback. A material preference may not be
   silently dropped.
8. **Change control and accountable decision.** A named owner, review cadence,
   source-policy expiry or trigger, revalidation/disable procedure, test
   evidence location, and a decision record with named human source, privacy,
   legal, security, quality, and product approval as required by `DEC-002`.
   The decision must classify only this portal and route; this finding cannot
   supply that approval.

Until all eight items exist and the accountable decision is recorded, the
only safe experience is the non-portal fallback described by `IDEA-014`: an
editable search phrase or manual search guidance, with no guessed portal URL.

## Decision Impact

This finding narrows `GAP-003`; it does not complete it. The later inventory
may record visible URL behaviour as one evidence column, but it must keep
permission, retrieval/retention, and automation as independent columns with
independent evidence. A portal-specific generated link remains `unknown`,
`restricted`, or `not approved` until the source-specific decision process
records otherwise.

The result preserves the current MVP boundary in [`DEC-003`](../../04-synthesis/decision-inputs/dec-003-mvp-boundary.md): candidate-controlled,
source-independent comparison works without any live portal integration. It
does not authorise source navigation, content retrieval, data retention,
automation, source selection, or release.
