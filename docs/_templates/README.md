# Documentation Templates

Copy a template into the stage that owns the work. Templates are starting points, not authority.

| Template | Use |
|---|---|
| `research-plan.md` | Plan research that will inform a decision. |
| `evidence-note.md` | Record a dated observation or source with confidence and limitations. |
| `finding.md` | Turn several evidence notes into a user-relevant finding. |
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
