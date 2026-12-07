#!/usr/bin/env bash
# Authorized training scope only; inspect and replace placeholders first.
set -euo pipefail
umask 077
DIR="$HOME/evidence-57"
mkdir "$DIR" # Refuse an existing evidence directory; preserve earlier attempts.
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/collection-start-utc.txt"
az account show --query '{subscription:id,tenant:tenantId,account:user.name}' --output json > "$DIR/account-context.json"
cat "$DIR/account-context.json"

RG="<your-resource-group>"
WORKSPACE_ID="<workspace-guid>"
START="<start-utc-YYYY-MM-DDTHH:MM:SSZ>"
END="<end-utc-YYYY-MM-DDTHH:MM:SSZ>"
STORAGE_RESOURCE_ID="<storage-account-resource-id-without-trailing-slash>"
printf 'start_utc=%s\nend_utc=%s\nresource_group=%s\n' "$START" "$END" "$RG" > "$DIR/search-scope.txt"

az monitor activity-log list --resource-group "$RG" --start-time "$START" --end-time "$END" --output json > "$DIR/activity-log.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/activity-captured-at-utc.txt"

QUERY="StorageBlobLogs | where TimeGenerated between (datetime($START) .. datetime($END)) | where _ResourceId =~ '$STORAGE_RESOURCE_ID' or _ResourceId startswith strcat('$STORAGE_RESOURCE_ID', '/') | project TimeGenerated, OperationName, StatusCode, BlobPath=tostring(parse_url(Uri).Path), AuthenticationType, RequesterObjectId, RequestIdHeader | order by TimeGenerated asc"
printf '%s\n' "$QUERY" > "$DIR/storage-query.kql"
az monitor log-analytics query --workspace "$WORKSPACE_ID" --analytics-query "$QUERY" --output json > "$DIR/storage-blob-logs.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/storage-captured-at-utc.txt"

SUBSCRIPTION_ID="$(az account show --query id --output tsv)"
SCOPE="/subscriptions/$SUBSCRIPTION_ID/resourceGroups/$RG"
az role assignment list --scope "$SCOPE" --include-inherited --all --output json > "$DIR/role-assignments.json"
date -u +%Y-%m-%dT%H:%M:%SZ > "$DIR/roles-captured-at-utc.txt"

# After checking that these are the intended, successfully created export files:
sha256sum "$DIR/activity-log.json" "$DIR/storage-blob-logs.json" "$DIR/role-assignments.json" > "$DIR/sha256.txt"
cat "$DIR/sha256.txt"
