---
id: GOV-AIAGENT-001
status: ready-for-governance-review
owner: governance-owner
last-reviewed: 2026-07-21
authority: decision
links:
  - ../../AGENTS.md
  - ./documentation-rules.md
  - ./evidence-policy.md
  - ./product-guardrails.md
  - ./source-policy.md
  - ../01-analysis-research/05-analysis-to-scope/README.md
---

# AI-Agent Governance

## Purpose

This policy governs AI-assisted research, analysis, documentation, review, design, implementation, and validation in JobPilot. It prevents an agent from turning its own output, another agent's opinion, or executable prototype behaviour into human-approved product authority.

The root [`AGENTS.md`](../../AGENTS.md) is the operational contract agents must follow. This document records the lifecycle and approval policy that contract enforces.

The user requested these agent controls to be applied, so the operational contract and validator are in force for repository agents. Formal acceptance of this decision document still requires a named human governance owner; its status therefore remains `ready-for-governance-review`.

## Permitted AI-agent work

AI agents may:

- collect and summarise permitted public or repository evidence;
- draft evidence notes, studies, findings, workpapers, options, concepts, specifications, tests, and recommendations;
- perform traceability, consistency, link, formatting, test, and policy checks;
- identify contradictions, gaps, risks, dependencies, stop conditions, and rejected options;
- conduct clearly labelled AI-agent reviews that supplement but do not replace required human review.

## Human-reserved authority

Only the accountable human owner, with every required named human approver, may:

- accept a product problem, target segment, MVP boundary, success threshold, source classification, personal-data model, AI boundary, design, pilot, or release;
- mark a decision or specification `approved`;
- update the decision register to an accepted state;
- accept legal, privacy, security, accessibility, quality, source, operational, or employment-agency risk;
- authorise real personal data, external provider processing, live source use, outbound linking, portal credentials, autonomous behaviour, or external state changes.

An AI agent, AI sub-agent, automated test, or model consensus is never a named human approver.

## Required authority labels

| Artefact | Agent may create or update | Maximum authority without human approval |
|---|---|---|
| Evidence or structured study | Yes | Dated observation with method, confidence, and limitations |
| Finding or synthesis | Yes | Evidence-backed interpretation |
| Analysis-to-scope workpaper | Yes | Draft analysis or recommendation |
| Idea or concept score | Yes | Comparable hypothesis |
| Decision input | Yes | `ready-for-governance-review` |
| Decision or MVP scope | Draft only | Proposed boundary; not approved |
| Design or architecture | Draft only | Proposed specification |
| Test or validation result | Yes | Evidence that the tested condition passed or failed |
| Source, AI, legal, privacy, security, pilot, or release approval | No | Human-reserved decision |

## Mandatory agent behaviour

Every AI-produced recommendation must:

1. Link to its evidence and distinguish fact from inference.
2. State evidence strength, population, date, method, and material limitations.
3. Carry unresolved assumptions and gaps into the next artefact.
4. Record options and rejection rationale instead of presenting one generated answer as inevitable.
5. Identify the accountable owner, required reviewers, dependencies, stop conditions, and validation method.
6. Preserve candidate control, provenance, unknown and degraded states, source permission, accessibility, privacy, security, and non-AI operation.
7. Stop at the applicable gate when approval or authority is missing.

## Analysis-to-scope status transitions

AI agents may move an `ATS` task through:

`planned -> in-progress -> ready-for-human-review`

They may also mark it `blocked` or `deferred` with a reason. Only a named human task owner may mark it `accepted` or approve the downstream scope decision. A task being complete means its deliverables and checks exist; it does not mean its recommendation is accepted.

## Review independence

An AI-agent review must name its review lens and list the evidence inspected. It must not claim stakeholder participation, legal advice, user validation, or independent approval. Multiple agent reviews may reduce omission risk but do not increase the underlying evidence level and do not satisfy a human governance gate.

## Enforcement and exceptions

The root agent contract requires the repository validation script before completion claims. The script checks the expected transition structure, mandatory task metadata, forbidden authority/status escalation, and local links. Exceptions require a recorded human decision identifying the owner, rationale, affected artefacts, expiry or review trigger, and accepted risk.
