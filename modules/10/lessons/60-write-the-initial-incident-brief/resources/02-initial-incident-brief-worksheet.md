Azure Cloud Security: Identity, Data and Monitoring — Lesson 60: Write the Initial Incident Brief
Resource: initial-incident-brief-worksheet.md
Purpose: Reusable brief structure with a worked example and prompts for replacing it with sourced observations.

# Initial incident brief — [case name]
Prepared: [actual UTC time and version]
Examined window: [start and end in UTC; do not imply this is the total incident duration]

## Summary
[In two to four sentences, state the observed events with a citation beside each factual claim. Identify relevant authorization context. State the main evidence limit.]

Practice example: A role-assignment write for sample-A01 succeeded; a subsequent snapshot shows test-user-01 assigned Storage Blob Data Reader on the training container. [E1, E2] A GetBlob request for dummy.txt returned 200. The assignment deletion succeeded, and a later GetBlob request for the same blob and principal returned 403. [E3, E4, E5] The named principal, dummy object, and exercise window appear in the approved scope. [E6] These entries do not establish reads of other objects or distribution of data elsewhere.

## Timeline
| Time (UTC) | Observation, stated as the record supports it | Evidence |
| --- | --- | --- |
| 2026-04-18 14:02Z | Assignment sample-A01 write recorded as Succeeded. | E1 |
| 2026-04-18 14:04Z | Snapshot shows test-user-01, Storage Blob Data Reader, training container. | E2 |
| 2026-04-18 14:06Z | GetBlob for dummy.txt returned 200. | E3 |
| 2026-04-18 14:09Z | Assignment sample-A01 delete recorded as Succeeded. | E4 |
| 2026-04-18 14:13Z | GetBlob for dummy.txt returned 403. | E5 |

## Likely impact
Observed: one GetBlob request for dummy.txt by test-user-01 returned 200 within the approved exercise window. [E3, E6]
Potential exposure: the snapshot places a blob data-reading role at training-container scope. [E2] The entries provided do not establish requests for other blobs or distribution of data outside the exercise.
Business impact: confirm with the storage/data owner if the asset or scope differs from the approved dummy-object exercise.

## Open questions
- Does the available request export cover the full examined window and each relevant storage endpoint? Storage owner: check export coverage.
- Are there other requests by test-user-01 beyond the sample rows? Storage owner: search the available request records.
- What specific condition produced the 403? Identity and access owner with storage owner: inspect the request details and configuration history.
- Is exercise-scope.txt the owner-confirmed authorization record? Exercise owner: confirm the approved version.

## Immediate decisions
- Incident lead — decide working severity and next status-update time; coordinate owners.
- Identity and access owner — confirm the intended role state and report the finding before the next status update.
- Storage/data owner — confirm object classification, access scope, and request-log coverage before the next status update.
- Exercise owner — confirm whether the activity matches the approved exercise scope before the next status update.

Replace role titles with actual named decision owners or on-call teams before distributing a real brief.

## Evidence index
- E1 — activity-export.json; assignment sample-A01; correlation sample-C01; write event.
- E2 — role-snapshot.json; assignment sample-A01; snapshot at 14:04Z.
- E3 — blob-requests.csv; request sample-R01.
- E4 — activity-export.json; assignment sample-A01; correlation sample-C02; delete event.
- E5 — blob-requests.csv; request sample-R02.
- E6 — exercise-scope.txt; approved exercise window and scope.

For your own case, replace every practice entry, time, asset, citation, and owner. Keep original evidence accessible through your authorized evidence process.

Verified course plan date: 2026-10-21