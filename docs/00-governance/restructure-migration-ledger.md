---
id: GOV-RESTRUCTURE-LEDGER
status: active
owner: product-owner
last-reviewed: 2026-07-27
authority: record
human-approval-required: true
links:
  - ./status-taxonomy.md
  - ../../archive/2026-07-27-pre-restructure/README.md
  - ../README.md
---

# Repository Restructure Migration Ledger

This ledger records the archive-first migration performed on 2026-07-27. The
archive snapshot is the recovery reference for every pre-restructure path.

| Old path | New path | Artifact or boundary | Status | Authority treatment | Human approval needed |
|---|---|---|---|---|---|
| `AGENTS.md` | `AGENTS.md` and `archive/.../root-files/AGENTS.md` | Active governance | retained and archived | unchanged | No move approval; governance remains active |
| `jobpilot.html` | `prototypes/legacy-single-file/jobpilot.html` and `archive/.../root-files/jobpilot.html` | Legacy prototype evidence | rehoused | prototype evidence | No authority promotion |
| `docs/00-governance/idea-park.md` | `docs/02-ideation-scope/00-inbox/idea-park.md` | Raw idea capture | rehoused | idea | No; scope still requires human disposition |
| `docs/02-ideation-scope/ideas/README.md` | `docs/02-ideation-scope/02-ideas/README.md` | Idea index | rehoused | idea | No |
| `docs/02-ideation-scope/opportunity-map.md` | `docs/02-ideation-scope/01-opportunities/opportunity-map.md` | Opportunity map | rehoused | synthesis / recommendation | Yes before prioritisation |
| `docs/02-ideation-scope/mvp-scope.md` | `docs/02-ideation-scope/04-scope-draft/mvp-scope.md` | Scope draft | rehoused | decision input | Yes before binding scope |
| `docs/02-ideation-scope/story-map.md` | `docs/02-ideation-scope/04-scope-draft/story-map.md` | Scope story map | rehoused | decision input | Yes before binding scope |
| `docs/02-ideation-scope/success-measures.md` | `docs/02-ideation-scope/04-scope-draft/success-measures.md` | Success-measure draft | rehoused | decision input | Yes before binding measures |
| `docs/01-analysis-research/04-synthesis-and-decision-inputs/` | `docs/01-analysis-research/04-synthesis/` | Synthesis boundary | split by artifact type | unchanged per artifact | No move approval; linked decisions remain pending |
| `docs/01-analysis-research/04-synthesis-and-decision-inputs/dec-*.md` | `docs/01-analysis-research/04-synthesis/decision-inputs/` | Decision inputs | rehoused | decision-input | Yes for human disposition |
| `docs/01-analysis-research/04-synthesis-and-decision-inputs/evidence-gaps.md` | `docs/01-analysis-research/04-synthesis/gaps/evidence-gaps.md` | Evidence gaps | rehoused | synthesis / record | No; gaps remain open |
| `docs/01-analysis-research/04-synthesis-and-decision-inputs/portal-field-matrix.md` | `docs/01-analysis-research/04-synthesis/matrices/portal-field-matrix.md` | Field matrix | rehoused | synthesis | No |
| `docs/01-analysis-research/04-synthesis-and-decision-inputs/*report*.md` | `docs/01-analysis-research/04-synthesis/reports/` | Synthesis reports | rehoused | synthesis | No |
| `docs/`, `job-portals/`, `scripts/` | `archive/2026-07-27-pre-restructure/` | Complete snapshot | copied | historical evidence | No; archive is not active scope |

## Migration Rules

- The archive is the source of truth for the pre-restructure layout.
- The new paths are canonical for active navigation after links are updated.
- No artifact was marked `approved` or `accepted` by this migration.
- The old paths are not recreated as competing source copies; local links are
  updated to the new canonical paths.
- Any future deletion of archived material requires a separate explicit human
  instruction.
