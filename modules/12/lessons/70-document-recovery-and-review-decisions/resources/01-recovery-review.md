Azure Cloud Security: Identity, Data and Monitoring — Lesson 70: Document Recovery and Review Decisions
Resource: recovery-review.md
Purpose: Record the actual restored state, recovery tests, evidence gaps, and one owned improvement.

# Recovery review

## Intended state
- Temporary exercise grant: absent.
- Dummy blob: expected content; available to the authorized test identity.
- Unrelated test identity: unable to read the dummy blob through the tested path.
- Monitoring: configured collection path operating for the selected checks.

## Restoration
| Object or setting | Previously recorded intended state | Change required? | Restoration action or reason none was needed | Actor | Time and zone | Evidence reference |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

## State after recovery
| Component | Intended state | Observed state | Observation time and zone | Evidence reference | Result: complete, pending, or failed |
|---|---|---|---|---|---|
| Temporary grant | Absent |  |  |  |  |
| Dummy blob | Expected content and legitimate availability |  |  |  |  |
| Monitoring | Configured collection path operating |  |  |  |  |

## Integrity comparison, if a trusted reference exists
Reference file and provenance: 
Downloaded file and download time: 
Reference SHA-256: 
Downloaded SHA-256: 
Comparison outcome: 
If no trusted reference exists, state precisely which weaker checks were performed and leave byte-for-byte integrity unconfirmed.

## Recovery tests
| Test identity | Resource and operation | Expected result | Observed response | Test time and zone | Evidence reference | Result: pass, fail, or pending |
|---|---|---|---|---|---|---|
| Authorized test identity | Read dummy blob | Read permitted |  |  |  |  |
| Unrelated test identity | Read same dummy blob | Read denied |  |  |  |  |
| Monitoring check | Find fresh configuration event | Record located if collected |  |  |  |  |
| Monitoring check | Find fresh blob-read event if diagnostic route configured | Record located if collected |  |  |  |  |

Keep an initial response and any retest as separate rows. For monitoring, retain the query or filter, search time range, resource, and record identifier when available.

## Uncertainty and residual risk
| Observation | Plausible alternative explanations | What remains unverified | Next check | Owner |
|---|---|---|---|---|
|  |  |  |  |  |

## Targeted improvement
Recorded gap: 
Action addressing that gap: 
Owner: 
Target date: 
Acceptance check: 

## Recovery decision
Restored state, including anything that required no restoration: 
Passed tests and evidence references: 
Failed or pending tests and evidence references: 
Unverified items and residual risk: 
Next check and owner: 
Decision date and time zone: 

Verified course plan date: 2026-10-21