# JobPilot Reduced Functional Module Map

## Recommendation

Reduce JobPilot to **four functional modules**:

1. Candidate
2. Search
3. Opportunity Assessment
4. Applications and Interviews

This preserves the full user journey without making every capability a separate module. The important boundary is between **finding a role**, **assessing whether it is worth pursuing**, and **working on an actual application**.

Do not reduce to three modules. Combining Search and Opportunity Assessment would blur fast discovery with the deliberate, evidence-based decision to pursue a specific role. The Job-Hunt workflows consistently keep those stages separate.

## Reduced Product Flow

```mermaid
flowchart LR
  C["Candidate"] --> S["Search"]
  S --> O["Opportunity Assessment"]
  O -->|"Pursue"| A["Applications and Interviews"]
  O -->|"Save / Watch"| S
  O -->|"Pass"| S
  A -->|"Outcome feedback"| S
```

The user remains in control at the critical handoff: an assessment can recommend a role, but it never creates an application automatically.

## MOD-01 — Candidate

### Purpose

Maintain the candidate's truthful, reusable career profile.

### Required functionality

- Store the candidate's personal details, location, target roles, work preferences, salary expectations, and hard exclusions.
- Store the candidate's resume, work experience, skills, projects, education, certifications, and achievements.
- Let the candidate review and correct their profile before it is used for scoring or application preparation.
- Keep multiple resume versions and let the candidate select the current one.
- Distinguish verified candidate facts from missing, outdated, or unsupported information.
- Prevent generated application material from presenting unsupported experience, metrics, employers, or qualifications as fact.
- Let the candidate update, replace, export, or remove their profile and resume.
- Make the active candidate profile available to Search, Opportunity Assessment, and Applications.

### What it does not own

- Finding jobs.
- Deciding whether a specific job is a good fit.
- Creating an application or recording an interview outcome.

### Borrowed workflow behavior

- Treat the resume and career history as the source for allowed claims.
- Surface stale or incomplete profile information before it is used to tailor an application.
- Keep truthful gaps visible rather than hiding them with generic AI output.

## MOD-02 — Search

### Purpose

Find, filter, collate, and maintain a working shortlist of job opportunities.

### Required functionality

- Let the candidate create focused searches from target role, location, work preferences, compensation expectations, seniority, and custom criteria.
- Let the candidate adjust criteria and run a new search without losing earlier search results.
- Gather complete job details rather than relying only on search-result snippets.
- Collate results from supported sources into one shortlist.
- Remove duplicates within a search and against roles already saved, watched, or in the application pipeline.
- Check and display job availability and freshness: open, closed, expired, stale, or unknown.
- Exclude roles that fail the candidate's hard filters, while recording why they were excluded.
- Keep a watch/revisit queue for promising but not-yet-actionable roles.
- Show search results with enough information for the candidate to decide whether to assess a role further.
- Use application outcomes to suggest that the candidate revisit or adjust search criteria; never change criteria automatically.

### What it does not own

- Detailed fit scoring or company evaluation.
- Creating application materials.
- Marking a job as applied.

### Borrowed workflow behavior

- Search each role against clear criteria rather than treating all jobs as one broad, unstructured search.
- Require a usable job-detail record before treating a role as a serious candidate.
- Separate duplicate, expired, stale, unavailable, filtered-out, and uncertain roles from poor-fit roles.
- Persist a revisit/watch queue rather than discarding every non-immediate opportunity.

## MOD-03 — Opportunity Assessment

### Purpose

Help the candidate decide whether one discovered job is worth pursuing.

This is the recommended name for the proposed “job-matching” module. It is broader and clearer: it includes matching, evidence quality, company context, and the user's decision.

### Required functionality

