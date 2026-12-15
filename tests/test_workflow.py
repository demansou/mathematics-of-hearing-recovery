"""Regression tests run against a disposable Git repository, never the live board."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools.verify import ROOT, audit
from tools.work import valid_path


class Verification(unittest.TestCase):
    def test_only_literal_scope(self):
        self.assertTrue(valid_path('docs/research.md'))
        for bad in ['..','../outside','/tmp/example','**','docs/*','docs/../README.md','', 'doc\\bad']:
            self.assertFalse(valid_path(bad))

    def test_reject_incomplete_or_admitted_audit(self):
        names=[f'thm{i}' for i in range(51)]
        report=''.join(f"'{n}' depends on axioms: [propext]\n" for n in names)
        audit(report,names)
        for invalid in [report.replace('propext','sorryAx',1),report.replace('propext','localAxiom',1),
                        report.split('\n',1)[1]]:
            with self.assertRaises(ValueError):
                audit(invalid,names)


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cwd=Path(tmp.name)
        for directory in ['tools','_bmad-output','hypotheses','docs']:
            shutil.copytree(ROOT/directory,self.cwd/directory,ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy(ROOT/'README.md',self.cwd)
        self.git('init','-q')
        self.commit()

    def git(self,*args):
        subprocess.run(['git',*args],cwd=self.cwd,check=True,capture_output=True)

    def commit(self):
        self.git('add','.')
        self.git('-c','user.email=test@example.invalid','-c','user.name=Test','commit','-qm','fixture')

    def work(self,*args,ok=True):
        p=subprocess.run([sys.executable,'-B','tools/work.py',*args],cwd=self.cwd,
                         capture_output=True,text=True)
        self.assertEqual(p.returncode==0,ok,p.stderr+p.stdout)
        return p.stdout if ok else p.stderr

    def create(self, *extra):
        return self.work('plan','repository:1','--title','Temporary documentation change',
                         '--outcome','Clarify an instruction','--verify','Read the amended section',
                         '--covers','E01-REQ-02',*extra).split()[0]

    def test_ticket_lifecycle_and_stale_plan(self):
        ref=self.create()
        dep=self.create('--after',ref.split('.')[1])
        self.work('start',dep,'README.md',ok=False)
        self.work('start',ref,'README.md')
        (self.cwd/'README.md').write_text('Clarified')
        self.assertIn('README.md',self.work('check','--base','HEAD',ok=False))
        self.work('review',ref,'--evidence','Checked the description against the board.')
        self.work('check','--base','HEAD')
        self.commit()
        (self.cwd/'README.md').write_text('Another change')
        self.assertIn('README.md',self.work('check','--base','HEAD',ok=False))

    def test_unplanned_untracked_and_deleted_files(self):
        (self.cwd/'README.md').unlink()
        (self.cwd/'surprise.md').write_text('x')
        failed=self.work('check','--base','HEAD',ok=False)
        self.assertIn('README.md',failed)
        self.assertIn('surprise.md',failed)

    def test_invalid_requirement_is_rejected(self):
        self.work('plan','hearing:1','--title','Bad','--outcome','Bad','--verify','Check',
                  '--covers','E01-REQ-9999',ok=False)
        self.git('diff','--exit-code')

    def test_missing_plan_context(self):
        (self.cwd/'hypotheses/evidence.md').unlink()
        self.assertIn('missing_context',self.work('check',ok=False))
