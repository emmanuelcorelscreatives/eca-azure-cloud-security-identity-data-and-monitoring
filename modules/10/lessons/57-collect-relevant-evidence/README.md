# 57. Collect Relevant Evidence

[Course index](../../../../README.md)

## Learning objective

Preserve event exports, queries, and configuration observations with provenance.

## Materials

- [Evidence collection worksheet](resources/01-Evidence-collection-worksheet.txt) — Record provenance and safe handling for each relevant export or configuration observation.
- [Cloud Shell Bash collection commands](resources/02-Cloud-Shell-Bash-collection-commands.txt) — Provide reusable commands for the demonstrated, scoped lab exports.

## Check your understanding

Preserved evidence needs a source, time, and safe handling record.

## Next lesson

Next, examine how identity and resource events may connect.

## Safer collection script

The [unwrapped Bash script](practice/collect_evidence.sh) stops on a failed
command and refuses an existing capture directory. Replace every angle-bracket
placeholder, including the exact storage account resource ID, before running
in authorized Cloud Shell. The storage query now limits results to that account
and its service children, not every account in the workspace. Bash syntax can
be checked locally; successful Azure CLI execution and returned KQL rows still
require your authorized environment. Keep populated evidence private. A failed
command may leave a partial file; preserve it as failure evidence, not success.

## Supplied-evidence alternative

Use the [fictional offline case](../../../../practice/supplied-evidence/README.md)
for a complete set of practice records and a worked result. Keep its identities
and object names separate from the live lab template. Mark the run mode as
supplied evidence; it does not verify Azure behavior or alert delivery.
