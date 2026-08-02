---
id: SECTOR-AVIATION-ENGINEERING-OPERATIONS
status: draft
owner: product-research-owner
last-reviewed: 2026-08-02
authority: synthesis
human-approval-required: true
links:
  - ../../gaps/pending-research/GAP-004-sector-profile-template.md
  - ../../gaps/pending-research/GAP-004-sector-profile-library-and-terminology-research.md
  - ../singapore-industry-comparison.md
---

# Sector Profile - Aviation, Engineering, and Operations

## Profile Identity

| Field | Record |
| --- | --- |
| Profile ID and name | `SECTOR-AVIATION-ENGINEERING-OPERATIONS` - Aviation, Engineering, and Operations |
| Scope boundary | Includes Singapore air-transport/airport operations, ground handling, aircraft maintenance, maintenance-repair-overhaul (MRO), aerospace engineering, and their stated regulatory language. Excludes pilot licensing, aviation-security clearance, immigration, medical/fitness, restricted-area access, design/maintenance authorisation, and employer-specific interpretation. |
| Related clusters and overlaps | The initial six-cluster transport, logistics, manufacturing, and built-environment cluster. Aviation food/retail/customer roles overlap culinary/hospitality/customer operations; aviation security overlaps public-sector/community-facing/regulated roles; engineering concepts overlap manufacturing and built-environment profiles. |
| Evidence coverage | Singapore desk research, accessed 2026-08-02. Primary sources: CAAS, WSG, EnterpriseSG, and SkillsFuture. Sources describe sector role families and specific CAAS licensing/approval material; they do not establish conditions for every aviation employer, airport role, engineering role, or worksite. |
| Status and reviewer | `draft`; requires accountable product-research-owner review and qualified aviation/engineering/regulatory review before any `design-ready` classification. |

## Role Ecosystem

**Sourced fact.** WSG's aviation Jobs Transformation Map describes six main sub-sectors: local airlines, ground handling, aircraft maintenance, aviation security, airport operations/services, and other OneAviation sub-sectors. Its 2025 material identifies 31 operational job functions, including baggage/cargo handling, licensed aircraft engineers, aviation security officers, and in-flight-catering chefs. CAAS describes coordinated MRO, design, and production organisations as part of continuing airworthiness for Singapore-registered aircraft. [WSG Aviation JTM](https://www.wsg.gov.sg/home/employers-industry-partners/jobs-transformation-maps/jobs-transformation-map-aviation-industry), [WSG aviation workforce release](https://www.wsg.gov.sg/home/media-room/media-releases-speeches/aviation-sector-to-grow-and-create-new-jobs-for-singaporeans), [CAAS aircraft maintenance/design/production](https://www.caas.gov.sg/industry/aircraft-maintenance-design-and-production/)

**Hypothesis for design validation.** Aviation titles may conceal sharply different contexts: aircraft maintenance, baggage/cargo operations, passenger/airport operations, engineering, and security use overlapping `operations` and `engineering` language. JobPilot should maintain the advertised sub-sector, task, equipment/system, location/site, and regulatory term as separate facts rather than assigning one sector label or inferring authority to perform work.

## Terminology and Evidence Map

