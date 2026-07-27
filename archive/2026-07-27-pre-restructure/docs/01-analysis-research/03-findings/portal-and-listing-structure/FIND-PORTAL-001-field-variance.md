---
id: FIND-PORTAL-001
status: reviewed
owner: research-source-lane
last-reviewed: 2026-07-21
authority: finding
links:
  - ../../02-structured-studies/listing-taxonomy/listing-sample-36.md
  - ../../04-synthesis-and-decision-inputs/portal-field-matrix.md
---

# Core Listing Fields Are Common, but Decision-Critical Fields Are Sparse

## Finding

`cross_source_pattern`: In the 36-listing public-surface sample, title and employer were universal, and employment type, location, and role summaries were usually visible. Salary, work arrangement, closing date, application route, mandatory/preferred separation, eligibility, licences, shifts, and travel requirements were inconsistent or rare.

Observed sample counts:

- title and employer: 36/36;
- location/region: 27/36;
- employment type: 31/36;
- salary: 13/36;
- work arrangement: 5/36;
- closing/expiry signal: 10/36;
- explicit licence/registration/eligibility: 1/36.

## User Risk

A match score built mainly from title and description can look precise while hiding constraints that determine whether a Singaporean citizen should spend time applying: licence, schedule, location, salary, contract duration, seniority, work arrangement, closing date, and true employer identity.

## Product Implication

JobPilot must show missingness explicitly. It may summarize or compare observed content, but must not infer absent salary, remote status, citizen eligibility, licence status, or application availability. Rare fields should receive higher decision weight, not be discarded because they are uncommon.

## Limitation

The sample is purposive and mixes card/detail surfaces. Absence on a card is not proof of absence on the portal's detail page.
