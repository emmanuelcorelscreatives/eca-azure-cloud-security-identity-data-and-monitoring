# Supplied Azure investigation case — fictional, not tenant exports

Use this case for lessons 55–60 and 68–70 if no live authorized tenant is
available. It expands lesson 60's fictional E1–E6 summary into the named
files, and adds baseline/read-back observations E7–E9. The lesson 55 live
example uses different identifiers (`exercise-reader`, `sample.txt`); for this
case use `test-user-01`, `training/dummy.txt`, and `sample-A01` consistently.
The files are intentionally compact teaching records, not Azure's native log
schemas. Do not feed them to a live workspace or report them as live captures.

## Inputs

| File | Evidence | What it records |
|---|---|---|
| [Activity](activity-export.json) | E1, E4 | Assignment write/delete, actor, status and control-plane correlations |
| [Role](role-snapshot.json) | E2 | Assignment, recipient, role and container after the write |
| [Blob requests](blob-requests.csv) | E7, E3, E5 | Baseline denied, granted read succeeded, later read denied |
| [Exercise scope](exercise-scope.txt) | E6 | Fictional authorized identities, window and boundary |
| [Assignment boundaries](assignment-boundaries.csv) | E8, E9 | Named assignment absent before grant and after removal |

## Exercise

1. Treat E1 as the initial signal. Build a UTC timeline from all sources.
2. Compare caller, action, scope and window to the scope record. Explain which
   pieces come from the activity record versus the related assignment record.
3. Compare 403 → 200 → 403 for the **same requester, object and auth path**.
   Decide what is established, what is only consistent with the exercise, and
   what is not supported. Do not assume one shared correlation ID across logs.
4. Fill the course worksheets and classify unobserved checks (notification
   delivery, alternate access routes, log latency, sign-ins, local file hash)
   as not established. Decide whether broader containment is justified.
5. From this directory, run `python3 check_case.py` (Python 3.10+ standard
   library). It checks the supplied solution facts, not tenant behavior. Try
   a copy of the pack with the final requester or status changed: it must fail.

## Worked conclusion

The grant at 14:02 and removal at 14:09 were successful control-plane actions
by the fictional controller, within the exercise window. E2 links A01 to the
reader grant at `training`; that is not proven by a write status alone. E3
records one successful OAuth GET by the test identity for the dummy blob.
E5 records a 403 through the same tested path, four minutes after removal.
This supports a recovered **tested path**, not a universal proof of denial,
instant revocation, compromise, or broader data exposure. E8 and E9 concern
only A01; they do not prove no other direct or inherited assignments exist.
No broader containment is justified by this bounded case. Keep all original
fictional records, document the limits and escalate any live mismatch under
separate approval. Supplied-evidence work does not certify tenant readiness.

## Checker boundary

The checker reads E6 directly from `exercise-scope.txt`; keep its explicit
field labels and synthetic-only boundary. Missing, duplicate, malformed or
incompatible authorization fields fail. It compares the declared window,
controller, requester and dummy object with the supplied records. Its fixed
container/sequence constraints describe this one fictional case, not an
authorization policy engine. It cannot authenticate approval or prove a real
tenant, account, operator or container identity. Run the offline regression
suite from the repository root with `python3 -B tests/test_observed_repairs.py`.
