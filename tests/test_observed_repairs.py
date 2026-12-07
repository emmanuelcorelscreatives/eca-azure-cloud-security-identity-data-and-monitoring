"""Offline student regressions; mock az and network commands, no Azure calls."""
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / 'modules'
SUB = '11111111-2222-3333-4444-555555555555'
ACCOUNT = f'/subscriptions/{SUB}/resourceGroups/rg-training/providers/Microsoft.Storage/storageAccounts/trainingstore'
CONTAINER = ACCOUNT + '/blobServices/default/containers/training'


def command(*args, **kwargs):
    return subprocess.run(args, text=True, capture_output=True, timeout=10, **kwargs)


def one(pattern):
    return next(MOD.glob(pattern)).read_text(encoding='utf-8')


class ObservedRepairs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.bin = self.tmp / 'bin'
        self.bin.mkdir()
        self.log = self.tmp / 'mock.jsonl'
        # Allow only explicit local command binaries, not the ambient PATH.
        for name in ['awk', 'date', 'mkdir', 'mktemp', 'cat', 'sha256sum']:
            (self.bin / name).symlink_to(shutil.which(name))
        self.env = {'HOME': tmp.name, 'TMPDIR': tmp.name, 'PATH': str(self.bin),
                    'MOCK_LOG': str(self.log), 'SUB': SUB}

    def mock(self, name, body):
        path = self.bin / name
        path.write_text(f'#!{sys.executable}\nimport json, os, sys\nfrom pathlib import Path\na=sys.argv[1:]\n'+body)
        path.chmod(0o700)

    def test_authorization_and_evidence_regressions(self):
        d = self.tmp / 'case'
        shutil.copytree(ROOT / 'practice/supplied-evidence', d)
        scope = d / 'exercise-scope.txt'
        original = scope.read_text()
        run = lambda: command(sys.executable, '-B', str(d / 'check_case.py'))
        self.assertEqual(run().returncode, 0)
        for old, new in [('2026-04-18', '2026-04-19'), ('controller-01', 'another-controller'),
                         ('test-user-01', 'another-reader'), ('the training container', 'some other container'),
                         ('dummy.txt', 'other.txt'), ('read retest', 'unrelated read'),
                         ('any other user', 'some other user'), ('; synthetic only', '')]:
            with self.subTest(field=old):
                self.assertIn(old, original)
                scope.write_text(original.replace(old, new))
                self.assertNotEqual(run().returncode, 0)
        scope.write_text(original + 'Controller: another-controller\n')
        self.assertNotEqual(run().returncode, 0)
        scope.unlink()
        self.assertNotEqual(run().returncode, 0)
        scope.write_text(original)
        p = d / 'blob-requests.csv'
        p.write_text(p.read_text().replace('test-user-01', 'other-user'))
        self.assertNotEqual(run().returncode, 0)

    def test_nested_remote_key_keeps_fixed_private_local_path(self):
        self.mock('getent', 'print("192.0.2.1 STREAM example")\n')
        self.mock('ip', 'print("mock route")\n')
        self.mock('curl', 'print("mock HTTP 403")\n')
        self.mock('az', '''
if a[:2] == ['account','show']:
    print('mock-user')
else:
    assert a[:3] == ['storage','blob','download']
    assert a[a.index('--name')+1] == 'folder/dummy.txt'
    assert a[a.index('--auth-mode')+1] == 'login'
    output = Path(a[a.index('--file')+1])
    assert output.name == 'dummy-download.bin' and output.parent.is_dir()
    assert output.parent.stat().st_mode & 0o777 == 0o700
    output.write_text('fictional dummy data')
    Path(os.environ['MOCK_LOG']).write_text(str(output))
''')
        text = one('05/lessons/30*/resources/02*')
        code = text[text.index('read -rp'):text.index('Only if the DNS')]
        code += text[text.index('ip="$('):text.index('The private download')]
        result = command('/bin/bash', '-e', '-c', code, env=self.env,
                         input='trainingstore\ntraining\nfolder/dummy.txt\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        file = Path(self.log.read_text())
        self.assertEqual(file.read_text(), 'fictional dummy data')
        self.assertEqual(stat.S_IMODE(file.stat().st_mode), 0o600)

    def test_collection_exact_container_and_failure_boundaries(self):
        self.mock('az', '''
with open(os.environ['MOCK_LOG'], 'a') as f: f.write(json.dumps(a)+'\\n')
if a == ['account','show','--query','id','--output','tsv']:
    print(os.environ.get('SELECTED_SUB',os.environ['SUB']))
else:
    if 'containers/training' in ' '.join(a) and os.environ.get('FAIL_CONTAINER'):
        sys.exit(17)
    print('[]')
''')
        script = one('10/lessons/57*/practice/*.sh')
        wrapped = one('10/lessons/57*/resources/02*')
        self.assertIn(script[script.index('set -euo'):], wrapped)
        self.assertEqual(command('/bin/bash', '-n', '-c', script).returncode, 0)
        d = self.tmp / 'evidence-57'
        for placeholder, value in [('<your-resource-group>', 'rg-training'), ('<workspace-guid>', SUB),
                                   ('<start-utc-YYYY-MM-DDTHH:MM:SSZ>', '2026-04-18T14:00:00Z'),
                                   ('<end-utc-YYYY-MM-DDTHH:MM:SSZ>', '2026-04-18T14:20:00Z'),
                                   ('<storage-account-resource-id-without-trailing-slash>', ACCOUNT)]:
            script = script.replace(placeholder, value)
        run = lambda code, **env: command('/bin/bash', '-c', code, env=dict(self.env, **env))
        self.assertEqual(run(script).returncode, 2)
        self.assertFalse(d.exists() or self.log.exists())
        script = script.replace('<approved-container-resource-id>', CONTAINER)
        self.assertEqual(run(script, SELECTED_SUB='wrong-subscription').returncode, 2)
        self.assertFalse(d.exists())
        fail = run(script, FAIL_CONTAINER='1')
        self.assertEqual(fail.returncode, 17, fail.stderr)
        self.assertFalse((d / 'container-roles-captured-at-utc.txt').exists())
        self.assertFalse((d / 'sha256.txt').exists())
        before = {p.name: p.read_bytes() for p in d.iterdir()}
        self.assertNotEqual(run(script).returncode, 0)
        self.assertEqual({p.name: p.read_bytes() for p in d.iterdir()}, before)
        shutil.rmtree(d)
        ok = run(script)
        self.assertEqual(ok.returncode, 0, ok.stderr)
        calls = [json.loads(line) for line in self.log.read_text().splitlines()]
        expected = ['role','assignment','list','--subscription', SUB,'--scope', CONTAINER,
                    '--include-inherited','--all','--output','json']
        self.assertIn(expected, calls)
        self.assertIn('container-role-assignments.json', (d / 'sha256.txt').read_text())
        query = (d / 'storage-query.kql').read_text()
        self.assertIn(f"_ResourceId =~ '{ACCOUNT}'", query)
        self.assertIn(f"startswith strcat('{ACCOUNT}', '/')", query)

    def test_timeline_static_scope_contract_not_kql_runtime(self):
        text = one('08/lessons/47*/resources/01*')
        activity = text.split('    AzureActivity\n')[1].split('),\n(')[0]
        signins = text.split('    SigninLogs\n')[1].split('),\n(')[0]
        blobs = text.split('    StorageBlobLogs\n')[1]
        for leg in (activity, signins, blobs):
            self.assertIn('where TimeGenerated between (WindowStart .. WindowEnd)', leg)
        self.assertIn('_ResourceId =~ LabGroupId or _ResourceId startswith strcat(LabGroupId, "/")', activity)
        self.assertIn('where UserId =~ TestUserObjectId', signins)
        self.assertIn('_ResourceId =~ StorageId or _ResourceId startswith strcat(StorageId, "/")', blobs)
        self.assertIn('parse_url(Uri).Path', blobs)
        self.assertNotIn('tostring(Uri)', blobs)


if __name__ == '__main__':
    unittest.main(verbosity=2)