| Term or phrase | Sector meaning and context | Source and evidence label | Possible cross-sector ambiguity | Candidate evidence type | Design implication |
| --- | --- | --- | --- | --- | --- |
| `ground handling` | WSG lists ground handling among aviation sub-sectors; its aviation material names baggage and cargo handling as operational job functions. | **Sourced fact** - [WSG Aviation JTM](https://www.wsg.gov.sg/home/employers-industry-partners/jobs-transformation-maps/jobs-transformation-map-aviation-industry), [WSG workforce release](https://www.wsg.gov.sg/home/media-room/media-releases-speeches/aviation-sector-to-grow-and-create-new-jobs-for-singaporeans) | `Handling` can mean customer calls, logistics, materials, or incident handling in other sectors. | Candidate-authored task/setting description and self-described equipment/system exposure; no airport-access records. | Keep sub-sector and stated activity separate; do not infer airside access, clearance, equipment authorisation, or physical capability. |
| `MRO` (maintenance, repair and overhaul) | CAAS uses maintenance, repair and overhaul for organisations that perform maintenance under applicable regulatory requirements and approved data. | **Sourced fact** - [CAAS MRO page](https://www.caas.gov.sg/industry/aircraft-maintenance-design-and-production/) | `Maintenance` may be facilities, IT, manufacturing, vehicle, or aircraft work. | Candidate-declared work setting, process/tool exposure, training title, and de-identified project record. | Require a source/context field; never equate a maintenance title with aircraft-maintenance privileges. |
| `AML` and `SAR-66` | CAAS describes the Aircraft Maintenance (Personnel) Licence (AML) and Singapore Airworthiness Requirements Part 66 (SAR-66) as the applicable licensing framework for aircraft maintenance personnel. | **Sourced fact** - [CAAS aircraft-maintenance personnel](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | `Licence` can be a driver, software, professional, or other credential; `Part 66` is not meaningful without jurisdiction/context. | Candidate-declared AML category/type-rating/status only, with no licence number, document, or verification. | Preserve exact regulator term and listing wording; show `candidate-declared, not verified`, never a compliance or eligibility result. |
| `SAR-145 AMO` and certification authorisation | CAAS states that an appropriate AML alone does not permit maintenance certification; the person also needs a SAR-145 certification authorisation. | **Sourced fact** - [CAAS aircraft-maintenance personnel](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | `Authorisation` may mean employer permission, access clearance, or regulatory approval in other domains. | Candidate may state relevant authorised experience in free text; do not collect employer authorisation records. | Do not infer certification authority from AML, job title, employer, type-rating claim, or years of experience. |
| `aircraft type rating` | CAAS describes adding aircraft type ratings to an AML and notes that limitations may be imposed. | **Sourced fact** - [CAAS aircraft-maintenance personnel](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | `Type` may describe vehicle/equipment familiarity in non-aviation roles, not a regulator-endorsed rating. | Candidate-declared aircraft/system familiarity and claimed rating label without documents or identifiers. | Keep aircraft/system source text literal; do not decide rating adequacy, limitation status, or transferability. |
| `airport operations`, `ramp`, `baggage`, `cargo`, `in-flight catering` | WSG identifies airport operations/services and uses these work-function terms in its aviation material. | **Sourced fact** - [WSG Aviation JTM](https://www.wsg.gov.sg/home/employers-industry-partners/jobs-transformation-maps/jobs-transformation-map-aviation-industry), [WSG workforce release](https://www.wsg.gov.sg/home/media-room/media-releases-speeches/aviation-sector-to-grow-and-create-new-jobs-for-singaporeans) | `Cargo` and `operations` can be aviation, warehouse, seaport, retail, or manufacturing work; catering also overlaps culinary. | Candidate-entered task, site/shift preference, and claimed operational exposure, excluding employer access/incident data. | Capture the stated function and site only when supplied; retain overlap with culinary/customer and logistics profiles. |

## Source-Stated Job Constraints

| Constraint or field | Why it may matter in this profile | Example source wording | Capture rule | If absent or ambiguous |
| --- | --- | --- | --- | --- |
| Aircraft-maintenance licence | CAAS's condition is explicitly about specific maintenance/certification activities on Singapore-registered aircraft; it is not a universal aviation or engineering job requirement. | CAAS: an AML is required to perform/supervise maintenance or certify maintenance work on a Singapore-registered aircraft of a particular type. **Sourced fact** - [CAAS personnel licensing](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | Preserve exact job/source wording and regulator reference. A candidate declaration is unverified and contains no licence number or document. | `Not stated`; never infer from `engineer`, `technician`, `MRO`, or prior employer. |
| Type rating and certification authorisation | CAAS distinguishes the AML, applicable type rating, and SAR-145 AMO authorisation for maintenance certification. | CAAS: before issuing a maintenance certification, a valid AML with appropriate type rating and SAR-145 authorisation are required. **Sourced fact** - [CAAS personnel licensing](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | Split into literal source fields rather than a combined `licensed` flag. | `Not assessed`; only a qualified authority can interpret requirements or status. |
| AML application conditions | CAAS says an AML applicant/converter must be at least 21 and working for, or preparing to commence employment with, a SAR-145 approved maintenance organisation. This is a CAAS licence-application condition, not a JobPilot hiring/eligibility rule. | CAAS: applicant must be "at least 21 years old" and linked to a SAR-145 approved maintenance organisation. **Sourced fact** - [CAAS personnel licensing](https://www.caas.gov.sg/personnel-licensing/aircraft-maintenance-personnel/) | Never collect date of birth or decide eligibility. If a source names a regulatory condition, preserve its literal wording only. | `Requires qualified review`; do not calculate or infer age, employment status, or licence eligibility. |
| Airport/site/access, shift, travel, safety, physical, security, medical, or clearance terms | The consulted role-family sources do not demonstrate universal vacancy-level wording or interpretation for these fields. | **Hypothesis to test** - the consulted sources do not provide a representative sample of these conditions. | Capture only explicit job-source language, dated and attributable. | `Not stated`; do not infer from aviation/airport/operations title or work location. |

## Candidate Evidence and Matching Boundary

Candidate-controlled evidence may include typed work history, self-described sub-sector/task/system/equipment exposure, training titles/dates, de-identified project/process examples, and an unverified claim of a named licence/rating. JobPilot must not collect or retain licence images/numbers, maintenance certificates, employer authorisations, airport pass/access data, security-clearance material, medical/fitness information, controlled technical data, incident reports, or employer systems credentials.

**Hypothesis for design validation.** A useful comparison will keep an advertised `AML`, `SAR-66`, `SAR-145`, aircraft type, or ground-handling term visible beside relevant candidate-entered text, with the status `not verified`. It must not infer licence validity, rating scope, certification authority, site access, clearance, safety capability, physical ability, legal eligibility, suitability, or hiring likelihood.

## Design Implications

| Workflow area | Shared core | Profile-specific extension | Candidate control and fallback |
| --- | --- | --- | --- |
| Profile capture | Work history, training, self-described skills, preferences, and manual notes. | Optional unverified claimed regulator/credential term, sub-sector, task/equipment/system free text, and site/shift preference. | Manual input only; omit fields; no credential proof, external check, or system connection. |
| Job capture | Title, employer, location, schedule, skills, qualifications, employment type, and source URL. | Literal aviation sub-sector, regulatory term, aircraft/system/type, stated authorisation, and stated site/access/schedule fields. | Source-attributed `not stated`; no normalisation to a clearance or capability result. |
| Matching explanation | Evidence-side comparison that remains editable and reviewable. | Explain `maintenance` versus MRO/aircraft context, and distinguish AML/type rating/SAR-145 terms. | No score or determination for licensing, authorisation, suitability, or hire outcome. |
| Preferences and planning | Candidate-controlled role saves, notes, and reminders. | Candidate can choose to highlight source-stated location, schedule, travel, or regulatory terms. | Candidate decides; JobPilot takes no application, licence, access, security, or employer action. |
| Accessibility | Accessible manual form and non-AI fallback. | Never solicit health, fitness, security, nationality, clearance, or accommodation details. | Leave fields blank; show source facts without turning them into a disclosure request. |

## Evidence Limits and Review

- **Desk-research limit.** CAAS rules are authoritative for the specified regulated activities, but these sources do not demonstrate every employer's assessment flow, access rules, roster, safety process, site condition, selection criterion, or job-title usage.
- **Cross-sector ambiguity.** `Engineer`, `technician`, `maintenance`, `operations`, `cargo`, `crew`, `safety`, and `authorisation` require a source and task context. No transferable licence, clearance, or competency equivalence follows from the word alone.
- **Refresh triggers.** Refresh before design freeze; when CAAS updates AML/SAR-66/SAR-145 information; when WSG/EnterpriseSG/SkillsFuture updates aviation role material; when a proposal would interpret a licence, authorisation, access, security, medical, or safety condition; and before any sector-specific release decision.
- **Required review.** An accountable product-research owner and qualified aviation engineering/operations/regulatory reviewers must confirm any domain interpretation. This draft remains research evidence and does not approve a feature, data collection, provider, or release.
