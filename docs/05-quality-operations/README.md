# 05 — Quality and Operations

Independently prove that a delivered slice is correct, accessible, safe, observable, and releasable. This stage links to executable tests and CI configuration; it does not duplicate them.

**Exit gate:** release evidence includes actual commit/version, automated results, manual/accessibility checks, known risks, monitoring, degradation/rollback route, and approval.

Start new artefacts with the acceptance and evaluation templates. Keep pipeline definitions under `.github/workflows/` (or their actual runtime location), not here.
