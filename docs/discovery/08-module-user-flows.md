# JobPilot Module User Flows

## Purpose

This document combines:

- the visible user flow implied by `jobpilot.html`;
- the decision gates and learning loops in the canonical Job-Hunt workflows; and
- the locked four-module product shape in `07-functional-module-map.md`.

It describes functional journeys and actor responsibilities only. It does not choose implementation, provider, storage, or automation details.

## Assessment Rule

The prototype is a useful wireframe, not the final product contract. It visibly aims for this spine:

```text
profile -> search -> ranked cards -> per-job help -> track -> diagnose / adjust target
```

The workflows add the missing discipline:

```text
complete evidence -> assessment -> candidate decision -> application work -> external submission confirmation -> interview rounds -> debrief -> improved next search
```

The combined target adopts the prototype's fast, guided interaction while preserving the workflows' human decision gates and evidence boundaries.

## Source Labels

| Label | Meaning |
|---|---|
| **Prototype-observed** | Directly visible in the HTML or its JavaScript flow |
| **Workflow-borrowed** | Functional behavior taken from the Job-Hunt workflows |
| **Combined target** | Proposed JobPilot flow that reconciles both sources |

## Actor Registry

| Actor | Role in a flow | Decision authority |
|---|---|---|
| **Candidate** | Owns profile, criteria, decisions, submission confirmation, application updates, and interview reflection | Final authority for pursue, save, pass, approve, submit, and record outcomes |
| **JobPilot Workspace** | Guides the flow, presents records, checks gates, retains history, and makes handoffs visible | Never makes a pursue, submit, or claim-approval decision for the candidate |
| **JobPilot Assistance** | Produces clearly labeled suggestions, comparisons, research summaries, and preparation drafts | May recommend; cannot decide or present unsupported claims as candidate fact |
| **Job Source / Portal** | Publishes listings, job details, availability signals, and external application destination | Supplies opportunity information only |
| **Hiring Company** | Owns the role, application destination, role status, and eventual hiring outcome | Supplies employer-side facts and decisions |
| **Recruiter / Interviewer** | Confirms interview details, process information, feedback, and next-round signals when available | Supplies interview-side information; does not own the candidate's preparation plan |
| **Research Sources** | Supply company, market, compensation, or culture information | Supply evidence with variable confidence; never decide candidate action |

## Decision Ownership

The candidate is the only actor who can:

- choose **Pursue**, **Save/Watch**, **Pass**, or **Research More**;
- approve or discard an application artifact;
- confirm an external application was submitted;
- record or correct application and interview outcomes; and
- accept or reject a proposed change to their profile or search criteria.

## State Dimensions That Must Not Be Collapsed

| Dimension | Possible states | Why it stays separate |
|---|---|---|
| Job availability | Open, closed, expired, stale, unknown | A good-fit role can still be unavailable |
| Shortlist disposition | Eligible, watch/revisit, excluded, duplicate, incomplete | Search qualification is not a fit assessment |
| Assessment outcome | Strong Match, Consider, Needs More Evidence, Filtered Out, Already in Pipeline | A recommendation is not the candidate's decision |
| Candidate decision | Pursue, Save/Watch, Pass, Research More | The candidate retains control after assessment |
| Application lifecycle | Pursuing, Preparing, Ready to Submit, Applied, Interviewing, Offer, Rejected, Withdrawn, No Response | Application status records what the candidate and employer actually did |
| Artifact approval | Draft, reviewed, approved, discarded | A good resume draft does not mean an application was submitted |
| Interview round progress | Intake, planned, preparing, completed, debriefed | A later round should learn from the earlier round without overwriting it |

## Combined Cross-Module Flow

```mermaid
flowchart LR
  C["Candidate profile and approved criteria"] --> S["Search and shortlist"]
  S --> A["Opportunity Assessment"]
  A -->|"Pursue"| P["Applications and Interviews"]
  A -->|"Save / Watch"| S
  A -->|"Pass"| S
  A -->|"Research More"| A
  P -->|"Outcome feedback"| S
```

## Flow Catalog

