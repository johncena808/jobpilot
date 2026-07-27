---
id: OPS-GAP-001
status: reviewed
owner: research-lead
last-reviewed: 2026-07-21
authority: research-operations
links:
  - ../research-plan.md
  - ../04-synthesis-and-decision-inputs/evidence-gaps.md
---

# Initial Research Gaps

These gaps are known before evidence collection starts. They should be tracked openly so desk research does not pretend to be direct validation.

| Gap ID | Gap | Why it matters | Handling |
|---|---|---|---|
| GAP-001 | No interviews, surveys, or direct observation. | Pain severity, willingness to use JobPilot, and actual behaviour cannot be proven. | Label behavioural conclusions as hypotheses unless supported by strong public evidence. |
| GAP-002 | Public recruiter material may not reflect real screening practice. | Recruiter advice can become overgeneralised. | Separate documented practice from hidden or inferred rules. |
| GAP-003 | ATS claims are often vendor-driven or generic. | Product may create false confidence around "beating ATS." | Treat ATS material as product/vendor evidence unless independently supported. |
| GAP-004 | Time-to-apply data may be non-Singapore or anecdotal. | Time-saving claims could become misleading. | Use a claim ledger and avoid product success claims without Singapore evidence. |
| GAP-005 | Portal access may be technically possible but not policy-approved. | Technical feasibility is not permission. | Require source viability cards before source approval. |
| GAP-006 | Industry coverage may be uneven. | Cross-industry conclusions may be weak. | Use the coverage matrix and state missing sectors. |
| GAP-007 | Existing prototype behaviour may imply product scope. | Prototype UX can smuggle in unvalidated requirements. | Treat prototype behaviour as evidence or inspiration only. |
| GAP-008 | Public job descriptions may omit actual expectations. | Matching and suitability explanations may be incomplete. | Preserve `unknown` and source limits in any derived explanation. |
| GAP-009 | A job-source API may be free for testing but not legitimate for production job discovery. | Early implementation could depend on a source we cannot launch. | Separate free tier, partner approval, terms, live listing access, and production permission. |
| GAP-010 | Stakeholder profiles are based on public evidence, not direct stakeholder research. | Profiles may miss lived experience, informal practice, hidden recruiter criteria, and actual coaching judgement. | Label profiles as public-evidence profiles and record unknowns explicitly. |
| GAP-011 | Platform, AI, and governance stakeholders may publish vendor or policy material that does not prove real-world employer practice. | Tool documentation can be mistaken for how every Singapore employer or recruiter behaves. | Treat provider claims as constraints or hypotheses unless independently supported. |
| GAP-012 | Singaporean citizen targeting may still be affected by broad or ambiguous eligibility language in public listings. | Role fit can be distorted by unclear citizen/PR/work-pass/sponsorship/licensing language. | Record whether each eligibility claim applies to Singapore citizens, PRs, work-pass holders, or unspecified candidates. |
| GAP-013 | Salary, seniority, title, contract type, and work arrangement may be missing or inconsistent across sources. | Comparison and suitability explanations may become unreliable. | Track comparability limits and avoid inferring fit from absent or ambiguous fields. |
| GAP-014 | Skills demand may use incompatible vocabularies across labour-market data, portals, employers, credentials, and resumes. | Matching and AI explanations can overstate alignment or miss transferable skills. | Build a skills-taxonomy translation note before using skills evidence for matching claims. |
| GAP-015 | Application channels may fragment across portal apply, employer ATS, agency recruiter, email, walk-in, public-sector portals, assessments, and messaging. | JobPilot may track only the entry point and miss downstream rework, status, or response expectations. | Map application channels separately from listing fields and record handoff unknowns. |
| GAP-016 | Upskilling, certification, and transition-programme claims may not prove hiring value. | JobPilot could over-recommend courses or credentials as if they improve outcomes. | Label training-provider claims and require independent support before using them in recommendations. |
| GAP-017 | Decision ownership and approval rules are underspecified. | Research gates may be hard to audit or approve consistently. | Add decision-gate checklists with owner, approver, review cadence, evidence links, limitations, and stop conditions. |
| GAP-018 | Evidence-to-decision traceability may be too loose. | Decisions could rely on broad synthesis without visible source, coverage, or limitation links. | Require each `DEC-` input to link evidence records, findings, coverage cells, gaps, and stop conditions. |
| GAP-019 | Desk-research limits may not be preserved as downstream validation gates. | Hypotheses could enter scope as if they were validated user needs. | Mark claims requiring later direct validation before ideation, design, beta, or release. |
| GAP-020 | Source/API classifications need sharper launch labels. | A source could be treated as approved when it is only research-only, partner-gated, or scraper-prohibited. | Use explicit classifications such as `approved_launch`, `research_only`, `partner_gated`, `market_analysis_only`, `scraper_prohibited`, `experimental`, `unavailable`, and `retired`. |
| GAP-021 | Safe MVP success measures are not yet defined. | The team may reach for outcome claims such as interview rate before validation supports them. | Prefer early measures such as task completion, evidence quality, source freshness, user review burden, comparison effort, error rate, and human-confirmed actions. |
| GAP-022 | AI provider policies and model behaviour may create data-use, cross-border processing, logging, prompt-injection, and verification risks. | Resume and job data could be mishandled, or model output could be trusted without sufficient evidence. | Review AI provider policies, use synthetic tests first, evaluate prompt injection from job text, and require model-output verification. |