- Accept one complete job opportunity and the candidate's selected profile/resume.
- Confirm the job is open enough to assess and later recheck it before application work begins.
- Compare job requirements against the candidate's skills and experience.
- Produce an explainable fit assessment: strengths, gaps, missing evidence, and a directional score or tier.
- Keep required skills separate from nice-to-have skills.
- Treat missing or conflicting evidence as **Needs More Evidence**, never as a strong match.
- Provide lightweight company context and risk signals during initial assessment.
- Provide deeper company, market, and compensation context when the candidate wants to make a pursue decision.
- Keep source confidence visible: verified facts, lower-confidence signals, and information that remains unknown.
- Let the candidate make one explicit decision: **Pursue**, **Save/Watch**, **Pass**, or **Research More**.
- Recheck availability before a Pursue decision becomes application work.

### Assessment outcomes

| Assessment outcome | Meaning |
|---|---|
| Strong Match | Evidence supports pursuing the role |
| Consider | Promising but contains a meaningful trade-off or gap |
| Needs More Evidence | The role, company, availability, or fit cannot be assessed responsibly yet |
| Filtered Out | The role fails a known requirement or is no longer suitable |
| Already in Pipeline | The candidate already saved, pursued, or applied to the same opportunity |

### What it does not own

- The candidate's general profile and resume source of truth.
- Search-wide collection and filtering.
- Application status, application artifacts, or interview plans.

### Borrowed workflow behavior

- A recommendation is not an application decision.
- Assessment outcomes need evidence, not snippets or unsupported assumptions.
- Company intelligence is a shared assessment capability, not a standalone top-level module.
- The candidate's final decision stays separate from the system's assessment.

## MOD-04 — Applications and Interviews

### Purpose

Manage the work that starts only after the candidate chooses to pursue a specific opportunity.

This module has two functional submodules: **Application Workspace** and **Interview Preparation**.

### Submodule A — Application Workspace

#### Required functionality

- Create an application workspace from the candidate's explicit Pursue decision.
- Retain the selected job, company context, key requirements, fit gaps, closing date, and candidate decision rationale.
- Create a role-specific application strategy that explains how the candidate should position their real experience.
- Prepare a tailored resume, optional cover letter, and application message from verified candidate facts.
- Let the candidate review, edit, approve, compare, copy, or discard each application artifact.
- Keep approval of each artifact separate from the overall application status.
- Show a submission-readiness checklist, including any known concerns or missing information.
- Send the candidate to the external application site; JobPilot does not submit on the candidate's behalf.
- Mark the application **Applied** only after the candidate confirms that external submission occurred.
- Support a resume-only application path only when the candidate explicitly chooses it and records why.
- Keep the application lifecycle, notes, dates, deadlines, outcomes, and follow-up context in one place.
- Show factual application-outcome summaries that can feed back into future search planning.

#### Application lifecycle

```text
Pursuing -> Preparing -> Ready to Submit -> Applied -> Interviewing
Applied -> Rejected | Withdrawn | No Response
Interviewing -> Offer | Rejected | Withdrawn
```

The lifecycle records what the candidate did. It is separate from opportunity availability, fit assessment, and artifact approval.

### Submodule B — Interview Preparation

#### Required functionality

- Start only when the candidate confirms an interview or interview round.
- Capture the round type, date, format, recruiter-confirmed details, and expected interview scope.
- Re-read the relevant job requirements and separate mandatory skills from nice-to-have skills.
- Create a focused preparation plan with topics to learn, concepts to rehearse, likely questions, candidate stories, and questions to ask.
- Let the candidate schedule preparation around available time and revise the plan when time changes.
- Support question-bank practice, behavioural rehearsal, technical practice, mock interviews, and night-before preparation.
- Record what happened after the interview: questions asked, what went well, what did not, feedback, and follow-up actions.
- Carry relevant lessons and watch items into a later interview round.
- Keep interview outcomes tied to the parent application without overwriting the application history.

### What it does not own

- Broad job searching or result collection.
- Deciding whether a role should be pursued in the first place.
- Altering the candidate's core profile without explicit user action.

### Borrowed workflow behavior

