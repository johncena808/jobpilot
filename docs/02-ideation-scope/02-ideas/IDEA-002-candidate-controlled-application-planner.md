---
id: IDEA-002
aliases:
  - CPT-002
status: draft
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Now-candidate
links:
  - ../01-opportunities/opportunity-map.md#opp-002
  - ../../01-analysis-research/05-analysis-to-scope/workpapers/concept-scorecard.md
  - ../../01-analysis-research/05-analysis-to-scope/workpapers/scope-traceability-matrix.md
---

# IDEA-002 - Candidate-Controlled Application Planner

## Candidate Outcome

Let a candidate plan artefacts, deadlines, assessments, interviews,
acknowledgements, notes, and personally confirmed status across different
application paths. Keep every candidate-confirmed application as a record the
candidate can update when they submit, receive an acknowledgement, are invited
to interview, are rejected, withdraw, or receive another outcome.

For an active candidate-confirmed application with no candidate-recorded status
update for 14 days or more, show a follow-up review alert: "No update recorded
for 14 days. Review this application and decide whether to follow up." The
candidate can update the record, set a later reminder, record that no follow-up
is wanted, or choose their own follow-up action.

## Research Disposition

The analysis recommends advancing this concept and assessing it alongside
`CPT-001`. It remains a draft idea pending human scope disposition.

## Constraints to Carry Forward

- `Applied` is set only by deliberate candidate confirmation or an approved
  candidate-attached receipt.
- Saves, opens, redirects, parsers, and model activity never imply `Applied`.
- Application, employer-contact, interview, rejection, withdrawal, and other
  status changes are recorded by the candidate or from an approved
  candidate-attached receipt; JobPilot must not infer them from silence.
- The 14-day alert means only that no update has been recorded. It must not say
  that the employer has ignored, rejected, or "left on read" the candidate.
- The alert may prompt candidate review, but must not contact the employer,
  send a message, submit a form, or take another external action.
- The planner must not perform external application or messaging actions.
