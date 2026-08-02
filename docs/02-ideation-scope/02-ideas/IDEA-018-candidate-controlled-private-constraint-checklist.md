---
id: IDEA-018
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: Later
links:
  - ../01-opportunities/opportunity-map.md#opp-001
  - ../01-opportunities/opportunity-map.md#opp-003
  - ../01-opportunities/opportunity-map.md#opp-006
  - ../../01-analysis-research/03-findings/market-and-industry/FIND-GAP-004-sector-profile-library.md
  - ../../01-analysis-research/04-synthesis/reports/sector-profile-library/README.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-004-data-consent-retention.md
  - ./IDEA-001-provenance-first-role-comparison.md
  - ./IDEA-012-paste-first-job-capture-and-field-normalization.md
  - ./IDEA-017-sector-terminology-and-job-language-explainer.md
---

# IDEA-018 - Candidate-Controlled Private Constraint Checklist

## Candidate Outcome

Let a candidate define private job preferences and non-negotiables, then see
them flagged as soon as a captured job has source-stated facts available. The
candidate chooses both the preference and how much it matters:

| Priority | Meaning |
| --- | --- |
| `must have` | An explicit source conflict needs immediate attention before the candidate relies on the role. |
| `prefer` | A source match is useful, but an explicit conflict is not an automatic stop. |
| `flexible` | Show the source fact for awareness without treating it as a conflict. |
| `not relevant` | Do not assess or flag this preference for the candidate. |

The result is decision support, not an eligibility, accommodation, or
suitability verdict. A source-stated condition can be `aligned`, `potential
conflict`, `not stated`, `ambiguous`, or `not assessed` against the candidate's
private preference.

## Preference Setup

Offer a preset dropdown for source-comparable preferences, with the candidate
able to activate only what matters to them:

- location or commute area;
- work arrangement: on-site, hybrid, remote, or another stated arrangement;
- schedule: fixed hours, shift pattern, weekends, on-call, or overtime;
- employment and contract type, fixed term, renewal wording, or start timing;
- pay range or pay basis where the candidate deliberately records one;
- travel, site, outlet, or work-setting requirement;
- career stage, role level, or industry preference; and
- any other source-stated requirement the candidate chooses to track.

The candidate may also add a custom preference as a short private text note.
A custom preference can optionally be mapped by the candidate to a known job
field, such as `schedule` or `location`. Until it is mapped or manually
reviewed, it remains `not assessed`; JobPilot does not infer its meaning or
attempt an AI match by default.

## Post-Capture Flagging Flow

1. `IDEA-012` captures the job's structured fields and supplied description
   text, preserving evidence spans, missingness, and source wording.
2. After capture, the checklist compares only source-stated facts against each
   active preset or candidate-mapped custom preference.
3. The job summary groups flags by priority. `must have` items with an explicit
   source conflict are prominent; `prefer` and `flexible` items remain visible
   but do not imply a rejection.
4. A missing or vague job detail produces `not stated` or `ambiguous`, not a
   conflict. The candidate can send it to the clarification list or add a
   private note.
5. The candidate can change the priority, edit or delete a preference, dismiss
   a flag, or review the exact source span at any time.

## Deterministic Comparison Boundary

For a preset that maps to a captured source field, design may use transparent,
deterministic comparison rules. For example, an explicit `fully on-site` source
fact can be marked a potential conflict against a `must have remote` preference.
The rule must show both source and preference; it cannot silently apply a
sector stereotype or missing-value assumption.

Custom text, mixed prose, and terms that need sector interpretation remain
manual by default. `IDEA-017` can explain a source term from its governed
registry, but it does not infer what the candidate's custom text means. Any
later AI interpretation is optional, source-grounded, candidate-reviewed, and
subject to `IDEA-005` and provider/privacy gates.

## Privacy and Safety Constraints

- Treat preferences and their priority as candidate-controlled private data.
  Do not transmit them to employers, recruiters, agencies, portals, or AI
  providers by default.
- Do not ask why a preference exists. The candidate may use a neutral label or
  leave it blank.
- Do not infer health, disability, caregiving, family circumstances, language
  ability, physical ability, citizenship, eligibility, or accommodation needs.
- Do not turn an explicit source condition into a personal-status check. A
  licence, registration, clearance, language, or physical condition remains a
  source fact or a candidate-declared, unverified record where applicable.
- Do not automatically reject a job, hide it, change application status, or
  contact an external party because of a flag.
- Keep original source facts, candidate preferences, candidate notes, and any
  later employer answer distinct with provenance and deletion controls.

## Design Prerequisite: Preference and Flag Contract

Before design or build, define a field-level contract for every preset:

| Contract field | Required record |
| --- | --- |
| Preset identity | Label, candidate-facing explanation, sector applicability, and source field(s) it may compare. |
| Input boundary | Allowed preference values, optional free text, validation, and whether a value can be local-only. |
| Comparison rule | Explicit source values that yield `aligned`, `potential conflict`, `ambiguous`, `not stated`, or `not assessed`. |
| Priority effect | How `must have`, `prefer`, and `flexible` change presentation without changing the underlying source fact. |
| Disclosure boundary | Data that must never be requested, inferred, placed in an external URL, or automatically transmitted. |
| Failure and fallback | Behaviour for an incomplete job, unsupported custom text, conflicting source evidence, or unavailable AI. |
| Review control | Accountable product, privacy, accessibility, and sector-review owner; version and refresh trigger. |

## Validation Questions

- Can candidates set a preference and its deal-breaker level without disclosing
  the reason behind it?
- Can they distinguish an explicit source conflict from a missing or ambiguous
  job detail?
- Does flag grouping help candidates decide what to clarify without causing
  them to mistake a flag for a rejection or an eligibility result?
- Can custom preferences remain useful without unsafe interpretation or an AI
  dependency?
