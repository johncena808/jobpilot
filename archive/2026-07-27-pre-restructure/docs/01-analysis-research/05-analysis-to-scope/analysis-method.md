---
id: ATS-METHOD-001
status: active
owner: product-research-owner
last-reviewed: 2026-07-21
authority: plan
human-approval-required: true
links:
  - ./README.md
  - ../04-synthesis-and-decision-inputs/singapore-jobpilot-research-report.md
  - ../../00-governance/evidence-policy.md
  - ../../00-governance/ai-agent-governance.md
---

# Analysis-to-Scope Method

## Decision Chain

Use this chain without skipping a stage:

`evidence -> finding -> insight -> opportunity -> concept -> selected outcome -> scope boundary -> success measures -> human decision`

An item inherits the limitations of its upstream evidence. Rewording, aggregation, scoring, or repeated AI-agent agreement does not increase evidence strength.

## Unit of Analysis

Every analysis row must state:

- the affected candidate and situation;
- the observation or finding and its evidence link;
- evidence strength and limitations;
- the candidate consequence;
- the interpretation or opportunity;
- source, data, AI, accessibility, safety, technical, and operational constraints;
- assumptions, gaps, dependencies, and stop conditions;
- the downstream decision or artefact it may inform.

## Analysis Rules

1. Preserve source language and explicit `unknown` values; do not fill evidence gaps with model inference.
2. Separate cross-industry patterns from industry-specific constraints.
3. Do not describe public guidance, stakeholder profiles, or AI-agent review as direct stakeholder evidence.
4. Frame opportunities as desired candidate progress, not predetermined screens or technology.
5. Compare at least three materially different concepts, including a low-dependency or manual baseline.
6. Score concepts using recorded evidence; do not hide veto conditions inside an average score.
7. Select the smallest complete end-to-end outcome, not a list of disconnected features.
8. Define success and harm guardrails before creating implementation tasks.
9. Carry every unresolved blocking gap into the scope gate.
10. Record rejected and deferred options so they do not silently re-enter delivery.

## Concept Evaluation Criteria

Use a 0-to-4 ordinal scale with written justification. Scores support comparison but do not make the decision.

| Criterion | Question | Veto condition |
|---|---|---|
| Evidence fit | Does the concept address traceable findings without overstating them? | Relies on a disproven or unsupported claim |
| Candidate outcome | Can the candidate complete a meaningful job-seeking task? | No complete candidate outcome |
| Cross-industry coverage | Can contrasting operational/non-PMET and specialised/PMET cases be represented? | Collapses all work into an IT/office default |
| Source independence | Can essential value operate with candidate-entered data and synthetic fixtures? | Requires an unapproved source or link |
| Human control | Does the candidate confirm facts, changes, and actions? | Infers or executes an external action |
| Data minimisation | Can it avoid resumes, identity, sensitive data, and provider processing initially? | Requires unapproved personal-data processing |
| Accessibility and degradation | Can the task work accessibly when a source or AI is unavailable? | Essential value disappears in degraded mode |
| Safety and fairness | Are provenance, unknowns, protected traits, scam limits, and outcome claims controlled? | Predicts hiring or certifies safety |
| Technical testability | Can deterministic fixtures and acceptance scenarios evaluate it? | Cannot establish reproducible correctness |
| Learning value and reversibility | Will a small experiment resolve an important assumption without locking architecture? | High irreversible cost before learning |

## Score Interpretation

- `0`: contradicts evidence or fails the criterion.
- `1`: weak fit with major unresolved dependencies.
- `2`: plausible but materially uncertain.
- `3`: supported enough for bounded concept evaluation.
- `4`: strongly supported within the current evidence boundary.

Any veto condition overrides the total score. No score establishes user demand, legal compliance, source permission, accessibility conformance, security acceptance, or human approval.

## Required Reviews

The final recommendation requires named human review across product, career/domain, research, source, privacy/legal, technical/architecture, data, AI where relevant, accessibility, security, quality, and operations. A reviewer may record `not applicable` only with a rationale accepted by the accountable owner.

## Output Authority

Workpapers remain analysis records. Drafts copied into `02-ideation-scope` remain planned or draft until the linked decision is approved. Executable schemas, fixtures, tests, and CI evidence belong with their owning code and are linked from documentation rather than duplicated here.
