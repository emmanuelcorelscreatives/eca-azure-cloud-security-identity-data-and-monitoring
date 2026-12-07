"""Check the fictional case's evidence relationships, not Azure services."""
import csv
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def rows(name):
    with (ROOT / name).open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))


def time(value):
    require(value.endswith('Z'), 'Expected UTC timestamps')
    return datetime.fromisoformat(value.replace('Z', '+00:00'))


def authorization():
    """Parse the single human-readable fictional E6 record; fail closed."""
    lines = (ROOT / 'exercise-scope.txt').read_text(encoding='utf-8').splitlines()
    require(lines and lines[0] == 'E6 — fictional exercise authorization (not real approval)', 'Missing fictional scope label')
    fields = {}
    for line in lines[1:]:
        key, value = line.split(': ', 1)
        require(key not in fields and bool(value.strip()), 'Duplicate or empty scope field')
        fields[key] = value
    require(set(fields) == {'Window', 'Controller', 'Test requester', 'Approved scope', 'Approved object', 'Approved sequence', 'Excluded'}, 'Missing or unexpected scope fields')
    start, end = map(time, fields['Window'].split(' through '))
    require(start < end, 'Invalid authorization window')
    require(fields['Approved scope'] == 'the training container of the fictional lab storage account', 'Unsupported fictional container boundary')
    require(fields['Approved sequence'] == 'baseline read check, temporary container-level Storage Blob Data Reader grant, read, removal of only that grant, read retest.', 'Sequence authorization differs')
    require(fields['Excluded'] == 'any other user, container, account, credential, policy or network change.', 'Exclusions differ')
    require(fields['Approved object'].endswith('; synthetic only'), 'Missing synthetic-only boundary')
    return fields, start, end


def check():
    approval, start, end = authorization()
    grant, remove = json.loads((ROOT / 'activity-export.json').read_text())
    role = json.loads((ROOT / 'role-snapshot.json').read_text())
    before, success, after = rows('blob-requests.csv')
    absent_before, absent_after = rows('assignment-boundaries.csv')
    timeline = [before, absent_before, grant, role, success, remove, absent_after, after]
    require([r['evidence'] for r in timeline] == ['E7','E8','E1','E2','E3','E4','E9','E5'], 'Unexpected evidence order or identity')
    times = [time(r['time_utc']) for r in timeline]
    require(all(a < b for a,b in zip(times,times[1:])), 'Unexpected event chronology')
    require(start <= times[0] and times[-1] <= end, 'Outside fictional approval window')
    require([r['operation'] for r in (grant,remove)] == ['roleAssignments/write','roleAssignments/delete'], 'Wrong control actions')
    require(all(r['caller']==approval['Controller'] and r['status']=='Succeeded' for r in (grant,remove)), 'Wrong actor or result')
    require(all(r['assignment']=='sample-A01' for r in (grant,role,remove,absent_before,absent_after)), 'Assignment mismatch')
    require(role['role']=='Storage Blob Data Reader' and role['principal']==approval['Test requester'] and role['container']=='training', 'Grant scope or role differs')
    require(all(r['status']=='not_present' and r['principal']==role['principal'] and r['container']==role['container'] for r in (absent_before,absent_after)), 'Wrong boundary observation')
    require(all((r['operation'],r['container'],r['blob'],r['requester'],r['authentication'])==('GetBlob',role['container'],approval['Approved object'].removesuffix('; synthetic only'),role['principal'],'OAuth') for r in (before,success,after)), 'Blob test was not for the same requester, object and auth path')
    require([r['http_status'] for r in (before,success,after)]==['403','200','403'], 'Unexpected tested-path outcomes')
    require(len({r['request'] for r in (before,success,after)})==3 and grant['correlation']!=remove['correlation'], 'Identifiers were conflated or reused')
    print('Fictional evidence checks passed: baseline denied, granted read succeeded, later tested path denied.')


if __name__ == '__main__':
    check()
