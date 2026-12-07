# 40. Grant and Test Secret Access

[Course index](../../../../README.md)

## Learning objective

Verify minimum required secret access for the workload and denial for an unrelated identity.

## Materials

- [Managed-identity secret-read test](resources/01-Managed-identity-secret-read-test.txt) — Run the same value-safe read from each Linux virtual machine after replacing the two placeholders. Requires Azure CLI on each machine and a nonempty dummy secret.
- [Secret-access test record](resources/02-Secret-access-test-record.txt) — Record the grant, positive read, and separate negative read without exposing secret material.

## Check your understanding

The intended workload can retrieve the dummy secret; an unrelated identity cannot.

## Next lesson

Next, plan what happens when that secret changes or is deleted.
