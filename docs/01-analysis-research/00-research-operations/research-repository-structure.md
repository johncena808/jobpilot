---
id: OPS-STRUCT-001
status: active
owner: research-lead
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ./evidence-coding-guide.md
---

# Research Repository Structure

Use collection-method folders for evidence and domain folders for findings. Do not copy one source into multiple directories; use metadata tags for industry, stakeholder lens, stream, and evidence label.

```text
docs/01-analysis-research/
├─ 00-research-operations/
├─ 01-public-evidence/
│  ├─ market-and-industry/
│  ├─ careers-skills-and-resumes/
│  ├─ job-portals-and-listings/
│  ├─ employers-recruiters-and-application-process/
│  ├─ interview-processes/
│  ├─ ai-and-job-seeking/
│  └─ privacy-policy-accessibility-and-standards/
├─ 02-structured-studies/
│  ├─ source-viability-cards/
│  ├─ stakeholder-profiles/
│  ├─ job-source-api-and-feed-review/
│  ├─ listing-taxonomy/
│  ├─ application-and-interview-maps/
│  ├─ resume-and-ats-catalogue/
│  ├─ time-and-effort-claim-ledger/
│  └─ data-provenance-quality-and-safety/
├─ 03-findings/
│  ├─ market-and-industry/
│  ├─ portal-and-listing-structure/
│  ├─ application-resume-and-recruiter-workflow/
│  ├─ interview-processes/
│  ├─ ai-time-effort-and-trust/
│  └─ privacy-accessibility-and-operations/
└─ 04-synthesis-and-decision-inputs/
```

## Folder Responsibilities

| Folder | Purpose |
|---|---|
| `00-research-operations/` | Research questions, source register, coverage matrix, logs, coding guide, structure, and limitations. |
| `01-public-evidence/` | Source-level public evidence notes. Store each source once. |
| `02-structured-studies/` | Comparable research products such as stakeholder profiles, listing matrices, source cards, catalogues, and ledgers. |
| `03-findings/` | Evidence-backed findings by domain. Findings cite evidence and limitations. |
| `04-synthesis-and-decision-inputs/` | Cross-domain synthesis, evidence gaps, and decision inputs for scope. |

## Stakeholder Handling

Do not create primary folders named only after stakeholders such as `job-seekers/`, `recruiters/`, or `employers/`. This phase does not interact with stakeholders directly. Record stakeholder groups as metadata lenses on evidence notes and findings.
