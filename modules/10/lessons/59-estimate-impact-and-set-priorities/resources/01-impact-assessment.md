Azure Cloud Security: Identity, Data and Monitoring — Lesson 59: Estimate Impact and Set Priorities
Resource: impact-assessment.md
Purpose: Record observed outcomes, bounded impact, uncertainty, and response priorities without treating planned exercise steps as evidence.

# Impact assessment — authorized lab exercise

Assessment time:
Exercise reference:

## Separate observations
For every row, enter the original record location or export reference. Leave unsupported fields blank and explain consequential gaps below.

| Observation | Time | Identity / principal identifier | Asset and scope | Recorded result | Outcome classification | Evidence pointer |
|---|---|---|---|---|---|---|
| Role-assignment write | | | Role; assignment scope: | | Successful permission change / attempted change / unresolved | |
| Sign-in | | | | | Successful authentication / attempted authentication / unresolved | |
| Blob request | | | Blob identifier: | | Successful request / denied attempt / unresolved | |
| Role-assignment removal | | | Assignment scope: | | Successful removal / attempted removal / unresolved | |
| Later blob test | | | Blob identifier: | | Successful request / denied attempt / pending evidence | |

A successful grant is not evidence of a blob read. A successful sign-in is not evidence of a blob read. Keep requests at different times as separate observations.

## Affected-asset boundary
Confirmed identity or identities, with evidence pointers:
Grant scope and role, with evidence pointer:
Named dummy object with a recorded successful request, if any:
Other objects potentially reachable through the grant; do not mark as read without request evidence:
Unrelated test identity: implicated by a record / not implicated by the records reviewed / unresolved
Observed access conclusion:
Potential reach conclusion:

## Uncertainty tied to a claim
| Claim affected | Specific gap | Collection window and search range checked | What the gap prevents you from concluding | Check needed |
|---|---|---|---|---|
| | | | | |

An empty blob-log search alone does not establish that no request occurred. Account for collection coverage and arrival time before interpreting absence.

## Response priorities
Rank using the evidence in this assessment, not the intended exercise sequence.

| Item to assess | Priority | Why it matters now | Evidence pointer or stated uncertainty | Next check |
|---|---|---|---|---|
| Possible continuing access | | | | |
| Observed dummy-blob access | | | | |
| Denied attempt | | | | |
| Visibility gap | | | | |

Final bounded statement: Confirmed impact is limited to the successful actions demonstrated by the cited records. State potential reach and unresolved questions separately.

Verified course plan date: 2026-10-21