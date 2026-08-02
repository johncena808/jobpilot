---
id: PENDING-RESEARCH-GAP-002
status: planned
owner: product-research-owner
last-reviewed: 2026-08-02
authority: plan
human-approval-required: true
links:
  - ../evidence-gaps.md
  - ./README.md
  - ../../../03-findings/privacy-accessibility-and-operations/FIND-GAP-002-ai-net-benefit-readiness.md
  - ../../../../02-ideation-scope/01-opportunities/problem-to-idea-map.md
  - ../../../../02-ideation-scope/02-ideas/IDEA-005-ai-driven-job-matcher-and-detail-extractor.md
---

# GAP-002 - AI Net-Benefit Evaluation

## Research Question

For a selected candidate workflow, does bounded AI improve factual accuracy or
reduce total candidate effort enough to justify the required review, privacy,
and operational cost when compared with a usable non-AI baseline?

## Why This Is Needed

AI can make extraction, comparison, and drafting appear faster while creating
unsupported claims, hidden correction work, misunderstanding, privacy cost, or
failure risk. Existing research does not establish a Singapore-specific net
benefit, candidate trust, fairness, or outcome value. Fluency, model benchmark
scores, or a successful demonstration do not prove that JobPilot helps a
candidate complete a real task better than manual capture and review.

## Dependency and Scope

Begin only after `GAP-001` produces an evidence-supported first-workflow
hypothesis and a corresponding non-AI task flow. Evaluate one bounded task at
a time, such as job-detail capture from supplied text. Do not test generic
"AI assistance," hiring likelihood, applicant ranking, interview outcomes,
or an autonomous portal workflow.

The initial evaluation uses source-permitted, de-identified, or synthetic
fixtures. It does not require a participant resume, job-portal credential,
external application action, employer contact, or live automated retrieval.

## Proposed Method

1. Specify the candidate task, success criteria, and complete non-AI baseline
   before selecting or tuning a model.
2. Build a versioned fixture set with known source evidence, intentionally
   missing details, ambiguous wording, conflicting terminology, and at least
   two contrasting role or sector contexts.
3. Run the non-AI and AI-assisted versions against the same task and fixtures.
   Preserve the model, prompt, context, tool configuration, fixture version,
   and output for each result.
4. Measure source-grounded field accuracy, unsupported claims, incorrect
   normalisation, unknown handling, task completion, total time, correction
   count, correction time, and candidate comprehension where an approved
   usability study is later conducted.
5. Test adverse cases including prompt injection in job text, incomplete or
   malformed input, unavailable or slow AI, context limits, and tool failure.
   Confirm that the manual flow remains available and no failure changes an
   application status.
6. Compare privacy and operational implications: minimum data sent, provider
   processing boundary, retention/logging assumptions, latency, cost, and
   availability. Treat provider terms as a separate decision input, not proof
   of candidate benefit.

## Minimum Evidence To Capture

- Task definition, non-AI baseline, fixture provenance, and expected answers.
- Model/provider/version, prompt, context selection, tool configuration, and
  date of each evaluation run.
- Field-level evidence support, error class, unknown handling, and correction
  required.
- Task completion, elapsed time, review time, correction count, and failure
  results for both paths.
- Contrasting-sector results, accessibility observations, and fairness limits.
- Data boundary, provider-processing assumptions, cost, latency, and
  availability observations.
- Limitations, contradictory results, and any condition under which the AI
  path should be disabled or withheld.

## Analysis Plan

1. Compare AI and non-AI results by task and fixture, not by an aggregate
   marketing-style score.
2. Separate extraction accuracy from the candidate's total effort to review,
   understand, and correct output.
3. Treat an unsupported claim, hidden mandatory requirement, or misleading
   certainty as a material quality failure even if other fields are correct.
4. Identify task and context boundaries where AI helps, does not help, or
   causes unacceptable risk.
5. Produce a dated evaluation summary that distinguishes observed results,
   interpretation, recommendation, and remaining uncertainty.

## Completion Criteria

- The selected task and non-AI baseline are documented before AI comparison.
- The fixture corpus and expected evidence are versioned and reproducible.
- Results include factual support, correction burden, total task effort, task
  completion, failure resilience, and stated privacy assumptions.
- Findings report negative, mixed, and context-specific results as well as any
  improvement.
- A decision input states whether AI remains gated, is suitable only for a
  bounded optional task, requires redesign, or should not proceed.

## Stop Conditions

- Do not involve participants until the accountable human approves the
  protocol, consent approach, recruitment route, and data handling.
- Stop if evaluation requires unnecessary personal data, resumes, credentials,
  live portal access, unapproved source use, or automatic external actions.
- Do not claim time savings, fairness, trust, hiring value, or general AI
  effectiveness from synthetic evaluation alone.
- Do not enable a model or provider merely because it performs well in one
  fixture set; require the separate provider, data, and governance decisions.

## Decision Impact

This task can support a later decision about whether an optional, bounded
internal AI path has sufficient demonstrated value for a selected workflow.
It cannot approve a provider, personal-data transfer, source access, model
configuration, production feature, autonomous action, or release.

## Current Execution Disposition

`FIND-GAP-002` establishes the required baseline, synthetic fixture protocol,
measures, and direct-user stop conditions. No fixture has been run, no model or
provider has been selected, and no participant evidence has been collected.
The gap therefore remains open until the recorded evaluation is executed after
an evidence-supported first workflow is selected.