| ID | Module | Flow |
|---|---|---|
| `UF-00` | Cross-module | Enable assisted features and understand their use |
| `UF-01` | Candidate | Create or update a truthful candidate profile and resume |
| `UF-02` | Candidate | Approve active search criteria |
| `UF-03` | Search | Discover complete, current job opportunities |
| `UF-04` | Search | Qualify, deduplicate, and maintain the shortlist |
| `UF-05` | Search | Refine search and learn from outcomes |
| `UF-06` | Opportunity Assessment | Produce an evidence-backed initial assessment |
| `UF-07` | Opportunity Assessment | Research the company and role context |
| `UF-08` | Opportunity Assessment | Make an explicit pursue, watch, pass, or research-more decision |
| `UF-09` | Applications and Interviews | Create an application workspace and positioning strategy |
| `UF-10` | Applications and Interviews | Prepare and approve application artifacts |
| `UF-11` | Applications and Interviews | Submit externally and maintain the application lifecycle |
| `UF-12` | Applications and Interviews | Intake a confirmed interview round and approve a plan |
| `UF-13` | Applications and Interviews | Execute, adapt, and rehearse interview preparation |
| `UF-14` | Applications and Interviews | Debrief a round and carry learning forward |

---

## Cross-Module Flow

### UF-00 — Enable Assisted Features and Understand Their Use

**Basis:** Prototype-observed, then strengthened as a combined target.

**Candidate goal:** Understand when JobPilot will use assisted analysis or research before relying on it.

**Trigger:** Candidate opens JobPilot or tries an assisted action for the first time.

| Actor | Actions |
|---|---|
| Candidate | Reviews the explanation, chooses whether to enable assisted features, and can change that choice later. |
| JobPilot Workspace | Explains what the assisted feature does, what candidate/job information it uses, and whether the result is a suggestion or externally sourced fact. Shows clear enabled, unavailable, and failed states. |
| JobPilot Assistance | Becomes available only for the actions the candidate has allowed. Returns suggestions with limitations rather than autonomous decisions. |

**Gates and alternate paths:** Candidate can continue with non-assisted views where they remain useful. If an assisted feature is unavailable, JobPilot preserves the current work and explains the next useful action rather than pretending the action succeeded.

**Handoff:** Enables assisted comparison, research, drafting, preparation, and feedback within later flows.

**Source basis:** Prototype key-connection banner and session flow in `jobpilot.html:610`, `jobpilot.html:729`, and `jobpilot.html:823`. The combined target replaces a raw technical connection step with understandable user control.

---

## MOD-01 — Candidate

### UF-01 — Create or Update a Truthful Candidate Profile and Resume

**Basis:** Prototype-observed plus workflow-borrowed profile verification.

**Candidate goal:** Maintain a reliable representation of their experience, skills, preferences, and resume.

**Trigger:** Candidate is new to JobPilot, edits their background, or wants to use a different resume for future work.

| Actor | Actions |
|---|---|
| Candidate | Enters or updates experience, skills, projects, education, certifications, target roles, work preferences, and resume text. Reviews extracted resume text and corrects inaccuracies. Chooses the active resume version. |
| JobPilot Workspace | Shows what is missing, outdated, or unsupported; keeps profile changes separate from already-completed searches and applications; makes the active profile visible. |
| JobPilot Assistance | May help extract or summarize provided resume content, but marks uncertain extraction for candidate review and does not invent claims. |

**Gates:** An active profile must contain enough candidate-controlled information to support the requested flow. Resume-dependent actions remain limited until the candidate provides and approves usable evidence.

**Alternate paths:** Candidate can search without a resume, but JobPilot labels later match, tailoring, and preparation results as limited. Unreadable or incomplete resume extraction returns to candidate review or manual entry.

**Handoff:** Supplies approved candidate facts and the selected resume to Search, Opportunity Assessment, and Applications and Interviews.

**Source basis:** Prototype profile, resume upload, and restore intentions at `jobpilot.html:621`, `jobpilot.html:908`, and `jobpilot.html:1025`. Workflow claim verification and stale-profile checks at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:488` and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:524`.

### UF-02 — Approve Active Search Criteria

**Basis:** Workflow-borrowed, with the prototype's target role/location/salary input as the starting point.

**Candidate goal:** Define what a worthwhile next set of opportunities looks like.

