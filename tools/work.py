"""Repository commands for the BMad file store. Run from any working directory."""
import argparse
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath

import yaml

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / '_bmad-output'
BM = ROOT / 'tools/bmad'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(*args, payload=None):
    p = subprocess.run(args, cwd=ROOT, text=True, input=payload, capture_output=True)
    require(p.returncode == 0, (p.stderr or p.stdout).strip() or str(args))
    return p.stdout


def tickets(command, folder, *args, item=None):
    return json.loads(run(sys.executable, '-B', BM/'tickets.py', '--no-workspace',
                          '--project-root', ROOT, command, folder, *args,
                          payload=json.dumps(item) if item else None))


def initiatives():
    return {p.name.removeprefix('initiative-'):p for p in sorted(STORE.glob('initiative-*'))
            if p.is_dir()}


def resolve(key):
    name, _, ref = key.partition(':')
    folder = initiatives().get(name)
    require(folder and ref, 'Use initiative:epic.ticket, for example hearing:1.3')
    return folder, ref


def add(args):
    folder, number = resolve(args.epic)
    index = tomllib.loads((folder/'tickets/tickets.toml').read_text())
    epic = next((e for e in index['epic'] if str(e['id']) == number), None)
    require(epic, 'Select an existing epic by number')
    path = folder/'tickets'/epic['slug']
    trace = tickets('trace', path)
    require(set(args.covers) <= set(trace['declared_ids']), 'Declare the requirement in the epic first')
    require(all(s.strip() for s in [args.title, args.outcome, args.verify]), 'Missing planning fields')
    item = dict(type=args.kind, title=args.title, description=args.outcome, verify=args.verify,
                covers=args.covers, risk=args.risk, refine=False,
                after=[int(s) if s.isdecimal() else s for s in args.after])
    parent, _ = document((path/(path.name+'.md')).read_text())
    new = tickets('add', path, item=item)
    # Upstream add handles IDs and dependencies. Copy the parent tracking
    # fields that are available in tickets.toml but absent from the add API.
    with (path/'tickets/tickets.toml').open('a') as f:
        for k in ('invariants','okrs'):
            f.write(f'{k} = {json.dumps(parent.get(k, []))}\n')
        context = [str((path/(path.name+'.md')).relative_to(ROOT).as_posix())]
        f.write(f'context = {json.dumps(context)}\n')
    print(folder.name.removeprefix('initiative-')+':'+new['ref'], args.title)


def valid_path(s):
    return (isinstance(s, str) and s.strip() and s not in ('.','..')
            and not PurePosixPath(s).is_absolute() and '..' not in PurePosixPath(s).parts
            and str(PurePosixPath(s)) == s and not any(c in s for c in '*?[]\\\n\r'))


def document(text):
    prefix, raw, body = text.split('---\n', 2)
    require(not prefix, 'Missing YAML frontmatter')
    return yaml.safe_load(raw), body


def start(args):
    folder, ref = resolve(args.ticket)
    require(all(map(valid_path, args.files)), 'Use literal repository-relative filenames')
    info = tickets('find', folder, ref)
    queue = tickets('next', folder)['ready_to_start']
    require(any(t['ref'] == ref for t in queue), 'Ticket is not ready. Check the board and prerequisites.')
    require(info.get('description') and info.get('verify') and info['covers'], 'Incomplete ticket')
    p = Path(tickets('mark', folder, ref, 'in-progress')['plan'])
    meta, body = document(p.read_text())
    meta.update({k:info[k] for k in ('covers','invariants','okrs','context')})
    meta['files'] = sorted(set(args.files))
    if not body.strip():
        body = f"\n# {info['title']}\n\n## Plan\n\n{info['description']}\n\n## Acceptance\n\n{info['verify']}\n"
    p.write_text('---\n'+yaml.safe_dump(meta, sort_keys=False, allow_unicode=True)+'---\n'+body)
    print(p.relative_to(ROOT))


def review(args):
    folder, ref = resolve(args.ticket)
    info = tickets('find', folder, ref)
    require(info['status']=='in-progress', 'Start this ticket before submitting it')
    p = Path(info['plan'])
    meta, _ = document(p.read_text())
    require(meta.get('files') and args.evidence.strip(), 'Scope and evidence are required')
    p.write_text(p.read_text().rstrip()+'\n\n## Evidence\n\n'+args.evidence.strip()+'\n')
    tickets('mark', folder, ref, 'in-review')
    print(args.ticket, 'submitted for review')


def board():
    for name,folder in initiatives().items():
        queue = tickets('next',folder)
        ready = {t['ref'] for t in queue['ready_to_start']}
        waiting = {t['ref'] for t in queue['blocked']}
        for t in tickets('status',folder)['tickets']:
            state = 'ready' if t['ref'] in ready else t['state']
            if t['ref'] in waiting:
                state = 'waiting'
            key = name+':'+t['ref']
            print(f"{key:<22} {state:<12} {t['title']}")


