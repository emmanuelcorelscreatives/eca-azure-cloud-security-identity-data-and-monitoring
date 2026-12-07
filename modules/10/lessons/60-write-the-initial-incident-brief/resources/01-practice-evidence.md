Azure Cloud Security: Identity, Data and Monitoring — Lesson 60: Write the Initial Incident Brief
Resource: practice-evidence.md
Purpose: Fictional, self-contained evidence pack for practicing a sourced initial brief.

# Fictional practice evidence — not tenant events

E1 | activity-export.json | 2026-04-18 14:02Z | roleAssignments/write | Succeeded | assignment sample-A01 | correlation sample-C01
E2 | role-snapshot.json | 2026-04-18 14:04Z | assignment sample-A01 | principal test-user-01 | Storage Blob Data Reader | container training
E3 | blob-requests.csv | 2026-04-18 14:06Z | GetBlob | dummy.txt | requester test-user-01 | OAuth | 200 | request sample-R01
E4 | activity-export.json | 2026-04-18 14:09Z | roleAssignments/delete | Succeeded | assignment sample-A01 | correlation sample-C02
E5 | blob-requests.csv | 2026-04-18 14:13Z | GetBlob | dummy.txt | requester test-user-01 | OAuth | 403 | request sample-R02
E6 | exercise-scope.txt | approved 2026-04-18 14:00Z–14:20Z | test-user-01 | dummy.txt | grant/read/remove/deny exercise

These invented entries are the complete practice pack. They do not represent tenant exports.

Verified course plan date: 2026-10-21