**Trigger:** Candidate starts a new search, changes direction, or uses feedback from prior outcomes.

| Actor | Actions |
|---|---|
| Candidate | Chooses target role, geography, work preference, compensation expectation, seniority, exclusions, and any custom search criteria. Reviews the combined criteria and explicitly approves or adjusts them. |
| JobPilot Workspace | Presents the complete criteria summary, identifies gaps or conflicting choices, and preserves older criteria with their prior searches. |
| JobPilot Assistance | May suggest criteria refinements from candidate-approved feedback, but the candidate decides whether to adopt them. |

**Gates:** Search cannot begin until the candidate has approved a usable criteria set. A custom interpretation remains proposed until the candidate accepts or edits it.

**Alternate paths:** Candidate can revise the criteria and review them again. A broad or incomplete search can proceed only with a clear limitation notice.

**Handoff:** Creates the active candidate-and-criteria context for Search.

**Source basis:** Prototype target role, location, salary, and search trigger at `jobpilot.html:621` and `jobpilot.html:1025`. Workflow confirmation of search mode and sourcing profile at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:111` and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:146`.

---

## MOD-02 — Search

### UF-03 — Discover Complete, Current Job Opportunities

**Basis:** Prototype-observed search and ranking, strengthened by workflow-borrowed detail, availability, and freshness gates.

**Candidate goal:** Find roles that are current enough and complete enough to assess responsibly.

**Trigger:** Candidate starts a search with approved criteria.

| Actor | Actions |
|---|---|
| Candidate | Starts the search and can cancel or begin a revised search. |
| JobPilot Workspace | Shows progress, queries supported job sources, collects job-detail evidence, and presents source-aware results. |
| Job Source / Portal | Provides search results, listing details, availability signals, and an external application destination. |
| Hiring Company | Provides the authoritative role description and current role status where available. |
| JobPilot Assistance | Helps rank or organize candidate roles after JobPilot has gathered enough detail; it does not convert incomplete evidence into a confirmed job. |

**Gates:** A role needs a usable job-detail record before it can become assessment-ready. Availability is recorded as Open, Closed, Expired, Stale, or Unknown. Closed and expired roles stop; Unknown remains clearly uncertain and cannot become a Strong Match.

**Alternate paths:** When a source cannot provide usable detail, JobPilot records the limitation and continues with other sources. An empty search returns the criteria used and useful broadening choices.

**Handoff:** Produces detail-backed opportunities for shortlist qualification.

**Source basis:** Prototype loading, source selection, fallback, and result presentation at `jobpilot.html:1074`, `jobpilot.html:1131`, and `jobpilot.html:1214`. Workflow sourcing, availability, and assessment-readiness gates at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:349`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:481`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:522`.

### UF-04 — Qualify, Deduplicate, and Maintain the Shortlist

**Basis:** Workflow-borrowed, with prototype result cards and tracking as the user-facing starting point.

**Candidate goal:** See a useful shortlist without repeatedly reviewing duplicates, unavailable jobs, or roles already in progress.

**Trigger:** Search has collected detail-backed opportunities.

| Actor | Actions |
|---|---|
| Candidate | Reviews the shortlist, can save a role for later, hide an unsuitable role, or send a role for assessment. |
| JobPilot Workspace | Applies candidate exclusions, availability checks, and duplicate checks. Records one clear shortlist disposition and preserves a watch/revisit queue. |
| JobPilot Assistance | May help explain why a role is included or excluded, but cannot override evidence or candidate exclusions. |

**Shortlist dispositions:** Eligible for assessment, Watch/Revisit, Availability-excluded, Criteria-excluded, Existing-pipeline duplicate, Within-search duplicate, or Incomplete.

**Gates:** Duplicate is distinct from poor fit. A saved/watch role is not an applied role. Incomplete evidence cannot be treated as a high-quality shortlist item.

**Alternate paths:** A watched role can return to qualification during a later search. An expired watched role leaves the active watch path. A candidate can revisit a hidden or passed role deliberately.

**Handoff:** Eligible roles move to Opportunity Assessment; watched roles remain in Search.

**Source basis:** Prototype cards and `+ Track` action at `jobpilot.html:1249` and `jobpilot.html:1270`. Workflow filters and revisit queue at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:546`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:667`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Role-Intake-Filter.md:178`.

