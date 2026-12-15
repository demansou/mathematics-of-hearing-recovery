"""Offline consistency checks for the published atlas. Run with assertions enabled."""
from collections import Counter
import csv, json
from pathlib import Path
from math import isclose

text = Path("atlas.html").read_text()
data = json.loads(text.split('<script id="data" type="application/json">')[1].split('</script>')[0])
r = data["records"]
seed = "W3094766103"
assert Counter(x['group'] for x in r.values()) == dict(original=301, citation=675, molecule=202)
assert sum(len(x['out']) for x in r.values()) == 7254
base = {i for i,x in r.items() if x['group'] != 'molecule'}
base_out = {j for i in base for j in r[i]['out']}
for i,x in r.items():
    cited = set(x['out'])
    assert i not in cited and cited <= r.keys()
    assert len(cited) == len(x['out']) <= x['n']
    assert len(x['shared']) <= min(x['n'], r[seed]['n'])
    assert set(x['shared']) & r.keys() == cited.intersection(r[seed]['out'])
    if i not in base:
        assert x['queries'] and set(x['mol']) - {'TGF-β1'}
    assert x['distant'] == (i not in base and i not in base_out and not cited & base and
                            x['n'] > 0 and x['abstract'] and not {'Hearing','Myelin'} & set(x['tags']))
distant = {i for i,x in r.items() if x['distant']}
assert len(distant)==23 and 'W1596509572' in distant
assert {i for i in distant if 'TGF-β1' in r[i]['mol']} == {'W2791846524','W2075529682'}
assert len(r['W3172663118']['shared'])==45
assert 'W2587964467' in set(r[seed]['out']) & set(r['W4401811806']['out'])
assert 'W3124931716' in r['W4401811806']['out']
assert r['W4401811806']['out'].count(seed)==0 and 'W4401811806' not in r[seed]['out']
for m,ids in [('PSB-1115',['W3172663118','W1596509572','W4392611979']),
              ('BAY 60-6583',['W4401134603','W4392611979'])]:
    assert all(m in r[i]['mol'] for i in ids)
rows = list(csv.reader(Path('abr.csv').read_text().splitlines()))
assert [[float(v) for v in row] for row in rows[1:]] == data['abr']
assert [x[0] for x in data['abr']] == [5.6,8,11.3,16,22.6,32,42.25]
for x in data['abr']:
    assert x[1::2] == [18,8,18,8]+([16,7] if x[0]==42.25 else [18,8])
    assert x[6]>x[8] and x[10]<x[12]
    if x[0]==16:
        assert isclose(x[4]-x[2],5/18) and isclose(x[12]-x[10],.095)
print("Verified snapshot relationships, distant set and seven frequency summaries.")
