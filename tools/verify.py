"""Non-destructive project checks. Network access is needed only for uncached Lean dependencies."""
import argparse
import csv
import hashlib
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
BASE = '568c1d0c85f2ae6f4e312bad7bf4cd5855652d3e'
MANIFEST = 'ceca420ec35dd8da55a6e33987e01357debb89b7cd7a2786b10a2787420241fd'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def baseline():
    p = ROOT / 'docs/baseline.csv'
    require(hashlib.sha256(p.read_bytes()).hexdigest() == MANIFEST, 'Historical inventory changed')
    with p.open() as f:
        inventory = {row['path']:row for row in csv.DictReader(f)}
    require(len(inventory)==62,'Incomplete adoption inventory')
    # Archives and shallow clones may lack the historical commit.
    have_base = subprocess.run(['git','cat-file','-e',BASE+'^{commit}'],cwd=ROOT,
                               stderr=subprocess.DEVNULL).returncode == 0
    if have_base:
        lines = subprocess.check_output(['git','ls-tree','-r',BASE],cwd=ROOT,text=True).splitlines()
        require(len(lines)==len(inventory),'Unexpected baseline tree')
        for line in lines:
            meta,path = line.split('\t')
            blob = meta.split()[-1]
            data = subprocess.check_output(['git','cat-file','blob',blob],cwd=ROOT)
            row = inventory[path]
            require((row['git_blob'],row['bytes'],row['sha256']) ==
                    (blob,str(len(data)),hashlib.sha256(data).hexdigest()),path)
    print('Baseline verified:', '62 original Git objects' if have_base else 'pinned manifest only (no historical commit)')
    vendor = ROOT/'tools/bmad'
    for filename in ['tickets.py','spec_lint.py','frontmatter.py']:
        digest = hashlib.sha256((vendor/filename).read_bytes()).hexdigest()
        require(f'{digest}  {filename}' in (vendor/'README.md').read_text(),filename+' differs from vendor pin')


def links():
    docs = [ROOT/'README.md',ROOT/'CONTRIBUTING.md',ROOT/'AGENTS.md',ROOT/'CHANGELOG.md']
    for directory in ('docs','lean','research','atlas','hypotheses','_bmad-output'):
        docs.extend(p for p in (ROOT/directory).rglob('*.md') if '.lake' not in p.parts)
    for p in docs:
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if '://' in link or link.startswith('mailto:'):
                continue
            file,_,_ = link.partition('#')
            target = (p.parent/file).resolve() if file else p
            require(target.is_relative_to(ROOT) and target.exists(),f'{p.name}: broken link {link}')
    print(f'Checked local file targets in {len(docs)} guides and plans')


def simulate():
    # Matplotlib PDF metadata varies across hosts. Compare numerical outputs instead.
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable,'-B',ROOT/'analysis.py'],cwd=tmp,check=True,
                       env=dict(os.environ,MPLCONFIGDIR=tmp))
        with (ROOT/'trajectories.csv').open() as stored, (Path(tmp)/'trajectories.csv').open() as actual:
            old,new=csv.reader(stored),csv.reader(actual)
            require(next(old)==next(new),'Trajectory header')
            for i,(a,b) in enumerate(zip(old,new,strict=True),2):
                require(a[0]==b[0] and len(a)==len(b)==4 and
                        all(math.isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-12)
                            for x,y in zip(a[1:],b[1:])),f'Trajectory row {i}')


def data():
    require(__debug__, 'Run without Python optimizations. Source checks use assertions.')
    baseline()
    links()
    subprocess.run(['node','verify.mjs'],cwd=ROOT/'research',check=True)
    for path in ['atlas/verify.py','hypotheses/check.py','hypotheses/decisions.py']:
        p = ROOT/path
        subprocess.run([sys.executable,'-B',p.name],cwd=p.parent,check=True)
    simulate()


def audit(report, expected):
    require(len(expected)>=51 and len(set(expected))==len(expected),'Empty, reduced or duplicate audit')
    allowed={'propext','Classical.choice','Quot.sound'}
    found=[]
    for line in report.splitlines():
        m=re.fullmatch(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",line)
        require(m is not None,f'Unexpected Lean output: {line}')
        if m[2]:
            require(set(m[2].split(', '))<=allowed,f'Unexpected axiom: {line}')
        found.append(m[1])
    require(found==expected,'Audit output differs from the declared theorems')


def proofs():
    lean = ROOT/'lean'
    subprocess.run(['lake','--wfail','build'],cwd=lean,check=True)
    expected=re.findall(r'^#print axioms (\S+)$',(lean/'Audit.lean').read_text(),re.M)
    result=subprocess.run(['lake','env','lean','Audit.lean'],cwd=lean,text=True,stdout=subprocess.PIPE)
    print(result.stdout,end='')
    result.check_returncode()
    audit(result.stdout,expected)
    print(f'{len(expected)} audited results, only permitted foundations')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', choices=['data','proofs'])
    try:
        {'data':data,'proofs':proofs}[parser.parse_args().target]()
    except (ValueError, subprocess.CalledProcessError, OSError) as exc:
        sys.exit(str(exc))