### UF-05 — Refine the Search and Learn From Outcomes

**Basis:** Prototype-observed refinement, diagnosis, and role strategy; combined with workflow-borrowed revisit behavior.

**Candidate goal:** Improve future results after seeing weak matches or poor application outcomes.

**Trigger:** Candidate refines a current search, revisits watched roles, or asks why outcomes are not improving.

| Actor | Actions |
|---|---|
| Candidate | Adds, removes, or adjusts criteria; asks for a summary of patterns; chooses whether to use a suggested change. |
| JobPilot Workspace | Preserves the prior search, creates a revised search context, shows the effect of changes, and separates factual outcome history from suggestions. |
| JobPilot Assistance | Summarizes fit gaps, role spread, and possible next directions. Marks insufficient history or unsupported benchmarks rather than making strong claims. |

**Gates:** A refinement is a proposed criteria change, not an automatic profile rewrite. Outcome feedback must use enough factual history to be meaningful; otherwise JobPilot says that more evidence is needed.

**Alternate paths:** Candidate can return to a prior search, reopen a watch item, or reject a suggested change. A diagnosis never changes target roles or criteria by itself.

**Handoff:** Candidate-approved changes return to `UF-02`; revisited opportunities return to `UF-04`.

**Source basis:** Prototype refinement at `jobpilot.html:1043`, search diagnosis at `jobpilot.html:1621`, and role strategy at `jobpilot.html:1664`. Workflow revisit queue at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:667`.

---

## MOD-03 — Opportunity Assessment

### UF-06 — Produce an Evidence-Backed Initial Assessment

**Basis:** Prototype-observed resume scoring, strengthened by workflow-borrowed assessment lanes and evidence rules.

**Candidate goal:** Understand whether a specific opportunity is worth reviewing further.

**Trigger:** Candidate opens an assessment-ready opportunity from the shortlist.

| Actor | Actions |
|---|---|
| Candidate | Chooses a role to assess and reviews the stated strengths, gaps, evidence, and uncertainty. |
| JobPilot Workspace | Compares the selected job with the active candidate profile, records the result, and keeps it separate from the candidate's final decision. |
| JobPilot Assistance | Produces a directional score/tier, highlights requirements overlap and gaps, and identifies missing information. |
| Job Source / Portal | Supplies the job requirement evidence used for the assessment. |

**Assessment outcomes:** Strong Match, Consider, Needs More Evidence, Filtered Out, or Already in Pipeline.

**Gates:** Every outcome requires evidence. Missing or contradictory job/candidate information produces Needs More Evidence. Required skills remain distinct from nice-to-have skills. A score is guidance, not an offer probability.

**Alternate paths:** Candidate can request more evidence or contextual research. A duplicate routes back to the existing saved or application record. A filtered role returns to Search without creating application work.

**Handoff:** Strong Match and Consider roles can move to contextual research and the candidate decision flow.

**Source basis:** Prototype score action at `jobpilot.html:1360`. Workflow decision lanes and evidence rules at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Role-Intake-Filter.md:165`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Role-Intake-Filter.md:195`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Role-Intake-Filter.md:280`.

### UF-07 — Research the Company and Role Context

**Basis:** Prototype-observed company research, strengthened by Company Intelligence and Role Review.

**Candidate goal:** Judge whether the employer and role context justify the time required to pursue it.

**Trigger:** Candidate requests research, or an assessment has an unresolved company, market, culture, compensation, or risk question.

| Actor | Actions |
|---|---|
| Candidate | States any concerns and reviews the findings. Chooses whether the evidence is sufficient to decide or whether more research is needed. |
| JobPilot Workspace | Frames the research questions, distinguishes facts from lower-confidence signals, and preserves unknowns. |
| JobPilot Assistance | Synthesizes company, market, compensation, culture, recent-news, and risk context with source confidence and stated limitations. |
| Research Sources | Provide company, market, compensation, and culture evidence with varying reliability. |
| Hiring Company | Provides authoritative information about its role and publicly available company facts where available. |

**Gates:** Company research informs the decision; it does not decide for the candidate. Unsupported claims remain unknown. Partial research is presented as partial, not as a clean verdict.