def plans():
    """Reject orphaned or ambiguous plans, including those outside the epic index."""
    roots = initiatives()
    require({'hearing','repository'} <= roots.keys(), 'Missing a baseline initiative')
    known = set()
    for name,folder in roots.items():
        status = tickets('status',folder)
        require(not status.get('problems'), str(status.get('problems')))
        trace = tickets('trace',folder)
        require(trace['clean'], json.dumps(trace,indent=2))
        lint = json.loads(run(sys.executable, '-B', BM/'spec_lint.py', folder))
        require(not lint['findings'],str(lint['findings']))
        key = {(t['epic'], t['id']):t for t in status['tickets']}
        for spec in folder.glob('tickets/epic-*/tickets/tickets.toml'):
            epic = spec.parents[1].name
            for entry in tomllib.loads(spec.read_text())['entry']:
                require((epic,entry['id']) in key and entry.get('covers') and
                        all(entry.get(k,'').strip() for k in ['title','description','verify']),
                        f'Incomplete or unindexed entry in {spec}')
        for p in folder.glob('tickets/epic-*/tickets/*-plan.md'):
            meta, body = document(p.read_text())
            k = (p.parents[1].name, meta['ticket'])
            require(k in key and meta['status']==key[k]['status'],f'Orphan or inconsistent plan {p}')
            known.add(p)
            yield p, meta, body
        print(f"{name}: {len(key)} tickets, coverage and specifications verified")
    require(set(STORE.rglob('*-plan.md'))==known, 'Plan outside the indexed ticket tree')


def changed_files(base):
    revision = run('git','rev-parse','--verify','--end-of-options',base+'^{commit}').strip()
    names = run('git','diff','--no-renames','--name-only','-z',revision,'--')
    names += run('git','ls-files','-z','--others','--exclude-standard')
    return revision, set(names.split('\0'))-{''}


def scope(base, records):
    rev, changed = changed_files(base)
    # Only the BMad tree's own record files can change in a planning-only commit.
    admin = re.compile(r'_bmad-output/initiative-[\w-]+/(?:initiative-[\w-]+\.md|tickets/(?:tickets\.toml|epic-[\w-]+/(?:epic-[\w-]+\.md|tickets/(?:tickets\.toml|(?:story|spike|bug)-[\w-]+\.md))))')
    needed = {f for f in changed if not admin.fullmatch(f)}
    covered = set()
    for path, meta, body in records:
        rel = path.relative_to(ROOT).as_posix()
        if rel not in changed or meta['status'] not in ('in-review','done','built'):
            continue
        files = meta.get('files',[])
        evidence = body.rpartition('\n## Evidence\n')[2].strip()
        if not files:
            continue
        require(isinstance(files,list) and all(map(valid_path,files)), f'Invalid scope in {rel}')
        require(evidence and '## Acceptance' in body and '## Plan' in body, f'Incomplete review in {rel}')
        if run('git','ls-tree',rev,'--',rel):
            old = run('git','show',rev+':'+rel)
            if old.rpartition('\n## Evidence\n')[2].strip() == evidence:
                continue
        covered.update(files)
    missing = sorted(needed-covered)
    require(not missing, 'Files without an updated BMad review record: '+', '.join(missing))
    print(f'{len(needed)} changed files covered by updated plans')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command',required=True)
    commands.add_parser('board')
    p = commands.add_parser('plan')
    p.add_argument('epic',help='initiative:epic, for example repository:1')
    p.add_argument('--kind',choices=['story','spike','bug'],default='story')
    p.add_argument('--risk',choices=['low','medium','high'],default='medium')
    for flag in ('title','outcome','verify'):
        p.add_argument('--'+flag,required=True)
    p.add_argument('--covers',nargs='+',required=True)
    p.add_argument('--after',nargs='*',default=[])
    p = commands.add_parser('start')
    p.add_argument('ticket')
    p.add_argument('files',nargs='+')
    p = commands.add_parser('review')
    p.add_argument('ticket')
    p.add_argument('--evidence',required=True)
    p = commands.add_parser('check')
    p.add_argument('--base',help='Compare committed and working changes to a Git revision')
    args = parser.parse_args()
    if args.command == 'check':
        records = list(plans())
        if args.base:
            scope(args.base,records)
    elif args.command == 'board':
        board()
    else:
        {'plan':add,'start':start,'review':review}[args.command](args)


if __name__=='__main__':
    try:
        main()
    except (ValueError, KeyError, OSError, yaml.YAMLError) as exc:
        sys.exit(str(exc))
