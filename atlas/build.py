"""Rebuild the atlas from public OpenAlex records and the JCI Insight workbook."""
import json, re, html, unicodedata, csv, hashlib, sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
import openpyxl

folder = Path(sys.argv[1])
root = 'W3094766103'
original = set(json.loads(Path('../research/snapshot.json').read_text())['records'])
pool, searches, topics = {}, defaultdict(list), set()

def short(x):
    return x.rsplit('/',1)[-1]

for f in sorted(folder.glob('q[0-9]*.json')) + sorted(folder.glob('meta[0-9]*.json')):
    for row in json.loads(f.read_text())['results']:
        k = short(row['id'])
        pool[k] = row
        if f.name.startswith('q'):
            searches[k].append(int(f.stem[1:]))
        else:
            topics.add(k)
assert original <= topics

def clean(s):
    return re.sub(r'\s+', ' ', re.sub('<[^>]*>', '', html.unescape(s or ''))).strip()

def searchable(x):
    inv = x['abstract_inverted_index'] or {}
    words = sorted((pos,w) for w,places in inv.items() for pos in places)
    s = clean(x['title'])+' '+clean(' '.join(w for _,w in words))
    return re.sub('[‐‑–−—]', '-', unicodedata.normalize('NFKC', s).lower())

patterns = {
    'Hearing': r'hearing|cochle|auditory|deaf|tinnitus|inner ear|otoacoustic|ototoxi',
    'Myelin': r'myelin|schwann|heminod|oligodendro|node[s]? of ranvier',
    'Synapses': r'synap|afferent nerve',
    'Oxygen & blood': r'hypoxi|erythrocy|red blood|sickle cell|ischemi|ischaemi',
    'Receptors': r'receptor|gpcr|ligand|agonist',
    'Lung': r'pulmon|\blung|alveol|airway|bronchi|asthma',
    'Kidney': r'kidney|\brenal|nephro',
    'Gut': r'intestin|colitis|bowel|\bcolon\b|\bgut\b',
    'Bladder': r'bladder',
    'Skin': r'\bskin|epiderm|keratinocy|dermatitis|cutaneous',
    'Bone': r'\bbone\b(?![ -]marrow)|osteobla|osteocla|osteopor|fracture',
    'Heart': r'cardiac|heart|myocardi|coronary',
    'Cancer': r'tumou?r|cancer|carcinoma|melanoma|leukemia'}
markers = {
    'A₂B': r'\badora\s*2\s*b\b|^(?=.*adenosine).*\ba\s*2\s*b\s*(?:ar|r)?\b',
    'ADA': r'\badenosine deaminase\b(?! (?:acting|that act|rna|specific))|\bpeg[ -]?ada\b',
    'BAY 60-6583': r'\bbay[ -]*60[ -]*6583\b',
    'PSB-1115': r'\bpsb[ -]*1115\b',
    'TGF-β1': r'tgf[ -]?(?:β|beta)[ -]?1|transforming growth factor[ -]?(?:β|beta)[ -]?1',
    'NECA': r'\bneca\b^(?=.*adenosine)|adenosine.*\bneca\b'}
refs = {k:set(map(short,x['referenced_works']))-{k} for k,x in pool.items()}
records = {}
for k,x in sorted(pool.items()):
    s = searchable(x)
    m = [label for label,p in markers.items() if re.search(p,s)]
    if k not in topics:
        # OpenAlex attaches an unrelated lymphocyte abstract to a hepatitis review.
        if k=='W2012205832' or len(s)>5000: continue
        if x['type'] not in ('article','review','preprint','dissertation'): continue
        if not set(m)-{'TGF-β1'}: continue
    t = [label for label,p in patterns.items() if re.search(p,s)]
    records[k] = dict(title=clean(x['title']) or k,year=x['publication_year'],doi=x['doi'],
        group='original' if k in original else 'citation' if k in topics else 'molecule',
        tags=t, mol=m, queries=searches[k], abstract=bool(x['abstract_inverted_index']),
        n=len(refs[k]), shared=sorted(refs[k] & refs[root]))
ids=set(records)
back=defaultdict(set)
for k,d in records.items():
    d['out']=sorted(refs[k] & ids)
    for j in d['out']: back[j].add(k)
for k,d in records.items():
    links=(refs[k]|back[k]) & topics
    d['distant']=bool(k not in topics and not links and d['n'] and d['abstract']
        and not {'Hearing','Myelin'}.intersection(d['tags']))
assert all(b in records[a]['out'] for a,b in [
    (root,'W2587964467'),('W3124931716','W2587964467'),
    ('W4401811806','W3124931716'),('W4401811806','W2587964467'),
    ('W4417361533','W2587964467'),('W4401134603',root)])
assert records['W2791846524']['distant']
assert all({'BAY 60-6583','PSB-1115'} <= set(records[k]['mol']) for k in ['W4392611979','W1979191748'])

book=folder/'sd.xlsx'
assert hashlib.sha256(book.read_bytes()).hexdigest()=='9522b2776c7b93420324023eb51fd4c6afd6e1b71d98989ebe029221e40d1c72'
sheet=openpyxl.load_workbook(book,data_only=True).worksheets[0]
assert sheet['D82'].value=='Wildtype' and sheet['V82'].value=='CMT1A'
means=[]
for i in range(7):
    freq=sheet[i+83][2].value
    entry=[freq]
    for start in (83,97,104):
        row=sheet[start+i]
        assert freq==row[2].value
        for cells in (row[3:21],row[21:29]):
            values=[c.value for c in cells if c.value is not None]
            entry.extend([len(values),mean(values)])
    assert entry[6]>entry[8] and entry[10]<entry[12]
    means.append(entry)
with open('abr.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['kHz']+[v+'_'+g+'_'+stat for v in ('threshold_dBSPL','amplitude_uV','latency_ms')
                          for g in ('WT','CMT1A') for stat in ('n','mean')])
    w.writerows(means)
data=json.dumps(dict(records=records,abr=means),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
print(Counter(d['group'] for d in records.values()),'edges',sum(len(d['out']) for d in records.values()))
print('distant',sum(d['distant'] for d in records.values()),Counter(m for d in records.values() if d['distant'] for m in d['mol']))
print('matches',Counter(m for d in records.values() for m in d['mol']))
print('topics',Counter(t for d in records.values() for t in d['tags']))
page=Path('atlas.html')
if page.exists():
    before, rest=page.read_text().split('<script id="data" type="application/json">')
    after=rest.split('</script>',1)[1]
    page.write_text(before+'<script id="data" type="application/json">'+data+'</script>'+after)
else:
    page.write_text('<script id="data" type="application/json">'+data+'</script>\n')
