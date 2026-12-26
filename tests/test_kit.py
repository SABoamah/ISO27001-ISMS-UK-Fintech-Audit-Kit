import unittest,tempfile,shutil,subprocess,sys,re
from pathlib import Path
from tools.validate import validate,ROOT,read

class AuditTests(unittest.TestCase):
    def setUp(self):
        folder=tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root=Path(folder.name)
        self.docs=self.root/'docs'
        shutil.copytree(ROOT/'docs',self.docs)

    def test_trace(self):
        self.assertIn('93 controls',validate(self.root))

    def test_missing_control(self):
        path=self.docs/'07-soa.csv'
        path.write_bytes(path.read_bytes().replace(b'A.5.1,',b'A.9.9,'))
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_wrong_score(self):
        path=self.docs/'05-risks.csv'
        path.write_bytes(path.read_bytes().replace(b',20,',b',19,',1))
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_sample(self):
        rows=read(self.docs,'admin-review')
        self.assertEqual([r['Identity'] for r in rows if r['Signed review']=='No'],['ID11','ID12'])

    def test_links(self):
        for doc in [ROOT/'README.md',*self.docs.glob('*.md')]:
            for link in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
                if not link.startswith('https:'):
                    self.assertTrue((doc.parent/link).exists(),link)

    def test_import(self):
        cmd=[sys.executable,str(ROOT/'tools/import_findings.py'),str(ROOT/'examples/sample-findings.csv'),'--kit',str(self.root),'--append']
        subprocess.run(cmd,check=True,capture_output=True)
        self.assertIn('6 findings',validate(self.root))
        self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
        self.assertIn('6 findings',validate(self.root))
