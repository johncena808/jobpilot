---
id: PORTAL-EVIDENCE-LAB
status: active
owner: source-research-owner
last-reviewed: 2026-07-27
authority: evidence
human-approval-required: true
links:
  - ../docs/00-governance/source-policy.md
  - ../docs/01-analysis-research/04-synthesis/decision-inputs/dec-002-source-policy.md
  - ./shared/adapter-manifest-template.yaml
---

# Job Portal Evidence Lab

This directory contains repository adapters, fixtures, reports, tests, and
verification notes used as technical and source research evidence.

Every source folder has a `manifest.yaml` describing its current evidence-only
boundary. Runnable code does not make a source approved, product-routable, or
permitted for autonomous use. No adapter may submit applications, message
recruiters, infer `Applied`, or use credentials without separately approved
scope and deliberate user control.

- `shared/` contains common adapter contracts and the manifest template.
- `run_job_portal_bundles.py` is a research runner; its dry-run and report
  behaviour must not be read as launch readiness.
- Each source folder owns its `status.md`, code, fixtures, tests, and
  `performance_report.json` when present.
