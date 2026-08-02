---
id: IDEA-019
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-002
  - ../01-opportunities/opportunity-map.md#opp-006
  - ../../01-analysis-research/03-findings/portal-and-listing-structure/FIND-PORTAL-001-field-variance.md
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-003-mvp-boundary.md
  - ./IDEA-001-provenance-first-role-comparison.md
  - ./IDEA-002-candidate-controlled-application-planner.md
  - ./IDEA-005-ai-driven-job-matcher-and-detail-extractor.md
  - ./IDEA-012-paste-first-job-capture-and-field-normalization.md
  - ./IDEA-018-candidate-controlled-private-constraint-checklist.md
---

# IDEA-019 - Candidate-Controlled Clarification Planner

## Candidate Outcome

When a captured job has a material missing, vague, or contradictory detail,
let the candidate decide whether it needs clarification and retain an editable
question for the appropriate moment. The planner groups source-bound
clarification items and lets the candidate set a personal action:

- `ask before applying`;
- `ask during interview`;
- `ask if contacted`;
- `research independently`; or
- `not important`.

The candidate can later record what they learned as a dated, candidate-entered
answer. It remains separate from the original job source and does not change
the captured posting's provenance.

## Research Disposition

`IDEA-012` can identify `not stated`, `ambiguous`, and contradictory source
facts, while `IDEA-001` can make those states comparable. Candidates still
need a deliberate next step: which unknown is material, what neutral question
to ask, when to ask it, and how to retain the answer without rewriting the
source record.

This is a later, candidate-controlled planning concept. It does not require an
employer, recruiter, portal, or AI provider to participate. It cannot make an
employer disclose missing information or verify a candidate-entered response.

## Candidate Flow

1. `IDEA-012` exposes a source field as `not stated`, `ambiguous`,
   contradictory, or incomplete, with the available evidence span.
2. The planner proposes a clarification item only from that visible source
   state. It does not assert that an employer has omitted a legally required
   detail or that the candidate must ask about it.
3. The candidate chooses whether the item matters and selects an action timing.
4. The planner provides a neutral, editable non-AI question template based on
   the source field and any visible ambiguity. For example, an unspecified
   work arrangement can become: "Could you clarify whether this role is
   on-site, hybrid, remote, or subject to a fixed roster?"
5. The candidate can edit, delete, reorder, or mark the question complete.
   No message is sent and no external system is opened.
6. If the candidate learns an answer, they record a dated note with optional
   context such as `recruiter call`, `interview`, or `candidate research`.
   The note remains candidate-entered, unverified, and distinct from the
   original source fact.

## Clarification Record Contract

Each item needs a record that distinguishes the source and the candidate's
own decision:

| Field | Required record |
| --- | --- |
| Source trigger | Job record, affected field, evidence span, and state: `not stated`, `ambiguous`, contradictory, or incomplete. |
| Candidate importance | Candidate-controlled priority or `not important`; no inferred urgency. |
| Planned action | Candidate-selected timing: before applying, during interview, if contacted, independent research, or none. |
| Question | Generated non-AI template, candidate-edited wording, and version. |
| Status | Draft, saved, asked by candidate, answered by candidate, deferred, or dismissed. No employer state is implied. |
| Candidate answer | Candidate-entered text, date, optional context, and `unverified` status. |
| Provenance | Clear separation from the original source fact and any later official evidence. |
| Retention | Candidate edit/delete control and the applicable retention boundary. |

## Constraints to Carry Forward

- Start with transparent, field-specific non-AI templates. The template must
  state only what is missing, vague, or contradictory in the supplied source.
- A clarification question is candidate-owned planning material, not a message
  draft that JobPilot sends, schedules, or presents to an employer or recruiter.
- Do not infer a question's urgency, a candidate's eligibility, an employer's
  willingness to answer, or an outcome from a saved or completed item.
- Preserve source text, candidate question, candidate answer, official
  verification evidence, and AI output as distinct data types.
- A candidate answer can inform their private comparison, but it does not
  rewrite the job posting, establish employer policy, or update a future
  capture without separate source evidence and candidate review.
- Do not prompt for sensitive health, disability, family, citizenship,
  language, physical-ability, licence-number, clearance, or personal data.
- `IDEA-018` may add a private-constraint context, but that context must never
  expose the reason behind a question or appear in an external message.
- Later AI may help a candidate rephrase a selected template only after the
  non-AI path is complete. It cannot choose the question, claim a missing fact,
  contact anyone, or generate an answer; it remains subject to `IDEA-005`.

## Validation Questions

- Can candidates distinguish a source unknown from their own clarification
  question and later candidate-entered answer?
- Do field-specific templates help candidates act without making the question
  feel mandatory or falsely urgent?
- Can the workflow remain useful without contact automation, AI, or disclosure
  of the reason a constraint matters?
- Do candidates understand that a saved or answered item does not change
  `Applied`, employer, or source status?