- Do not begin application work until the candidate makes an explicit pursue decision.
- Do not call an application Applied just because a job has been saved or materials have been drafted.
- Keep application strategy, tailored material, and submission readiness as separate approval stages.
- Treat every interview as a round with a plan, practice, debrief, and carry-forward learning loop.

## Four State Dimensions That Must Stay Separate

| Dimension | Owned by | Examples |
|---|---|---|
| Job availability | Search / Opportunity Assessment | Open, closed, expired, stale, unknown |
| Assessment outcome | Opportunity Assessment | Strong Match, Consider, Needs More Evidence, Filtered Out, Already in Pipeline |
| Candidate decision | Opportunity Assessment | Pursue, Save/Watch, Pass, Research More |
| Application lifecycle | Applications and Interviews | Preparing, Ready to Submit, Applied, Interviewing, Offer, Rejected, Withdrawn |

Artifact approval is an additional application-level state: a tailored resume or cover letter can be draft, reviewed, approved, or discarded without changing the application lifecycle.

## Where the Earlier Eight Modules Go

| Earlier functional area | Reduced module | Treatment |
|---|---|---|
| Personal workspace and data control | Candidate | Becomes candidate-owned profile, consent, and data-control functionality |
| Candidate profile and resume | Candidate | Remains core |
| Search planning | Search | Becomes search criteria and revision flow |
| Job discovery and shortlist | Search | Becomes search, filtering, collating, deduplication, and watch queue |
| Job review and decision | Opportunity Assessment | Becomes fit, evidence, company context, and explicit candidate decision |
| Application preparation | Applications and Interviews | Becomes Application Workspace submodule |
| Application tracker | Applications and Interviews | Becomes application lifecycle and outcome history |
| Search insights and strategy | Search plus Applications and Interviews | Outcomes inform search adjustments; no standalone module needed |

## Borrowed Workflow Patterns

| Workflow | Product behavior to borrow |
|---|---|
| `Job-Discovery.md` | Full-detail qualification before scoring; availability/freshness checks; duplicate suppression; strong/consider tiers; revisit queue; recheck before moving forward |
| `Role-Intake-Filter.md` | Evidence-backed mutually exclusive assessment lanes; accepted recommendation remains separate from the candidate's action decision |
| `Role-Review.md` | Candidate-led pursue/pass/watch decision supported by company, market, and compensation context |
| `Company-Intel.md` | Source confidence, risk flags, partial-data honesty, and reusable company context |
| `Job-Capture.md` | Verified candidate claims; role-specific strategy; separate review of application artifacts; explicit external-submission confirmation |
| `Interview-Prep.md` | Interview-round intake; mandatory/nice-to-have skill tiers; preparation plan; practice; rescheduling; debrief; next-round carry-forward |

The canonical workflow sequence and responsibilities are described in `C:\Users\prasa\My Drive\AgentHub\vaults\Workflows\Job-Hunt\_README.md:14`. The detailed functional patterns were taken from `Job-Discovery.md:481`, `Role-Intake-Filter.md:165`, `Role-Review.md:344`, `Company-Intel.md:139`, `Job-Capture.md:398`, and `Interview-Prep.md:174`.

## What Is Intentionally Not a Module

- Company research: a reusable capability inside Opportunity Assessment and Interview Preparation.
- Resume tailoring, cover letters, and application messages: application-workspace subflows.
- Interview preparation: a submodule of Applications and Interviews.
- Search strategy and conversion insight: feedback views that connect Applications and Interviews back to Search.
- Provider choice, source mechanics, storage, automation, and other implementation details.

## Functional Delivery Order

1. **Candidate** — establish truthful candidate evidence and preferences.
2. **Search** — produce a reliable, deduplicated, current shortlist.
3. **Opportunity Assessment** — help the candidate make an explicit Pursue/Save/Pass decision.
4. **Applications and Interviews** — prepare, track, learn, and feed outcomes back into future search criteria.

This is the smallest module set that preserves the intended user flow without confusing recommendation, decision, application work, and interview work.
