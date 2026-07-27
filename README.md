# JobPilot

JobPilot is organized as a governed lifecycle for turning research into a
human-disposed product direction and, later, a testable build.

## Start Here

1. Read [`AGENTS.md`](./AGENTS.md) for agent authority and safety rules.
2. Read [`docs/README.md`](./docs/README.md) for the lifecycle map.
3. Read [`docs/00-governance/README.md`](./docs/00-governance/README.md) for
   rules and decisions.
4. Read [`docs/01-analysis-research/05-analysis-to-scope/README.md`](./docs/01-analysis-research/05-analysis-to-scope/README.md)
   for the current analysis-to-scope workflow.
5. Read [`docs/02-ideation-scope/README.md`](./docs/02-ideation-scope/README.md)
   for opportunities, ideas, scope drafts, and the human handoff.

## Lifecycle

```text
01-analysis-research -> 02-ideation-scope -> 03-design -> 04-delivery
    -> 05-quality-operations -> 06-evaluation
```

`00-governance` applies throughout. `archive/2026-07-27-pre-restructure/`
contains the complete pre-restructure working tree and is historical evidence,
not active requirements.

## Active Repository Areas

- `docs/`: governed research, scope, design, delivery, quality, and evaluation
  records.
- `job-portals/`: research and evidence lab for source adapters. Runnable code
  is not automatically approved product routing.
- `prototypes/`: prototype evidence and experiments, including the legacy
  single-file prototype.
- `scripts/`: repository validation and research helpers.
- `apps/`, `services/`, and `packages/`: reserved implementation boundaries;
  they remain non-authoritative until human-disposed scope exists.
- `archive/`: dated snapshots of prior working layouts.

No folder move changes an artifact's authority. Decisions, scope, source use,
privacy, security, legal positions, and releases still require the human
approval described in `AGENTS.md`.
