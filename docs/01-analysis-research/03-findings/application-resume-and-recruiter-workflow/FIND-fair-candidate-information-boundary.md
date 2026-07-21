---
id: FIND-CANDIDATE-DATA-001
status: complete
owner: application-workflows
last-reviewed: 2026-07-21
authority: finding
evidence_label: verified_public_fact
confidence: high
links:
  - ../../01-public-evidence/employers-recruiters-and-application-process/EVID-20260721-fair-recruitment-and-applicant-data.md
---

# Fair Candidate Information Is Job-Related and Stage-Specific

## Finding

TAFEP and PDPC guidance supports collecting and using applicant information for a defined, job-related purpose while generally deferring or omitting sensitive identity and protected-characteristic data at application stage. Employer examples show that qualifications, identity evidence, medical checks or background checks can become necessary later for a specific role or selection stage.

## MVP Implication

JobPilot's default candidate profile should be minimal and evidence-focused: contact details, candidate-confirmed experience, skills, education, preferences and artefact history. NRIC, birth date, religion, marital/family status, disability or health information, photographs, and identity-document copies should not be normal resume fields or inferred matching inputs. If a later workflow stores stage-specific sensitive material, it requires a separate `DEC-004` purpose, consent, retention, access and deletion decision.

## Limitation

This finding states the default boundary; it is not a legal determination that every sensitive field is prohibited in every regulated or operational role.
