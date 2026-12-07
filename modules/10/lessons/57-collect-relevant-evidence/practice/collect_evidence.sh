#!/usr/bin/env bash
# Authorized training scope only; inspect and replace placeholders first.
set -euo pipefail
umask 077
RG="<your-resource-group>"
WORKSPACE_ID="<workspace-guid>"
START="<start-utc-YYYY-MM-DDTHH:MM:SSZ>"
END="<end-utc-YYYY-MM-DDTHH:MM:SSZ>"
STORAGE_RESOURCE_ID="<storage-account-resource-id-without-trailing-slash>"
CONTAINER_SCOPE="<approved-container-resource-id>"
# Validate inputs before creating files or invoking Azure. Resource names are
# deliberately conservative; inspect your authorized scope before running.
invalid_scope() { printf "Invalid or incomplete lesson 57 scope inputs.\n" >&2; exit 2; }
[[ "$RG" =~ ^[A-Za-z0-9._-]+$ && "$RG" != *..* ]] || invalid_scope
guid='[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}'
[[ "$WORKSPACE_ID" =~ ^$guid$ ]] || invalid_scope
[[ "$START" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$ ]] || invalid_scope
[[ "$END" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$ && "$START" < "$END" ]] || invalid_scope
[[ "$STORAGE_RESOURCE_ID" =~ ^/subscriptions/$guid/resourceGroups/"$RG"/providers/Microsoft.Storage/storageAccounts/[a-z0-9]{3,24}$ ]] || invalid_scope
[[ "$CONTAINER_SCOPE" =~ ^"$STORAGE_RESOURCE_ID"/blobServices/default/containers/[a-z0-9][a-z0-9-]{1,61}[a-z0-9]$ ]] || invalid_scope
for stamp in "$START" "$END"; do
  [[ "$(date -u -d "$stamp" +%Y-%m-%dT%H:%M:%SZ)" == "$stamp" ]] || invalid_scope
done
expected_subscription="${STORAGE_RESOURCE_ID#/subscriptions/}"
expected_subscription="${expected_subscription%%/*}"
SUBSCRIPTION_ID="$(az account show --query id --output tsv)"
[[ "${SUBSCRIPTION_ID,,}" == "${expected_subscription,,}" ]] || invalid_scope
DIR="$HOME/evidence-57"
mkdir "$DIR" # Refuse an existing evidence directory; preserve earlier attempts.
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/collection-start-utc.txt"
az account show --query '{subscription:id,tenant:tenantId,account:user.name}' --output json > "$DIR/account-context.json"

printf 'start_utc=%s\nend_utc=%s\nresource_group=%s\n' "$START" "$END" "$RG" > "$DIR/search-scope.txt"

az monitor activity-log list --subscription "$SUBSCRIPTION_ID" --resource-group "$RG" --start-time "$START" --end-time "$END" --output json > "$DIR/activity-log.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/activity-captured-at-utc.txt"

QUERY="StorageBlobLogs | where TimeGenerated between (datetime($START) .. datetime($END)) | where _ResourceId =~ '$STORAGE_RESOURCE_ID' or _ResourceId startswith strcat('$STORAGE_RESOURCE_ID', '/') | project TimeGenerated, OperationName, StatusCode, BlobPath=tostring(parse_url(Uri).Path), AuthenticationType, RequesterObjectId, RequestIdHeader | order by TimeGenerated asc"
printf '%s\n' "$QUERY" > "$DIR/storage-query.kql"
az monitor log-analytics query --subscription "$SUBSCRIPTION_ID" --workspace "$WORKSPACE_ID" --analytics-query "$QUERY" --output json > "$DIR/storage-blob-logs.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/storage-captured-at-utc.txt"

SCOPE="/subscriptions/$SUBSCRIPTION_ID/resourceGroups/$RG"
az role assignment list --subscription "$SUBSCRIPTION_ID" --scope "$SCOPE" --include-inherited --all --output json > "$DIR/role-assignments.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/roles-captured-at-utc.txt"

# Separate exact-container observation; RG scope does not enumerate descendants.
az role assignment list --subscription "$SUBSCRIPTION_ID" --scope "$CONTAINER_SCOPE" --include-inherited --all --output json > "$DIR/container-role-assignments.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/container-roles-captured-at-utc.txt"
printf '%s\n' "$CONTAINER_SCOPE" > "$DIR/container-scope.txt"

# Hash successful command outputs; still inspect scope, schema and completeness.
sha256sum "$DIR/activity-log.json" "$DIR/storage-blob-logs.json" "$DIR/role-assignments.json" "$DIR/container-role-assignments.json" > "$DIR/sha256.txt"
cat "$DIR/sha256.txt"
