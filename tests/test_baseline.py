import sys,unittest,tempfile,json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
import source_ops as s

class Checks(unittest.TestCase):
    def test_manifests(self):
        self.assertEqual(len(s.rows()),3)
        for row in s.rows():
            self.assertEqual(len(row['commit']),40)
            for n,h in row['licenses'].items():
                self.assertEqual(s.filehash(root/'licenses'/row['name']/n),h)
        self.assertEqual(sum(x=='PASS' for x in s.deps().values()),4)

    def test_urls(self):
        self.assertRaises(ValueError,s.valid_url,'https://test@github.com/o/repo.git')
        for row in s.rows():
            s.valid_url(row['private'])
            s.valid_url(row['upstream'])

    def test_links(self):
        for p in root.rglob('*.md'):
            if '.git' in p.parts:continue
            for ref in re.findall(r'\]\(([^)\s]+)\)',p.read_text(encoding='utf8')):
                if ref.startswith(('https://','http://','mailto:','#')):continue
                self.assertTrue((p.parent/ref.split('#')[0]).exists(),(str(p),ref))

    def test_git_restore(self):
        with tempfile.TemporaryDirectory() as t:
            r=Path(t)/'origin'
            dest=Path(t)/'backup'
            s.git(None,'init','-q','-b','main',str(r))
            (r/'README').write_bytes(b'unit')
            s.git(r,'add','README')
            s.git(r,'-c','user.name=Test','-c','user.email=test@example.invalid','commit','-q','-m','test')
            row={'name':'sample','licenses':{'README':s.filehash(r/'README')},'commit':s.git(r,'rev-parse','HEAD'),'tree':s.git(r,'rev-parse','HEAD^{tree}')}
            s.backup(r,dest,row)
            self.assertEqual(s.restore_check(dest,row)['commit'],row['commit'])
            self.assertRaises(ValueError,s.backup,r,dest,row)
            (dest/'sample.bundle').write_bytes(b'bad')
            self.assertRaises(ValueError,s.restore_check,dest,row)
            self.assertRaises(ValueError,s.check,r,dict(row,tree='bad'))


    def test_import_refs(self):
        import audit_refs as audit
        refs={row['name']:audit.reference(row) for row in s.rows()}
        self.assertEqual([len(refs[x]) for x in ('ArcReel','ComfyUI','WanGP')],[151,1032,24])
        self.assertEqual(refs['ArcReel']['refs/heads/main'],'5a538e531d12d79f82242499576a2831e74541c4')
        self.assertEqual(s.filehash(root/'docs/acceptance/ArcReel-s0-delta.bundle'),'f7decb2cc5023a9f5a85aef3d2379f607ea927f5b5e5d70dc73f8f6afc879c3e')
        self.assertFalse(audit.compare(refs['WanGP'],{})['ok'])
        self.assertFalse(audit.compare({'a':'x'},{'a':'y'})['ok'])
        self.assertTrue(audit.compare({'a':'x'},{'a':'x','b':'y'})['ok'])
