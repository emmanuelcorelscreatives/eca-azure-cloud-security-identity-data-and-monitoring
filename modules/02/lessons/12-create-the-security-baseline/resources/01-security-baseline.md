Azure Cloud Security: Identity, Data and Monitoring — Lesson 12: Create the Security Baseline
Resource: security-baseline.md
Purpose: Editable five-risk baseline template with separate starting states, pass conditions, owners, checks, and evidence fields.

# Training lab security baseline

Lab scope: Replace with actual training resource names.
Observation date and time zone: Enter when inspected.
Status key: Unknown | Meets expectation | Does not meet expectation

## B-01 — Excess resource-group access
Scope: Training resource group; replace with its actual name.
Current state: Unknown — role assignments not inspected.
Expected state: Only identities in the approved access matrix hold resource-group roles; zero unapproved privileged assignments.
Owner: Lab access administrator; replace with a named person.
Check: Compare resource-group assignments, including inherited access, with the approved access matrix. Target: zero unapproved privileged assignments.
Evidence: Pending — add a dated export or screenshot, observation time, and access-matrix version.
Status: Unknown

## B-02 — Anonymous blob access
Scope: Training storage account and training containers; replace with actual names.
Current state: Unknown — settings and read behavior not inspected.
Expected state: Anonymous blob access is disabled at the account; training containers are private; an unauthenticated dummy-blob read is denied.
Owner: Lab storage administrator; replace with a named person.
Check: Inspect account and container settings, then attempt an unauthenticated read of a harmless dummy blob. Target: both settings meet expectation and the read is denied.
Evidence: Pending — add dated settings observations, tested resource, observation time, and actual read outcome.
Status: Unknown

## B-03 — Broad management access
Scope: Training workload and its applicable inbound network rules; replace with actual names.
Current state: Unknown — effective inbound access not inspected.
Expected state: The workload has an approved administrative path and zero internet-wide inbound allowances for remote administration.
Owner: Lab network administrator; replace with a named person.
Check: Review effective inbound rules for the workload against the approved administrative path. Target: zero internet-wide administrative allowances.
Evidence: Pending — add dated rule observations and the approved-path reference.
Status: Unknown

## B-04 — Unnecessary dummy-secret access
Scope: Training vault and dummy secret; replace with actual names.
Current state: Unknown — permissions and read outcomes not inspected.
Expected state: The approved workload identity can read the dummy secret; an unrelated test identity cannot.
Owner: Lab secrets administrator; replace with a named person.
Check: Compare permissions with the approved access matrix and record an allowed workload read and a denied unrelated-identity read. Target: both expected outcomes.
Evidence: Pending — add dated actor, resource, and outcome records; do not copy the secret value.
Status: Unknown

## B-05 — Missing investigation events
Scope: Selected subscription changes and training-blob data access routed to the training workspace; replace with actual names.
Current state: Unknown — routing and collection not inspected.
Expected state: Selected subscription-change and blob data-access events reach the training workspace.
Owner: Lab monitoring administrator; replace with a named person.
Check: Inspect both routes, perform approved harmless actions, and search for their known events within a sixty-minute observation window. Target: locate both events; record any missing event explicitly.
Evidence: Pending — add action and search times, resource, routing observation, search criteria, and actual results.
Status: Unknown

## Review notes
- Replace example risks with the five priorities from your risk register.
- Replace generic scopes with actual resource names and owner roles with named people.
- Change Unknown only after a dated observation; link the screenshot, export, or test record.
- Preserve a failing observation. Add a separate dated recheck after any change.
- A planned check or expected state is not verification evidence.

Verified course plan date: 2026-10-21