**Alternate paths:** Candidate can ask a targeted follow-up, return to the initial assessment, Save/Watch the role, or Pass.

**Handoff:** Supplies contextual evidence to the candidate decision in `UF-08` and, after Pursue, to the application workspace.

**Source basis:** Prototype company research action at `jobpilot.html:1388`. Workflow source confidence and handoff at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Company-Intel.md:121`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Company-Intel.md:139`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Company-Intel.md:208`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Company-Intel.md:256`.

### UF-08 — Make an Explicit Pursue, Save/Watch, Pass, or Research-More Decision

**Basis:** Workflow-borrowed candidate decision gate; it fills a missing prototype flow.

**Candidate goal:** Decide what should happen to an assessed role.

**Trigger:** Candidate has reviewed the assessment and any context they consider necessary.

| Actor | Actions |
|---|---|
| Candidate | Chooses Pursue, Save/Watch, Pass, or Research More. Supplies a reason when useful for later recall. |
| JobPilot Workspace | Records the explicit decision, rechecks whether a Pursue role is still actionable, and makes the resulting handoff clear. |
| JobPilot Assistance | May summarize trade-offs, but does not choose or override the candidate's decision. |
| Job Source / Portal | Supplies the current role availability used for the final recheck. |

**Gates:** Assessment outcome is not a candidate decision. Only an explicit Pursue decision can create application work. A role that becomes closed, expired, or unclear during recheck cannot move forward until the candidate resolves the situation.

**Alternate paths:** Research More returns to `UF-07`; Save/Watch returns to Search; Pass ends active consideration while retaining the candidate's reason; failed availability recheck blocks the application handoff.

**Handoff:** Pursue creates an Application Workspace in `UF-09`. It does not mean the application has been submitted.

**Source basis:** Prototype lacks this explicit decision state. Workflow decision and recheck patterns at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Role-Review.md:344`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:690`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Discovery.md:722`.

---

## MOD-04 — Applications and Interviews

### UF-09 — Create an Application Workspace and Positioning Strategy

**Basis:** Workflow-borrowed, informed by the prototype's tailoring and message actions.

**Candidate goal:** Turn a Pursue decision into a focused plan for one opportunity.

**Trigger:** Candidate explicitly chooses Pursue in `UF-08` and the role remains actionable.

| Actor | Actions |
|---|---|
| Candidate | Reviews the carried job, company context, fit gaps, deadline, and decision rationale. Approves or adjusts the proposed positioning strategy. |
| JobPilot Workspace | Creates the application workspace and carries forward the selected job, key requirements, company context, gaps, deadline, and candidate decision. |
| JobPilot Assistance | Maps job requirements to verified candidate facts, identifies honest gaps, and proposes a role-specific positioning strategy. |
| Hiring Company | Supplies the job requirements and external application destination that constrain the strategy. |

**Gates:** Strategy must use verified candidate facts and state honest gaps. Strategy approval is separate from application status and artifact approval.

**Alternate paths:** Candidate can return to Opportunity Assessment, adjust the strategy, or stop pursuing without being marked Applied.

**Handoff:** An approved strategy enables artifact preparation in `UF-10`.

**Source basis:** Prototype tailoring and message intentions at `jobpilot.html:1399` and `jobpilot.html:1430`. Workflow verified claims and strategy brief at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:398` and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:431`.

### UF-10 — Prepare and Approve Application Artifacts

**Basis:** Prototype-observed preparation actions plus workflow-borrowed review gates.

**Candidate goal:** Create truthful, role-specific material for an external application.

**Trigger:** Candidate has an approved or actively reviewed application strategy.

| Actor | Actions |
|---|---|
| Candidate | Requests a tailored resume, optional cover letter, and application message; reviews, edits, approves, compares, copies, or discards each artifact. |
| JobPilot Workspace | Shows which job requirements and candidate facts inform each artifact. Keeps drafts and approvals separate. |
| JobPilot Assistance | Produces drafts constrained to verified candidate facts; flags unsupported claims and missing information. |
| Hiring Company | Supplies the role requirements and application expectations that shape the artifacts. |

**Gates:** No artifact can silently use unsupported candidate claims. Resume, cover letter, and message approvals are independent. An approved artifact does not change the application lifecycle.

**Alternate paths:** Candidate can iterate, replace, discard, or choose a resume-only application with an explicit reason. Missing candidate evidence returns to `UF-01` or `UF-09`.

**Handoff:** Approved artifacts and remaining concerns appear in submission readiness in `UF-11`.

**Source basis:** Prototype per-job actions at `jobpilot.html:1399`, `jobpilot.html:1417`, and `jobpilot.html:1430`. Workflow profile verification and separate resume/cover approval gates at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:488`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:638`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:793`.

