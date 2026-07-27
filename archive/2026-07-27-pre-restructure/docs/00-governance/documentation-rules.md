---
status: draft
owner: unassigned
last-reviewed: 2026-07-20
authority: decision
links: []
---

# Documentation Rules

1. Every active document has status, owner, review date, authority, and links.
2. `evidence` documents describe what was observed; only a `decision` document approves direction.
3. Approved specifications supersede earlier drafts only when they link to the decision that authorised them.
4. Use IDs where traceability matters: `EVID`, `FIND`, `ATS`, `IDEA`, `DEC`, `JRN`, `SCR`, `ADR`, `INT`, `SLICE`, `TEST`, and `EVAL`.
5. Archive superseded material under `99-archive`; never leave it appearing current.
6. Do not store sensitive personal or operational data in Git.
7. AI-generated or AI-reviewed material cannot approve itself, satisfy a named-human approval, waive a stop condition, or increase the authority of its evidence.
8. Analysis-to-scope work remains a plan or recommendation until a linked decision is explicitly approved and recorded by its accountable human owner.
