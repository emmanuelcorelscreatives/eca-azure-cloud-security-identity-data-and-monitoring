Azure Cloud Security: Identity, Data and Monitoring — Lesson 8: Map Assets and Data Flows
Resource: lab-flow-map.md
Purpose: Editable proposed architecture and data-flow map for the training lab.

# Lab flow map

Lab resource group: [from inventory]
Owner: [name or team]
Map status: proposed

## Assets
- Test user | Owner: [name or team] | Status: planned
- Administrator | Owner: [name or team] | Status: planned
- App Service test workload | Owner: [name or team] | Status: planned
- Workload managed identity | Owner: [name or team] | Status: planned
- Storage account: synthetic blobs | Owner: [name or team] | Status: planned
- Key Vault: dummy secret; never record its value here | Owner: [name or team] | Status: planned
- Log Analytics workspace | Owner: [name or team] | Status: planned
- Lab resource group | Owner: [name or team] | Status: [check inventory]

## Flows
- Test user -> Microsoft Entra ID | Moves: authentication request | Purpose: sign in | Status: planned
- Test user's identity-based client -> Storage account | Moves: synthetic blob request and response | Purpose: interactive read | Status: planned
- App Service managed identity -> Microsoft Entra ID | Moves: token request and response | Purpose: workload authentication | Status: planned
- App Service -> Key Vault | Moves: dummy secret request and response | Purpose: workload secret access | Status: planned
- App Service -> Storage account | Moves: synthetic blob request and response | Purpose: workload data access | Status: planned

## Endpoints
- Blob host: <storage-account>.blob.core.windows.net | Initiating client: [test user's client or App Service] | Actual hostname: [from inventory]
- Vault host: <vault-name>.vault.azure.net | Initiating client: App Service | Actual hostname: [from inventory]
- App site: [only if the workload exposes one] | Initiating client: [identify client] | Actual hostname: [from inventory]
- Management client: administrator's browser | Destination: Azure portal and Azure Resource Manager

## Trust boundaries
- Test user's client -> Microsoft Entra ID | Identity: test user | Receiving service: Entra | Decision: sign-in
- App Service -> Microsoft Entra ID | Identity: workload managed identity | Receiving service: Entra | Decision: token request
- Test user's client -> Storage account | Identity: test user | Receiving service: storage | Decision: blob data request
- App Service -> Storage account | Identity: workload managed identity | Receiving service: storage | Decision: blob data request
- App Service -> Key Vault | Identity: workload managed identity | Receiving service: Key Vault | Decision: secret request
- Administrator's browser -> Azure Resource Manager, through Azure portal | Identity: administrator | Receiving service: Azure Resource Manager | Decision: management request

## Dependencies
- Workload -> Entra: App Service available; managed identity enabled; token request
- Workload -> Storage: token; correct blob endpoint; network path; storage service decision
- Workload -> Key Vault: token; correct vault endpoint; network path; vault service decision
- Test user -> Storage: signed-in client; correct blob endpoint; network path; storage service decision

## Administrative path
- Administrator's browser -> Azure portal: administrator signs in | Status: planned
- Azure portal -> Azure Resource Manager: management request | Status: planned
- Change target: lab resource group and named resource [from inventory]
- Other approved administrative client: [if used]

## Telemetry
- Azure Activity Log -> Log Analytics workspace | Selected configuration events; route depends on settings | Status: planned
- Storage resource logs -> Log Analytics workspace | Selected data events; route depends on settings | Status: planned
- Key Vault resource logs -> Log Analytics workspace | Selected vault events; route depends on settings | Status: planned
- Microsoft Entra sign-in logs -> Log Analytics workspace | Include only if routed | Status: planned

## Open details
- Resource names and owners: [check inventory]
- Actual hostnames and initiating clients: [check inventory]
- Configured telemetry routes: [check before marking observed]
- Any difference between proposed and deployed assets or paths: [record here]

Verified course plan date: 2026-10-21