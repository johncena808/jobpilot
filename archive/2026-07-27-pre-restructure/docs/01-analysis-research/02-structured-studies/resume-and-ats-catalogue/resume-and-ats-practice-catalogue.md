---
id: STUDY-RESUME-ATS-001
status: complete
owner: application-workflows
last-reviewed: 2026-07-21
authority: structured-study
links:
  - ../../01-public-evidence/careers-skills-and-resumes/EVID-20260721-singapore-resume-interview-guidance.md
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-fair-recruitment-and-applicant-data.md
  - ./EVID-20260721-ats-vendor-documentation.md
  - ../../03-findings/application-resume-and-recruiter-workflow/FIND-resume-and-ats-boundary.md
---

# Resume and ATS Practice Catalogue

## Evidence-Backed Resume Practices

| Practice | Source basis | Evidence label | Status for JobPilot | Boundary |
|---|---|---|---|---|
| Tailor relevant skills and experience to the role | SkillsFuture and WSG guidance | `documented_practice` | Support as a comparison and suggestion workflow. | No guaranteed interview effect. |
| Translate genuine evidence into role-relevant wording | SkillsFuture/WSG guidance | `documented_practice` | Surface matched and missing concepts with provenance. | Never invent a skill or duty. |
| Use concise, readable, consistent language and layout | SkillsFuture guidance | `documented_practice` | Run clarity and consistency checks. | Preferences and accessible formats vary. |
| Quantify achievements where the candidate has evidence | SkillsFuture/WSG guidance | `documented_practice` | Prompt for evidence and unit/context. | Never generate unsupported numbers. |
| Proofread and keep the resume current | SkillsFuture guidance | `documented_practice` | Offer candidate-controlled checks and version history. | Candidate approves every change. |
| Avoid exaggeration and vague unsupported claims | SkillsFuture guidance | `documented_practice` | Flag possible unsupported wording. | The tool cannot determine truth without candidate evidence. |
| Minimise irrelevant personal details | SkillsFuture, TAFEP and PDPC | `cross_source_pattern` | Exclude protected/sensitive fields from the default resume profile. | Role-specific lawful requirements can occur later. |
| Avoid keyword overuse and awkward repetition | SkillsFuture guidance | `documented_practice` | Detect repetition; show context rather than a pass score. | Matching terminology is not proof of suitability. |

## ATS and Parsing Facts

| Claim | Evidence | Classification | Product treatment |
|---|---|---|---|
| ATS products can store applications and support stages, communications, offers and reporting. | Greenhouse vendor documentation. | `documented_practice`, global vendor | Model ATS as a configurable workflow system, not one algorithm. |
| Resume parsing can populate candidate-profile fields. | SAP and Oracle product documentation. | `documented_practice`, global vendor context | If JobPilot ever parses a resume, show extracted fields for correction. |
| Parsing is configurable and may use a third-party parser. | SAP configuration documentation; Oracle partner-service documentation. | `documented_practice`, global vendor context | Do not claim behaviour for an unknown employer system. |
| Parsing is not always fully accurate. | SAP explicitly documents this limitation. | `documented_practice`, global vendor context | Require human verification and retain source text. |
| Accepted file types and flow behaviour vary by product and employer configuration. | SAP and Oracle documentation. | `cross_source_pattern`, global vendor context | Read the destination instructions; do not recommend one universal file type. |

## Common ATS Claims That Remain Unproven

| Claim | Research result | Scope consequence |
|---|---|---|
| “A universal ATS score predicts whether the resume passes.” | No official Singapore employer or ATS source reviewed supports a universal score. | Do not build or market a pass score. |
| “Every ATS automatically rejects tables, columns, graphics or a PDF.” | Public guidance sometimes discourages complex layout for readability, but vendor configurations and file support vary. | Offer compatibility warnings, not rejection claims. |
| “A certain keyword density guarantees selection.” | No reviewed source establishes a threshold; TAFEP emphasises job-related merit and consistent criteria. | Show evidence alignment without keyword stuffing. |
| “The ATS makes the final hiring decision.” | ATS and AI can support screening and pipeline work, but public Singapore fair-hiring guidance keeps employers accountable for job-related decisions. | Never describe automation as the final authority. |
| “A recruiter reads every resume for a fixed number of seconds.” | No primary Singapore evidence found. | Do not use the claim in requirements or UX copy. |
| “One resume format is acceptable in every industry and seniority.” | Singapore public guidance and employer flows vary; portfolios, licences, checks and assessments are role-specific. | Support base profiles and purpose-specific variants. |

## Candidate-Safe Resume Workflow

1. Preserve a candidate-confirmed career evidence base.
2. Parse the role into explicit must-have, preferred, responsibility and context fields.
3. Show candidate evidence that supports each requirement and label unknowns.
4. Suggest wording or ordering changes with a source link back to the candidate's evidence.
5. Run truthfulness, personal-data, clarity, repetition and destination-file checks.
6. Show a diff and require deliberate approval before export.
7. Keep the submitted version and destination instructions attached to the application record.

This workflow is evidence-compatible. Automated rewriting, fabricated metrics, hidden keyword insertion, and “guaranteed ATS pass” claims are not.
