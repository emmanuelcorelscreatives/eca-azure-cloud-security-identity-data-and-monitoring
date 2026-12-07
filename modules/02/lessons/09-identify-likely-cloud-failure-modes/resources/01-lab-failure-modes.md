Azure Cloud Security: Identity, Data and Monitoring — Lesson 9: Identify Likely Cloud Failure Modes
Resource: lab-failure-modes.md
Purpose: A reusable, filled example for turning the proposed lab asset map into specific, conditional failure modes.

# Lab failure modes

Working model — proposed paths, not observed events:
- Test identities → storage account → dummy blobs
- Workload → Key Vault → dummy secret
- Administrators → training resource group
- Blob service → diagnostic setting → Log Analytics workspace, if configured

For each scenario, record the intended boundary, the particular deviation, its possible outcome, and a question that makes the scenario specific. Replace proposed details with your own lab map. Do not include secret values or personal data.

## 1. Excessive blob-data grant
- Intended boundary: Reviewer inspects dummy blobs without changing them.
- Deviation: Reviewer group receives Storage Blob Data Contributor at storage-account scope.
- Possible outcome: A group member could change or delete a dummy blob.
- Question: Which group, role, and assignment scope are involved?

## 2. Anonymous path to a dummy blob
- Intended boundary: Only authorized test identities read dummy blobs.
- Deviation: Anonymous blob access is permitted at the account, public blob access is configured on the container, and the blob endpoint is reachable.
- Possible outcome: Someone with a dummy blob's address could read it without signing in.
- Question: Which account setting, container setting, and endpoint apply?

## 3. Dummy secret value copied outside the vault
- Intended boundary: The workload uses the dummy credential without exposing its value in shared notes.
- Deviation: A test operator copies the secret value into a shared troubleshooting note.
- Possible outcome: Readers of that note could obtain the credential.
- Question: Who can read the note, and was the value included? Do not copy the value into this worksheet.

## 4. Missing blob-read route to the workspace
- Intended boundary: Blob-read records reach the training Log Analytics workspace.
- Deviation: The blob service diagnostic setting does not route StorageRead to that workspace.
- Possible outcome: A blob read might not appear in workspace queries. Absence there does not establish that no read occurred or that no other destination has a record.
- Question: Which blob service, category, and destination does the route cover?

## 5. Accidental training resource-group deletion
- Intended boundary: The training resource group remains available during the exercise.
- Deviation: An administrator mistakenly confirms deletion of that resource group.
- Possible outcome: If deletion succeeds, resources in the group are removed and dependent lab paths may stop working.
- Question: Which resources are in the group, and which paths depend on them?

These are possible failures, not assertions that an event occurred.

Verified course plan date: 2026-10-21