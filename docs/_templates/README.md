# Documentation Templates

Copy a template into the stage that owns the work. Templates are starting points, not authority.

| Template | Use |
|---|---|
| `research-plan.md` | Plan research that will inform a decision. |
| `evidence-note.md` | Record a dated observation or source with confidence and limitations. |
| `source-viability-card.md` | Assess whether a public source is policy-compatible, attributable, fresh, and technically viable. |
| `stakeholder-profile.md` | Build a public-evidence stakeholder profile for a job seeker group, recruiter, employer, or career coach. |
| `job-source-api-review.md` | Review an API, feed, or partner source for legitimate Singapore job-posting access. |
| `listing-taxonomy-row.md` | Record one sampled job listing's fields, quality labels, and provenance. |
| `time-effort-claim.md` | Record a time, effort, or AI-assistance claim with method and limitations. |
| `finding.md` | Turn several evidence notes into a user-relevant finding. |
| `decision-input.md` | Prepare research-backed inputs for a scope or design decision. |
| `analysis-to-scope-task.md` | Define an ordered, traceable analysis task with explicit human approval and AI-agent limits. |
| `idea-card.md` | Describe a possible intervention without committing to it. |
| `scope-decision.md` | Record a Now/Next/Later/Never scope choice. |
| `journey-spec.md` | Specify a user goal, states, recovery, accessibility, and measures. |
| `screen-spec.md` | Specify a screen's content, interaction, and responsive behaviour. |
| `adr.md` | Record a significant technical decision and its reversal trigger. |
| `contract.md` | Specify a versioned API, event, data, or connector contract. |
| `vertical-slice.md` | Hand off a complete user outcome to delivery. |
| `acceptance-scenarios.md` | Express executable and manual acceptance examples. |
| `evaluation-report.md` | Record an experiment, beta, or release decision. |

Use this front matter in every active artefact:

```yaml
---
id: <CATEGORY-NNN or n/a>
status: draft # draft | in-review | approved | superseded | archived
owner: unassigned
last-reviewed: YYYY-MM-DD
authority: evidence # evidence | decision | specification | plan | record
links: []
---
```
