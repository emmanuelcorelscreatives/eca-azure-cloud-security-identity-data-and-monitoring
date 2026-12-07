# Azure Cloud Security: Identity, Data and Monitoring

Emmanuel Corels Academy

Move from Azure security concepts to a working, reviewable lab. Across 12 hours of guided video, you will plan a small training environment, protect its identities and resources, and prove that legitimate access works while unintended access is denied. You will also configure logging and an alert, investigate a controlled dummy-data incident, validate recovery, and present your findings in a concise technical handover. Exercises use synthetic identities, files, and secrets; independent practice is additional to video time. Basic networking and Azure familiarity are recommended. An authorized training subscription and suitable test tenant are needed for the full lab, with supplied evidence available where particular tenant changes or live incident events are unavailable.

## Using these materials

Work through the modules in order. Each lesson page identifies its objective and supplied resources. Read setup instructions in each resource before running commands; examples can be lesson-specific rather than parts of one runnable application. Use an isolated practice environment and synthetic data, not production credentials or systems. Cloud and hosted-service exercises may incur charges; review prerequisites and cleanup instructions first.

Expected results in exercises are expectations, not a claim that a test was executed on your machine. Retain your observations and compare them with the stated checks.

## Lab continuity and safety

Read the [shared lab route and evidence rules](LAB-ROUTE.md) before provisioning
or running commands. It identifies the setup order, reusable files, expected
evidence and limits of local checks.

## Curriculum

### 1. Welcome and the Azure Security Lab

- [1. Course Introduction and Landing-Page Video](modules/01/lessons/01-course-introduction-and-landing-page-video/README.md)
- [2. Meet the Small Cloud Environment](modules/01/lessons/02-meet-the-small-cloud-environment/README.md)
- [3. Tenants, Subscriptions and Resource Groups](modules/01/lessons/03-tenants-subscriptions-and-resource-groups/README.md)
- [4. Prepare Accounts and Required Permissions](modules/01/lessons/04-prepare-accounts-and-required-permissions/README.md)
- [5. Costs, Licensing and Lab Boundaries](modules/01/lessons/05-costs-licensing-and-lab-boundaries/README.md)
- [6. Build the Lab Inventory](modules/01/lessons/06-build-the-lab-inventory/README.md)

### 2. Shared Responsibility and Cloud Risk Assessment

- [7. Shared Responsibility Across Service Models](modules/02/lessons/07-shared-responsibility-across-service-models/README.md)
- [8. Map Assets and Data Flows](modules/02/lessons/08-map-assets-and-data-flows/README.md)
- [9. Identify Likely Cloud Failure Modes](modules/02/lessons/09-identify-likely-cloud-failure-modes/README.md)
- [10. Rate Risk with Evidence](modules/02/lessons/10-rate-risk-with-evidence/README.md)
- [11. Choose Preventive and Detective Controls](modules/02/lessons/11-choose-preventive-and-detective-controls/README.md)
- [12. Create the Security Baseline](modules/02/lessons/12-create-the-security-baseline/README.md)

### 3. Identity Protection and Multifactor Authentication

- [13. Understand Microsoft Entra Identities](modules/03/lessons/13-understand-microsoft-entra-identities/README.md)
- [14. Register and Verify MFA](modules/03/lessons/14-register-and-verify-mfa/README.md)
- [15. Use Security Defaults as a Baseline](modules/03/lessons/15-use-security-defaults-as-a-baseline/README.md)
- [16. Design Conditional Access Where Licensed](modules/03/lessons/16-design-conditional-access-where-licensed/README.md)
- [17. Protect Administrator and Recovery Access](modules/03/lessons/17-protect-administrator-and-recovery-access/README.md)
- [18. Review Risk and Sign-In Evidence](modules/03/lessons/18-review-risk-and-sign-in-evidence/README.md)

### 4. Least-Privilege Access with Azure RBAC

- [19. Separate Entra Roles from Azure Roles](modules/04/lessons/19-separate-entra-roles-from-azure-roles/README.md)
- [20. Understand Role Definitions and Scope](modules/04/lessons/20-understand-role-definitions-and-scope/README.md)
- [21. Assign Access Through Purposeful Groups](modules/04/lessons/21-assign-access-through-purposeful-groups/README.md)
- [22. Distinguish Management and Data Access](modules/04/lessons/22-distinguish-management-and-data-access/README.md)
- [23. Test Allowed and Denied Operations](modules/04/lessons/23-test-allowed-and-denied-operations/README.md)
- [24. Review Privileged Access and Stale Assignments](modules/04/lessons/24-review-privileged-access-and-stale-assignments/README.md)

### 5. Network Restrictions and Private Access

- [25. Map Public and Private Connectivity](modules/05/lessons/25-map-public-and-private-connectivity/README.md)
- [26. Use Network Security Groups Correctly](modules/05/lessons/26-use-network-security-groups-correctly/README.md)
- [27. Restrict Management Access](modules/05/lessons/27-restrict-management-access/README.md)
- [28. Apply Service-Specific Firewalls](modules/05/lessons/28-apply-service-specific-firewalls/README.md)
- [29. Understand Private Endpoints and DNS](modules/05/lessons/29-understand-private-endpoints-and-dns/README.md)
- [30. Test Connectivity Without Opening Everything](modules/05/lessons/30-test-connectivity-without-opening-everything/README.md)

