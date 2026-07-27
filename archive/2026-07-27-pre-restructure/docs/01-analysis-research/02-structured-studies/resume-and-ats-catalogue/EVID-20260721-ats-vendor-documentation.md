---
id: EVID-20260721-ATS-VENDORS
status: complete
owner: application-workflows
last-reviewed: 2026-07-21
authority: evidence
source_url:
  - https://www.greenhouse.com/resources/glossary/what-is-an-applicant-tracking-system-ats
  - https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/configuring-resume-parsing
  - https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/working-with-resume-parsing
  - https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/candidate-profile-in-sap-successfactors
  - https://docs.oracle.com/en/cloud/saas/talent-management/faimh/integrating-third-party-services.html
  - https://www.tal.sg/tafep/resources/articles/2025/fair-hiring-first-ai-second
published_or_retrieved_date: 2026-07-21
method: official global vendor-documentation review
stakeholder_lens: ATS providers, recruiters, employers and job seekers
streams: ATS, resume parsing, application workflow
industries: cross-industry, non-Singapore vendor context
evidence_label: documented_practice
confidence: medium-high
limitations: Vendor capabilities are global and configurable; reviewed documentation does not identify which Singapore employers use which parser or settings.
links:
  - ./resume-and-ats-practice-catalogue.md
---

# ATS Vendor Documentation

Greenhouse describes an ATS as a configurable system that can receive applications from several sources and support recruiters and hiring managers through requisition, screening, interviews, communication, offers and reporting.

SAP SuccessFactors documentation says resume parsing must be configured and mapped to candidate-profile fields, can rely on a third-party parser, supports configured formats/languages, and is not always fully accurate. Its candidate-profile documentation separately lists accepted attachments and notes that protected PDFs can fail.

Oracle documents resume parsing as a configurable application-flow or partner-service capability that imports data into application fields. Its documentation encourages review of imported candidate data and shows that system administrators define flow and attachment behaviour.

## Research Conclusion

“ATS” is not a single observable algorithm. Resume parsing, storage, search, scoring, workflow stages, file acceptance and human review can differ by vendor, version, integration and employer configuration. Compatibility advice can therefore be conditional; a universal score, rejection rule, or pass guarantee is unsupported.
