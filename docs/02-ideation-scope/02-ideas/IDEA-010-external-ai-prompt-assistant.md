---
id: IDEA-010
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ./IDEA-005-ai-driven-job-matcher-and-detail-extractor.md
  - ./IDEA-008-company-research-and-safety-checks.md
  - ../01-opportunities/opportunity-map.md#opp-005
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-005-ai-boundary.md
  - ../../../prototypes/legacy-single-file/jobpilot.html
---

# IDEA-010 - External AI Prompt Assistant

## Candidate Outcome

Let a candidate generate a ready-to-paste prompt for an external AI tool from a
selected role, candidate constraints, and the desired task, then review the
returned output as user-supplied text before importing anything back into
JobPilot.

JobPilot generates and displays the prompt only. It does not send the prompt,
candidate data, or imported output to an external AI provider, employer,
recruiter, or other third party. Any copy-and-paste into a candidate-selected
external AI tool is a deliberate candidate action outside JobPilot.

One intended task is company, recruiter, or job-listing research. The generated
prompt must ask for attributable sources, distinguish official records from
unverified public mentions, preserve unknowns, and prohibit a safety, scam, or
hiring conclusion.

## Gate

Hold this as a later-gated concept until prompt disclosure, data minimisation,
redaction, copy/export controls, prompt-injection handling, and review of
imported output are defined.

## Constraints to Carry Forward

- Do not automatically transmit candidate data to an external AI provider or
  any other third party.
- Before copying, identify the candidate-selected destination and show exactly
  what text will leave JobPilot. The candidate may remove fields or cancel.
- Do not share candidate data with an employer, recruiter, employment agency,
  job portal, or another candidate.
- Treat imported content as candidate-supplied, reviewable text; do not assume
  that an external AI provider's output is factual or safe.
- External-AI prompt export is an optional alternative when JobPilot's internal
  AI is unavailable; it does not guarantee that the candidate's chosen tool is
  available or correct, and it never changes a JobPilot application state.

## Retention Reason

Bring-your-own-AI support can complement internal AI execution and let users
work with their preferred provider, but JobPilot must keep user control over
what leaves the app and over anything that comes back in.
