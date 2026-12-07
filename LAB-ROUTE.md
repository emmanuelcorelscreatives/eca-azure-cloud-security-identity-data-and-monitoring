# Azure security lab: one authorized environment, honest evidence

Use the same dedicated training resource group, storage account, dummy-data
container, Key Vault and Log Analytics workspace throughout. The inventory
names are **proposed examples**, not deployed resources. Storage and vault
names must satisfy current naming/availability rules; choose approved unique
names and copy them consistently into subsequent commands and worksheets.

## Prerequisites and setup order

1. Establish authorized subscription/tenant access, separate ordinary and
   privileged identities, the permission matrix, cost owner and teardown date.
   [Accounts](modules/01/lessons/04-prepare-accounts-and-required-permissions/README.md),
   [costs](modules/01/lessons/05-costs-licensing-and-lab-boundaries/README.md),
   [inventory](modules/01/lessons/06-build-the-lab-inventory/README.md).
2. Build only the inventory's approved lab resources; do not deploy to
   production. Check current service availability and licensing, and record
   which optional features you have excluded. This repository contains teaching
   commands and worksheets, not an infrastructure deployment bundle.
3. Keep Azure management-plane access distinct from data-plane blob/secret
   rights. Reader/Contributor do not imply permission to read blob contents.
   Use narrow resource/container scopes and the approved identity for each
   test, not an administrator session that could hide a missing grant.
4. Configure diagnostics and verify actual table schemas before running KQL.
   Resource-specific `StorageBlobLogs` differs from legacy `AzureDiagnostics`.
   An AzureActivity management record does not establish a successful blob read.
   A table that is absent or empty may mean wrong routing, delayed ingestion,
   wrong scope or unavailable access—not absence of the event.
5. Run the authorized dummy-data scenario, collect restricted evidence, apply
   only the documented bounded containment, and verify recovery against the
   original access matrix. Preserve failed observations and propagation times.
6. Present the final evidence and remove only the resources in the approved
   lab inventory after preserving authorized evidence. Disabling/deallocating
   compute is not proof that disk, IP, log or other charges have stopped.

## Reusable files

The lesson CSV downloads include explanatory wrappers. Use their clean
`practice/` CSV companions for actual imports, and leave outcomes pending until
observed. Do not commit filled tenant/account inventories, role-assignment
exports, recovery-access details, tokens, dummy secret values or raw logs to a
public repository. Sanitize excerpts separately and preserve originals in the
approved restricted evidence location.

Lesson 57 supplies an [unwrapped Bash collection script](modules/10/lessons/57-collect-relevant-evidence/practice/collect_evidence.sh).
Inspect every placeholder before using it. It refuses an existing output
directory, exits on command failure, and scopes blob queries to the selected
account and service children. A failed command can leave partial local output;
do not relabel it a successful capture. Preserve earlier attempts unchanged.

## No-tenant practice route

The [fictional evidence case](practice/supplied-evidence/README.md) supplies
actual readable practice files, an exercise, worked conclusion and a local
checker. Use it for investigation and evidence review, not live verification.

## Acceptance and limitations

Expected allowed/denied outcomes are checks to perform, not prerecorded
successes. Record identity, exact operation, scope, event time, capture time and
result. Keep management-plane changes, data-plane access, alert conditions and
notification delivery as separate evidence claims. A curl response from a
service endpoint is not by itself proof of authenticated blob-read permission.

Local checks of CSV structure and Bash syntax do not validate Azure permissions,
KQL schemas, tenant licensing, actual costs, alert delivery or cloud recovery.
No cloud deployment, tenant changes or paid resources were started for these
material checks. If live events or tenant changes are unavailable, clearly
label a supplied/synthetic case; do not claim live completion. The final
handover must list every remaining unperformed live check.
