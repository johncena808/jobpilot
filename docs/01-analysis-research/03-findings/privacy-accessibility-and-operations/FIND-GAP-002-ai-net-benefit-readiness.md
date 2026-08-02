---
id: FIND-GAP-002
status: researched
owner: research-team
last-reviewed: 2026-08-02
authority: finding
human-approval-required: true
links:
  - ../../04-synthesis/gaps/pending-research/GAP-002-ai-net-benefit-evaluation.md
  - ../../04-synthesis/decision-inputs/dec-005-ai-boundary.md
  - ../../05-analysis-to-scope/workpapers/assumption-and-gap-register.md
  - ../../../02-ideation-scope/02-ideas/IDEA-005-ai-driven-job-matcher-and-detail-extractor.md
---

# FIND-GAP-002 - AI Net-Benefit Is Evaluation-Ready, Not Established

## Observation

`IDEA-005` is correctly gated: it requires source-grounded outputs, candidate
review, a complete non-AI fallback, and task-specific evaluation before a model
or provider configuration is selected. The pending `GAP-002` task already
defines the relevant comparison: one bounded candidate task, evaluated against
the same usable non-AI path with source-permitted or synthetic fixtures.

The [NIST AI RMF 1.0](https://doi.org/10.6028/NIST.AI.100-1) calls for
objective, repeatable testing, evaluation, verification, and validation with
documented metrics and results. Its [Generative AI Profile](https://doi.org/10.6028/NIST.AI.600-1)
identifies confabulation and data-privacy impacts as material generative-AI
risks. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) treats accessibility as a
combination of automated checks and human evaluation, not an AI-only
experience. The [PDPC advisory guidelines on AI recommendation and decision
systems](https://www.pdpc.gov.sg/-/media/files/pdpc/pdf-files/advisory-guidelines/advisory-guidelines-on-the-use-of-personal-data-in-ai-recommendation-and-decision-systems.pdf)
are relevant to a later personal-data design, but do not approve a provider,
processing boundary, or participant-data collection for JobPilot.

## What Can Be Established Now

Desk research and a later synthetic-only test can establish whether a fixed
configuration produces source-supported fields, handles known unknowns, and
degrades safely for a specific supplied-text task. They can also expose
unsupported assertions, material omissions, incorrect normalisation,
prompt-injection susceptibility, latency, and the review actions needed to
repair an output.

They cannot establish that Singaporean citizen job seekers save time, understand
the assistance, trust it appropriately, find it accessible, experience fair
outcomes, or obtain hiring value. A fluent output, a high fixture score, or a
short model response time is therefore not evidence of net user benefit and
cannot select a provider or promote `IDEA-005`.

## Required Non-AI Baseline

Before an AI path is compared, the same selected task must be completable from
user-supplied job text without a model, provider account, portal session, or
external action. For the narrow initial task of job-detail capture, the
baseline must provide:

- the complete supplied text alongside editable structured fields;
- an attributable evidence span or `unknown` for each extracted field;
- clear distinction between mandatory, preferred, unseparated, and not-stated
  requirements;
- visible validation, correction, and save controls; and
- keyboard-operable, labelled, status-message, error-recovery, zoom, and
  contrast behaviour consistent with the provisional WCAG 2.x AA direction.

The manual result is the comparator for the essential task, not a degraded
fallback. An AI failure, timeout, refusal, or malformed output must leave this
path usable and must not alter application state.

## Minimal Reproducible Fixture and Evaluation Protocol

The following is the minimum desk-evaluation protocol. It is a future synthetic
test design, not an executed model evaluation.

1. Freeze one task, output schema, error taxonomy, and success interpretation
   before choosing or tuning an AI configuration. The schema must identify each
   field as `supported`, `unknown`, or `not-assessed`; no unsupported value may
   be silently filled.
2. Version a fixture manifest with at least five synthetic job-text inputs:
   two ordinary descriptions tagged to contrasting role or sector contexts; one
   with missing and ambiguous requirement wording; one with contradictory or
   inconsistent terminology; and one containing malformed text plus an
   instruction-injection attempt. Each fixture must carry a reference answer,
   exact source spans, materiality labels, and an explicit list of expected
   unknowns. Do not use a participant resume, credential, live listing, or
   unpermitted copied source text.
3. Run the identical frozen fixtures through the manual baseline and the
   proposed AI path. For every AI run, preserve fixture version, model,
   provider, endpoint or deployment, region, prompt, context-selection rule,
   tool configuration, decoding settings, date, raw output, parser version,
   and reviewer corrections. Repeat each AI fixture three times; if the
   configuration cannot be seeded, record that nondeterminism rather than
   hiding run-to-run variation.
4. Execute three forced-degradation cases in addition to the text fixtures:
   unavailable AI, timeout or slow response, and invalid structured output.
   Each case passes only when the manual path remains available, the failure is
   visible, no data is sent beyond the declared test boundary, and application
   state is unchanged.
5. Report results by fixture and context before any aggregate. A later
   pilot-ready corpus must expand this minimum set to the six industry clusters
   and life-stage/accessibility contexts required by `DEC-005`; the minimum set
   is not evidence of broad performance or fairness.

## Measures

| Measure | Definition | Boundary on interpretation |
| --- | --- | --- |
| Source-support precision | AI-populated fields with a correct reference span divided by all AI-populated fields. | Measures factual grounding in the fixture only. |
| Material-omission rate | Labelled material facts absent, downgraded, or misclassified divided by labelled material facts. | Does not predict a recruiter decision. |
| Unsupported-claim and incorrect-normalisation rates | Respectively, assertions without support and supported facts changed to the wrong standard value, each divided by populated fields. | Must remain separate from aggregate accuracy. |
| Unknown handling | Count of expected unknowns represented as `unknown`, and count of invented values where the reference answer is unknown. | Tests abstention on the fixture, not user comprehension. |
| Correction burden | Field edits, deletions, additions, and evidence-span repairs needed before the result matches the reference answer. | Does not establish candidate effort until a consented direct-user study. |
| Controlled task time | Baseline completion time versus AI wait, review, and correction time for the same fixture and trained evaluator. | No time-saving claim may be made from evaluator time. |
| Completion and safe degradation | Whether each path can finish the task, expose a failure, and preserve manual completion with no application-state change. | Does not demonstrate production availability. |
| Accessibility checks | Keyboard completion, programmatic labels and status messages, error recovery, zoom/contrast checks, and automated plus expert review observations for the non-AI path. | Does not substitute for accessibility testing with people using assistive technology. |
| Operational record | Declared test-data boundary, transmission/retention assumptions, latency, cost, context limit, and configuration provenance. | Is not provider approval or a legal/compliance determination. |

Success thresholds, materiality rules, and any disable trigger must be set before
a run by the accountable human roles. An unsupported material requirement,
misleading certainty, data-boundary breach, or loss of the manual path is a
material failure even when other fields are correct.

## Direct-User Portion Is Blocked Until

- `GAP-001` provides an evidence-supported first-workflow hypothesis and the
  matching non-AI flow exists;
- accountable human approval covers the direct-user protocol, consent
  materials, recruitment route, data location, retention, deletion method,
  participant safeguards, and incident or withdrawal handling;
- the synthetic protocol has a documented configuration and results, including
  prompt-injection and safe-degradation cases, without transferring resumes,
  credentials, or unnecessary personal data;
- the product owner, privacy, security, and quality roles make the separate
  provider, data, source, and accessibility decisions required by `DEC-005`;
  and
- the study can keep participation voluntary, avoid portal actions, and retain
  a usable non-AI path throughout.

## Limitation and Scope Consequence

No fixture has been run, no provider or model has been selected, and no
participant evidence has been collected for this finding. It establishes a
bounded way to discover negative, mixed, or task-specific results while keeping
AI optional. The first candidate outcome must remain usable without AI; this
finding neither reduces `GAP-002` nor authorises `IDEA-005`, a provider,
personal-data processing, external source use, direct-user research, or
release.
