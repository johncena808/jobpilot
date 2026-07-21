---
id: SYN-GAPS-001
status: draft
owner: unassigned
last-reviewed: 2026-07-21
authority: synthesis
links:
  - ../research-plan.md
  - ../00-research-operations/initial-research-gaps.md
---

# Evidence Gaps

Use this as the living gap register during research. Start with the known gaps, then add gaps discovered during collection and synthesis.

| Gap ID | Gap | Evidence area | Severity | Impact on decisions | Next action |
|---|---|---|---|---|---|
| GAP-001 | No interviews, surveys, or direct observation. | Methodology | High | Behavioural need and adoption claims remain hypotheses. | Keep direct-user claims out of MVP evidence. |
| GAP-002 | Public recruiter material may not reflect real screening practice. | Application workflow | Medium | Recruiter rules may be overgeneralised. | Require source context and limitation labels. |
| GAP-003 | ATS claims are often vendor-driven or generic. | Resume/ATS | High | Avoid "beat ATS" claims. | Separate vendor material from independent public evidence. |
| GAP-004 | Time-to-apply data may be non-Singapore or anecdotal. | Time/effort | Medium | Avoid time-saving success claims without better evidence. | Use claim ledger with country and method fields. |
| GAP-005 | Portal access may be technically possible but not policy-approved. | Source viability | High | Source cannot enter launch scope until approved. | Complete `SRC-` cards. |
| GAP-006 | Industry coverage may be uneven. | Industry coverage | Medium | Cross-industry claims may be weak. | Use coverage matrix and state gaps. |
| GAP-007 | Existing prototype behaviour may imply product scope. | Prototype evidence | Medium | Unvalidated UI ideas may be mistaken for requirements. | Treat prototype as inspiration only. |
| GAP-008 | Public job descriptions may omit actual expectations. | Matching/suitability | High | Suitability explanations may be incomplete. | Preserve `unknown` and source limits. |
| GAP-009 | A job-source API may be free for testing but not legitimate for production job discovery. | API/feed viability | High | Early implementation could depend on a source we cannot launch. | Separate free tier, partner approval, terms, live listing access, and production permission. |
| GAP-010 | Stakeholder profiles are based on public evidence, not direct stakeholder research. | Stakeholder profiling | High | Profiles may miss lived experience, informal practice, hidden recruiter criteria, and actual coaching judgement. | Label profiles as public-evidence profiles and record unknowns explicitly. |
| GAP-011 | Platform, AI, and governance stakeholders may publish vendor or policy material that does not prove real-world employer practice. | Platform/governance | Medium | Tool documentation can be mistaken for how every Singapore employer or recruiter behaves. | Treat provider claims as constraints or hypotheses unless independently supported. |
| GAP-012 | Singaporean citizen targeting may still be affected by broad or ambiguous eligibility language in public listings. | Eligibility and hiring access | High | Role fit can be distorted by unclear citizen/PR/work-pass/sponsorship/licensing language. | Record whether eligibility claims apply to Singapore citizens, PRs, work-pass holders, or unspecified candidates. |
| GAP-013 | Salary, seniority, title, contract type, and work arrangement may be missing or inconsistent across sources. | Listing comparability | High | Comparison and suitability explanations may become unreliable. | Track comparability limits and avoid inferring fit from absent or ambiguous fields. |
| GAP-014 | Skills demand may use incompatible vocabularies across labour-market data, portals, employers, credentials, and resumes. | Skills taxonomy | High | Matching and AI explanations can overstate alignment or miss transferable skills. | Build a skills-taxonomy translation note before using skills evidence for matching claims. |
| GAP-015 | Application channels may fragment across portal apply, employer ATS, agency recruiter, email, walk-in, public-sector portals, assessments, and messaging. | Application workflow | Medium | JobPilot may track only the entry point and miss downstream rework, status, or response expectations. | Map application channels separately from listing fields and record handoff unknowns. |
| GAP-016 | Upskilling, certification, and transition-programme claims may not prove hiring value. | Training and career support | Medium | JobPilot could over-recommend courses or credentials as if they improve outcomes. | Label training-provider claims and require independent support before using them in recommendations. |
| GAP-017 | Decision ownership and approval rules are underspecified. | Governance | High | Research gates may be hard to audit or approve consistently. | Add decision-gate checklists with owner, approver, review cadence, evidence links, limitations, and stop conditions. |
| GAP-018 | Evidence-to-decision traceability may be too loose. | Governance | High | Decisions could rely on broad synthesis without visible source, coverage, or limitation links. | Require each `DEC-` input to link evidence records, findings, coverage cells, gaps, and stop conditions. |
| GAP-019 | Desk-research limits may not be preserved as downstream validation gates. | Methodology | High | Hypotheses could enter scope as if they were validated user needs. | Mark claims requiring later direct validation before ideation, design, beta, or release. |
| GAP-020 | Source/API classifications need sharper launch labels. | Source viability | High | A source could be treated as approved when it is only research-only, partner-gated, or scraper-prohibited. | Use explicit source classifications before `DEC-002` approval. |
| GAP-021 | Safe MVP success measures are not yet defined. | MVP evaluation | Medium | The team may reach for outcome claims such as interview rate before validation supports them. | Use task completion, evidence quality, source freshness, review burden, comparison effort, error rate, and human-confirmed actions. |
| GAP-022 | AI provider policies and model behaviour may create data-use, cross-border processing, logging, prompt-injection, and verification risks. | AI/data safety | High | Resume and job data could be mishandled, or model output could be trusted without sufficient evidence. | Review AI provider policies, use synthetic tests first, evaluate prompt injection from job text, and require model-output verification. |
