Azure Cloud Security: Identity, Data and Monitoring — Lesson 42: Milestone 2: Review the Secret Lifecycle
Resource: secret-lifecycle.md
Purpose: Create a shareable, sanitized record of the dummy secret’s lifecycle without implying that planned actions occurred.

# Dummy secret lifecycle review

Vault alias: [alias]
Secret alias: [alias]
Workload alias: [alias]
Review owner: [name or team]
Evidence review date (UTC): [date]

Use v1 and v2 as local version labels. Enter an observed result only when a retained observation supports it. Do not enter secret values, tokens, connection strings, or response bodies containing values.

## Timeline

| Stage | Time (UTC, or unknown) | Actor or identity alias | Action and target alias | Observed result, plan, or not recorded | Sanitized evidence reference | Open question or dependency |
| --- | --- | --- | --- | --- | --- | --- |
| Creation | [time] | [alias or not established] | Create secret; [vault alias] / [secret alias] / v1 | [observed result or planned] | E01: [sanitized file or not available] | [question] |
| Intended access | [time] | [workload alias] | Retrieve [secret alias] | [succeeded, denied, or not recorded] | E02: [sanitized file or not available] | [question] |
| Unrelated-identity access | [time] | [test identity alias] | Retrieve [secret alias] | [denied, succeeded, or not recorded] | E03: [sanitized file or not available] | [question] |
| Rotation | [time] | [alias or not established] | Create v2 of [secret alias] | [observed result or planned] | E04: [sanitized file or not available] | [question] |
| Consumer update | [time] | [workload alias] | Use [intended version label] | [verified, not yet verified, or not recorded] | E05: [sanitized file or not available] | [latest-version request or pinned version; dependency] |
| Recovery setting | [observation time] | [observer alias] | Inspect retention and purge protection | [observed setting or not recorded] | E06: [sanitized file or not available] | [retention period; purge-protection state] |
| Recovery action, if performed | [time] | [alias or not established] | [delete, recover, or post-recovery test] | [observed result; otherwise recovery plan reviewed] | E07: [sanitized file or not available] | [question] |
| Retirement | [time or pending] | [owner alias] | [disable v1, or state intended action] | [observed result or retirement pending] | E08: [sanitized file or not available] | [condition for completion] |

## Version observations

| Local label | Observed creation time (UTC) | Observed enabled state | Evidence reference |
| --- | --- | --- | --- |
| v1 | [time or unknown] | [state or unknown] | [reference] |
| v2 | [time or unknown] | [state or unknown] | [reference] |

## Evidence handling

- [ ] Inspect each screenshot at normal zoom; remove visible secret values and unrelated identifiers.
- [ ] Inspect terminal commands **and output**; do not share output containing a value.
- [ ] Inspect code and saved test records for credentials, tokens, connection strings, sensitive headers, and response fields containing a value.
- [ ] Keep the operation, identity alias, target alias, result, and known UTC time needed to support each claim.
- [ ] Point each evidence reference to a sanitized copy. Keep original file locations in a separate private index.
- [ ] If an attachment no longer supports a claim after sanitization, mark that limitation in the relevant row.

## Timeline and review

Check event order against recorded times. Keep conflicting observations and write down the question they raise. Do not turn a missing test into an assumed outcome.

Stages supported by observations: [list stages and references]
Stages planned or untested: [list stages]
Open action, owner, and completion condition: [action — owner — condition]
Review statement: [Summarize what the evidence demonstrates without including the secret value.]

Verified course plan date: 2026-10-21