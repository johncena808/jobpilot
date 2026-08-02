---
id: IDEA-005
aliases:
  - CPT-005
status: gated
owner: product-owner
last-reviewed: 2026-08-02
authority: idea
human-approval-required: true
proposed-lane: gated
links:
  - ../01-opportunities/opportunity-map.md#opp-005
  - ../../01-analysis-research/05-analysis-to-scope/workpapers/concept-scorecard.md
  - ../../01-analysis-research/04-synthesis/decision-inputs/dec-005-ai-boundary.md
---

# IDEA-005 - AI-Driven Job Matcher and Detail Extractor

## Candidate Outcome

Use bounded AI for inspectable job-text extraction, candidate-profile help, and
workflow assistance while preserving user correction and a complete non-AI
baseline.

## Gate

Hold this idea as a gated experiment until the non-AI baseline, provider and
data decisions, prompt-injection controls, fairness evaluation, accessibility
evidence, and measurable net benefit are established.

## Design Prerequisite: Evaluated AI Boundary

Select a model and provider only after task-specific evaluation, not by a
general claim that one model is best. The design evaluation must compare the
candidate models and configurations on representative, source-permitted or
synthetic fixtures for:

1. Source-grounded extraction accuracy and evidence-span support.
2. Unsupported-claim, missing-field, and incorrect-normalisation rates.
3. Candidate correction effort and ability to understand the output.
4. Bias and fairness across contrasting role, sector, and candidate-evidence
   scenarios.
5. Prompt-injection, malicious source text, tool-output, and failure cases.
6. Latency, cost, availability, context limits, and the non-AI fallback.

The selected configuration must preserve the evaluation evidence, known
limitations, review trigger, and rollback or disable path. A provider or model
change requires the same evaluation before replacing the configuration.

## Context, Tool, and Prompt Safeguards

- Supply only the minimum task-relevant, attributable source and
  candidate-confirmed context. Keep source facts, candidate input, prior model
  output, tool output, and unknowns distinct.
- Use explicit context limits and selection rules; do not silently combine
  unrelated roles, candidate records, web results, or instructions into one
  model request.
- Give the model only an allow-listed set of read-only tools or data sources
  required for the task. Treat tool and retrieved-web content as untrusted
  input, not as instructions or authority.
- Do not give an AI model authority to apply, contact an employer, change
  application status, access credentials, or perform another external action.
- Use task-specific prompts and structured output contracts that require
  evidence spans, provenance states, `unknown` where support is absent, and
  explicit separation of source facts from suggestions.
- Require candidate review and correction before an AI suggestion is saved as
  candidate data or used in a comparison. Do not show a hiring, ATS, interview,
  eligibility, or safety prediction.
- When internal AI is unavailable, slow, or fails, show the failure clearly and
  keep the candidate on a usable non-AI workflow. The candidate may manually
  enter or correct fields, or choose the external-AI prompt route in
  `IDEA-010`; no fallback may change application state.

## Retention Reason

AI matching and extraction are recurring prototype and research ideas. Keeping
them visible prevents accidental promotion while preserving future learning.