### UF-11 — Submit Externally and Maintain the Application Lifecycle

**Basis:** Prototype-observed listing handoff and tracking, corrected by workflow-borrowed submission confirmation.

**Candidate goal:** Submit an application outside JobPilot and keep an accurate factual record afterward.

**Trigger:** Candidate considers the application package ready to submit.

| Actor | Actions |
|---|---|
| Candidate | Reviews readiness, opens the external application destination, submits personally, then explicitly confirms whether submission occurred. Updates later employer outcomes. |
| JobPilot Workspace | Shows approved artifacts, unresolved concerns, and external handoff. Records Applied only after candidate confirmation and preserves a dated lifecycle history. |
| Job Source / Portal | Provides the external application destination and may show submission status. |
| Hiring Company / Recruiter | Receives the application and later provides process, interview, offer, rejection, or other status signals. |

**Gates:** Saved, Pursuing, Preparing, Ready to Submit, and Applied are distinct. Application status changes only after a candidate-confirmed action or employer/recruiter signal recorded by the candidate. Artifact approval remains separate.

**Alternate paths:** If the candidate does not submit, the role remains pre-Applied. A resume-only route requires an explicit candidate choice. No Response, Withdrawn, Rejected, and Offer remain factual lifecycle outcomes, not assessment outcomes.

**Handoff:** A confirmed interview signal starts `UF-12`. Factual outcomes feed Search refinement in `UF-05`.

