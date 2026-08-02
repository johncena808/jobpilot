---
id: IDEA-008
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ./IDEA-010-external-ai-prompt-assistant.md
  - ../../../prototypes/legacy-single-file/jobpilot.html
  - ../../01-analysis-research/03-findings/privacy-accessibility-and-operations/FIND-source-legitimacy-and-anti-scam.md
  - ../../01-analysis-research/05-analysis-to-scope/workpapers/constraint-register.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-002-source-policy.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
---

# IDEA-008 - Official Verification and Candidate-Controlled Safety Research

## Candidate Outcome

Let a candidate research a company, listing, agency, or recruiter through a
visible safety workspace. It preserves the captured job URL, advertised
employer, agency or recruiter identity, contact channel, and timestamps; shows
official verification steps and urgent scam warnings; and lets the candidate
save their own attributed findings and notes.

The workspace may offer three candidate-controlled paths:

1. Official verification links for relevant company, agency, and recruiter
   records.
2. Outbound web-search query packs that the candidate deliberately opens in
   their chosen search engine.
3. A ready-to-paste external-AI research prompt under `IDEA-010`, where the
   candidate controls what information leaves JobPilot and reviews any returned
   text as user-supplied material.

## Working Direction

Show source facts and candidate research states, not an overall safety score.
Examples include `official record matches`, `official record mismatch`,
`urgent safety warning`, `unverified public mention`, `not found`, `not
checked`, and `source unavailable`.

Urgent warnings must be tied to official guidance, such as a request for an
advance payment, use of the candidate's bank account, or Singpass credentials,
password, or QR-code access. A valid agency licence number by itself must not
be presented as proof that a contacting person is genuine.

## Research Disposition

Job scams and agency impersonation are material user-safety risks, but public
web signals cannot establish that an individual listing, recruiter, or company
is safe or fraudulent. This remains a later gated concept because external
search, source rights, personal-data handling, defamation risk, AI-provider
controls, and user-comprehension evaluation need explicit review.

## Constraints to Carry Forward

- Preserve the original job source, the candidate's selected research URLs,
  their timestamps, and the distinction between official records, candidate
  notes, and unverified public mentions.
- Direct candidates to independently found official company contact channels,
  official company or business registries, and official employment-agency or
  personnel directories where relevant. Do not treat a source presence, an
  agency number, or a search-result rank as proof of safety.
- Never label a company, listing, recruiter, agency, or individual job `safe`,
  `legitimate`, `scam`, or `fraudulent` based on automated or public-web
  signals. Do not make a legal, employment-agency, or defamation conclusion.
- Show high-risk official warnings prominently and direct the candidate to the
  relevant official help or reporting channel. JobPilot must not contact a
  source, submit a report, or take another external action for the candidate.
- Treat third-party complaints, social posts, forums, and search snippets as
  `unverified public mention`; preserve attribution and do not restate them as
  facts.
- Keep external-AI prompt export optional. Redact or minimise candidate data,
  disclose the destination, and require candidate review before any imported
  output is stored or used.
- Any in-app search integration is separately gated on the provider's
  documented API, terms, cost, retention, display, and attribution rules.
  A user-initiated outbound link is not permission to ingest or retain results.
- Technical feasibility work may compare documented APIs, approved source
  routes, and browser tools such as Playwright or HTTP clients only where
  authorised. Do not bypass CAPTCHA, login, robots controls, rate limits, or
  other access restrictions, and do not use credentials or workaround routes.

## Design Prerequisite: Candidate Safety Research Scenarios

Before implementation, design and test at least these scenarios:

1. A job is present on an independently found official careers page.
2. A company record exists but the recruiter contact details do not match an
   official source.
3. An agency licence is real but the contacting person may be impersonating
   the agency.
4. The candidate receives an advance-payment, bank-account, or Singpass
   request.
5. Web searches find negative public commentary without an official finding.
6. No official company or job record can be found.
7. An external search result or AI output contains malicious instructions,
   unsupported claims, or unnecessary personal data.

For every scenario, define the source evidence, displayed state, candidate
action, manual fallback, retention rule, and prohibited conclusion.

## Validation Questions

- Can candidates distinguish an official mismatch from a lack of online
  evidence and from an unverified public allegation?
- Do urgent warnings cause candidates to pause and use an official channel
  without causing JobPilot to overstate certainty?
- Can the candidate complete useful research through outbound search and
  external-AI prompts when no in-app search provider is approved?
