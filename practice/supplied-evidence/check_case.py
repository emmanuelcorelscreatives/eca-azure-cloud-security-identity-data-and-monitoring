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


def check():
    grant, remove = json.loads((ROOT / 'activity-export.json').read_text())
    role = json.loads((ROOT / 'role-snapshot.json').read_text())
    before, success, after = rows('blob-requests.csv')
    absent_before, absent_after = rows('assignment-boundaries.csv')
    timeline = [before, absent_before, grant, role, success, remove, absent_after, after]
    require([r['evidence'] for r in timeline] == ['E7','E8','E1','E2','E3','E4','E9','E5'], 'Unexpected evidence order or identity')
    times = [time(r['time_utc']) for r in timeline]
    require(all(a < b for a,b in zip(times,times[1:])), 'Unexpected event chronology')
    start,end=map(time,('2026-04-18T14:00:00Z','2026-04-18T14:20:00Z'))
    require(start <= times[0] and times[-1] <= end, 'Outside fictional approval window')
    require([r['operation'] for r in (grant,remove)] == ['roleAssignments/write','roleAssignments/delete'], 'Wrong control actions')
    require(all(r['caller']=='controller-01' and r['status']=='Succeeded' for r in (grant,remove)), 'Wrong actor or result')
    require(all(r['assignment']=='sample-A01' for r in (grant,role,remove,absent_before,absent_after)), 'Assignment mismatch')
    require(role['role']=='Storage Blob Data Reader' and role['principal']=='test-user-01' and role['container']=='training', 'Grant scope or role differs')
    require(all(r['status']=='not_present' and r['principal']==role['principal'] and r['container']==role['container'] for r in (absent_before,absent_after)), 'Wrong boundary observation')
    require(all((r['operation'],r['container'],r['blob'],r['requester'],r['authentication'])==('GetBlob',role['container'],'dummy.txt',role['principal'],'OAuth') for r in (before,success,after)), 'Blob test was not for the same requester, object and auth path')
    require([r['http_status'] for r in (before,success,after)]==['403','200','403'], 'Unexpected tested-path outcomes')
    require(len({r['request'] for r in (before,success,after)})==3 and grant['correlation']!=remove['correlation'], 'Identifiers were conflated or reused')
    print('Fictional evidence checks passed: baseline denied, granted read succeeded, later tested path denied.')


if __name__ == '__main__':
    check()