### 6. Storage Protection and Data Recovery

- [31. Choose the Data-Access Method](modules/06/lessons/31-choose-the-data-access-method/README.md)
- [32. Prevent Anonymous and Excessive Access](modules/06/lessons/32-prevent-anonymous-and-excessive-access/README.md)
- [33. Protect Data in Transit and at Rest](modules/06/lessons/33-protect-data-in-transit-and-at-rest/README.md)
- [34. Handle Shared Access Signatures Carefully](modules/06/lessons/34-handle-shared-access-signatures-carefully/README.md)
- [35. Configure Recovery Features](modules/06/lessons/35-configure-recovery-features/README.md)
- [36. Milestone 1: Verify Protected Storage](modules/06/lessons/36-milestone-1-verify-protected-storage/README.md)

### 7. Key Vault and Workload Identity

- [37. Separate Secrets, Keys and Certificates](modules/07/lessons/37-separate-secrets-keys-and-certificates/README.md)
- [38. Configure Key Vault Authorization](modules/07/lessons/38-configure-key-vault-authorization/README.md)
- [39. Use a Managed Identity](modules/07/lessons/39-use-a-managed-identity/README.md)
- [40. Grant and Test Secret Access](modules/07/lessons/40-grant-and-test-secret-access/README.md)
- [41. Plan Secret Rotation and Recovery](modules/07/lessons/41-plan-secret-rotation-and-recovery/README.md)
- [42. Milestone 2: Review the Secret Lifecycle](modules/07/lessons/42-milestone-2-review-the-secret-lifecycle/README.md)

### 8. Security Logging and Basic KQL Investigation

- [43. Distinguish the Main Log Sources](modules/08/lessons/43-distinguish-the-main-log-sources/README.md)
- [44. Configure Diagnostic Settings](modules/08/lessons/44-configure-diagnostic-settings/README.md)
- [45. Confirm Collection and Retention](modules/08/lessons/45-confirm-collection-and-retention/README.md)
- [46. Write Useful KQL Queries](modules/08/lessons/46-write-useful-kql-queries/README.md)
- [47. Build an Event Timeline](modules/08/lessons/47-build-an-event-timeline/README.md)
- [48. Milestone 3: Prove Visibility](modules/08/lessons/48-milestone-3-prove-visibility/README.md)

### 9. Alerts and Microsoft Defender for Cloud

- [49. Distinguish Recommendations from Alerts](modules/09/lessons/49-distinguish-recommendations-from-alerts/README.md)
- [50. Review Defender for Cloud Coverage](modules/09/lessons/50-review-defender-for-cloud-coverage/README.md)
- [51. Prioritize Relevant Recommendations](modules/09/lessons/51-prioritize-relevant-recommendations/README.md)
- [52. Create a Focused Monitoring Alert](modules/09/lessons/52-create-a-focused-monitoring-alert/README.md)
- [53. Test Notification and Triage Context](modules/09/lessons/53-test-notification-and-triage-context/README.md)
- [54. Review a Sample Defender Alert](modules/09/lessons/54-review-a-sample-defender-alert/README.md)

### 10. Incident Triage and Evidence Handling

- [55. Introduce the Exercise Scenario](modules/10/lessons/55-introduce-the-exercise-scenario/README.md)
- [56. Validate and Scope the Initial Signal](modules/10/lessons/56-validate-and-scope-the-initial-signal/README.md)
- [57. Collect Relevant Evidence](modules/10/lessons/57-collect-relevant-evidence/README.md)
- [58. Correlate Identity and Resource Activity](modules/10/lessons/58-correlate-identity-and-resource-activity/README.md)
- [59. Estimate Impact and Set Priorities](modules/10/lessons/59-estimate-impact-and-set-priorities/README.md)
- [60. Write the Initial Incident Brief](modules/10/lessons/60-write-the-initial-incident-brief/README.md)

### 11. Containment, Recovery and Lessons Learned

- [61. Plan Containment Before Changing Access](modules/11/lessons/61-plan-containment-before-changing-access/README.md)
- [62. Contain the Affected Identity and Permissions](modules/11/lessons/62-contain-the-affected-identity-and-permissions/README.md)
- [63. Contain Resource Exposure](modules/11/lessons/63-contain-resource-exposure/README.md)
- [64. Rotate or Revoke the Right Credential](modules/11/lessons/64-rotate-or-revoke-the-right-credential/README.md)
- [65. Recover and Validate Service](modules/11/lessons/65-recover-and-validate-service/README.md)
- [66. Conduct a Lessons-Learned Review](modules/11/lessons/66-conduct-a-lessons-learned-review/README.md)

### 12. Capstone: Secure the Lab and Run the Exercise

- [67. Complete the Security Baseline Review](modules/12/lessons/67-complete-the-security-baseline-review/README.md)
- [68. Run the Authorized Simulation](modules/12/lessons/68-run-the-authorized-simulation/README.md)
- [69. Investigate and Contain the Scenario](modules/12/lessons/69-investigate-and-contain-the-scenario/README.md)
- [70. Document Recovery and Review Decisions](modules/12/lessons/70-document-recovery-and-review-decisions/README.md)
- [71. Present the Final Project](modules/12/lessons/71-present-the-final-project/README.md)
- [72. Close the Lab and Plan Continued Practice](modules/12/lessons/72-close-the-lab-and-plan-continued-practice/README.md)