**Source basis:** Prototype listing/track actions and immediate Applied behavior at `jobpilot.html:1268`, `jobpilot.html:1550`, and `jobpilot.html:1594`. Workflow submission readiness and candidate-confirmed path at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:845`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:862`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Job-Capture.md:926`.

### UF-12 — Intake a Confirmed Interview Round and Approve a Plan

**Basis:** Prototype-observed interview-prep intent, strengthened by workflow-borrowed round intake and planning.

**Candidate goal:** Turn a confirmed interview into a focused, realistic preparation plan.

**Trigger:** Candidate receives an interview or next-round signal and confirms the known details.

| Actor | Actions |
|---|---|
| Candidate | Records round date, format, known scope, recruiter details, and available preparation time. Reviews and approves or adjusts the proposed plan. |
| Recruiter / Interviewer | Supplies round details, process information, and later feedback where available. |
| JobPilot Workspace | Identifies round number, retrieves the relevant job/application context, records known and unknown information, and keeps each round separate. |
| JobPilot Assistance | Separates mandatory from nice-to-have skills, identifies topics to learn and stories to rehearse, and proposes a prioritized plan and schedule. |

**Gates:** Interview preparation begins only after a confirmed round or clearly recorded interview context. A later round requires the prior debrief and carry-forward watch items. Plan approval occurs before active preparation.

**Alternate paths:** Missing recruiter details remain marked unknown. Candidate can adjust scope or time before approving the plan. A missing prior debrief blocks a later-round plan until the candidate fills it in.

**Handoff:** Approved plan begins `UF-13`.

**Source basis:** Prototype interview-prep action at `jobpilot.html:1417`. Workflow interview intake, skill tiering, prior-round rule, and schedule planning at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:174`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:218`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:243`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:356`.

### UF-13 — Execute, Adapt, and Rehearse Interview Preparation

**Basis:** Workflow-borrowed preparation loop, with the prototype's questions/stories intent as a starting point.

**Candidate goal:** Build readiness for the confirmed round and adapt when time or scope changes.

**Trigger:** Candidate has approved an interview-round plan.

| Actor | Actions |
|---|---|
| Candidate | Completes prioritized preparation, records confidence, practices stories and likely questions, participates in rehearsal/mock activities, and flags missed days or changed availability. |
| JobPilot Workspace | Tracks plan progress, preserves the schedule, records disruptions, and presents a rebalanced plan when needed. |
| JobPilot Assistance | Produces practice questions, learning topics, rehearsal prompts, mock feedback, and a concise final review using the confirmed round context. |
| Research Sources / Recruiter / Interviewer | Provide optional company, interviewer, or process context where available. |

**Gates:** Mandatory preparation remains prioritized over nice-to-have preparation. A rescheduled plan requires candidate confirmation. Progress and confidence change the prep plan only; they do not imply an interview outcome.

**Alternate paths:** When time is limited, the candidate chooses which lower-priority topics to defer. Missed preparation creates a revised plan rather than silently abandoning the original one.

**Handoff:** Practice results and remaining concerns become inputs to the post-interview debrief in `UF-14`.

**Source basis:** Workflow company context, daily prep, rehearsal/mock, and rescheduling at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:441`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:468`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:503`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:569`.

### UF-14 — Debrief a Round and Carry Learning Forward

**Basis:** Workflow-borrowed, extending the prototype's simple tracker and diagnosis intent.

**Candidate goal:** Capture what happened, improve from it, and prepare intelligently for any later round.

**Trigger:** Candidate completes an interview round or receives a round outcome/feedback.

| Actor | Actions |
|---|---|
| Candidate | Records questions asked, format, performance, what went well, what did not, signals, feedback, and next actions. Confirms the round outcome when known. |
| JobPilot Workspace | Keeps the debrief attached to the correct round, updates application history without erasing prior states, and carries watch items to the next confirmed round. |
| JobPilot Assistance | Helps identify patterns, turns observations into concrete improvement items, and distinguishes candidate reflection from verified employer feedback. |
| Recruiter / Interviewer / Hiring Company | May provide next-round, offer, rejection, or feedback signals that the candidate records. |

**Gates:** A debrief must contain real round content and carry-forward watch items before a later-round plan begins. Final Offer, Rejected, or Withdrawn updates the parent application while retaining every prior round. No Response remains a post-application lifecycle state when no interview-round outcome is available.

**Alternate paths:** If no next round is confirmed, JobPilot retains learning without starting preparation. Repeated gaps can become candidate-approved profile or search-criteria improvements through `UF-01`, `UF-02`, and `UF-05`.

**Handoff:** Feeds the next interview round or the Search learning loop.

**Source basis:** Workflow post-interview debrief, validation, and follow-up routing at `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:640`, `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:660`, and `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\Interview-Prep.md:696`. The prototype's tracker and diagnosis intent appears at `jobpilot.html:1535` and `jobpilot.html:1621`.

## Prototype-to-Target Changes

| Prototype behavior | Combined target flow |
|---|---|
| A basic target-role/resume form immediately starts search | Candidate profile and criteria are explicit, reviewable, and chosen for each search |
| Search returns scored cards from partial listing data | Search first creates detail-backed, availability-aware opportunities; assessment happens next |
| Per-job actions are independent advice panels | Assessment and research become retained evidence for an explicit candidate decision |
| `+ Track` immediately creates Applied | Pursue creates application work; Applied requires candidate-confirmed external submission |
| Interview prep is available on any job card | Interview preparation begins after a confirmed interview round and approved plan |
| Search HQ gives transient diagnosis/strategy text | Application and interview outcomes feed a controlled candidate-approved search improvement loop |

## Out of Scope for This Flow Catalog

- Provider selection, implementation design, storage design, automation details, or technical architecture.
- AgentHub-specific agents, commands, folders, templates, and document conventions.
- Personal role targets, fixed scoring thresholds, fixed time budgets, and individual company lists from the workflows.

## Review Questions Before Build Work

1. Should Save/Watch create a lightweight record immediately, or only a filtered revisit list?
2. Which application artifacts are required before Ready to Submit, and when is a resume-only path acceptable?
3. What is the minimum factual history needed before Search feedback offers a diagnosis?
4. Which interview details are required to call a round confirmed?
5. Which decisions should require an explicit reason from the candidate: Pass, resume-only submission, withdrawal, or deferred preparation?

The answers refine the flow catalog; they do not change the four-module structure.
