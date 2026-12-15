"""Recheck H3–H6 decisions. Run with -B and assertions enabled."""
import argparse
import json
from pathlib import Path
from check import F, FREQ, HERE, csv, sha256

def omissions(path):
    from openpyxl import load_workbook
    assert sha256(path.read_bytes()).hexdigest() == '255c4b226291b487202f1674f9a147f7a911aadf4fb6f289f51e76a60e578a21'
    sheet = load_workbook(path, data_only=True)['Fig 1']
    assert sheet['B102'].value == 'control 6M' and sheet['B114'].value == 'eAdora2b-/- 6M'
    def trimmed(row):
        values = [F(str(c.value)) for c in row[1:6]]
        return [(sum(values)-x)/4 for x in values]
    for i, freq in enumerate(FREQ):
        a,b = sheet[i+103],sheet[i+115]
        assert a[0].value == b[0].value == freq+'KHz'
        loss = [x-y for x in trimmed(a) for y in trimmed(b)]
        yield [freq,str(min(loss)),str(max(loss)),str(sum(v<0 for v in loss))]

def budget(rows, scale):
    """Allow a separate amplitude adjustment at each frequency with one cap."""
    if scale <= 0:
        raise ValueError("Use a positive amplitude per millisecond scale")
    return max(scale*t-a for a,t in rows)

def shape(left, middle, right):
    """Ordered input levels. Each endpoint is a (lower, upper) interval."""
    if any(lo>hi for lo,hi in (left,middle,right)):
        raise ValueError("Reversed interval")
    if middle[1] <= left[0] and right[0] > middle[1]:
        return "model excluded"
    if middle[0] > max(left[1], right[1]):
        return "resolved peak"
    if left[1] < middle[0] and middle[1] < right[0]:
        return "rising segment"
    return "undecided"

def predict(y0,y1,y2):
    if y0 <= y1:
        return None
    ratio=(y1-y2)/(y0-y1)
    return y2+ratio*(y2-y1) if 0<ratio<1 else None

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--qiang",type=Path)
    parser.add_argument("--scale",type=F,help="Illustrative positive conversion factor for H3")
    args=parser.parse_args()
    with (HERE/'omissions.csv').open() as f:
        header,*omit=csv.reader(f)
    if args.qiang:
        assert list(omissions(args.qiang))==omit
    assert [int(x[3]) for x in omit]==[25,13,20,20]
    with (HERE/'contrasts.csv').open() as f:
        obs=[(F(r['loss']),F(r['delay_ms'])) for r in csv.DictReader(f) if r['case']=='deletion-6m']
    assert obs==[(F('-0.139662'),F('.056')),(F('-.021492'),F('.062')),
                 (F('-.081526'),F('.046')),(F('-.012470'),F('.046'))]
    (a,t),(b,u),*rest=obs
    assert all(t>v and a<x for x,v in rest)
    switch=(b-a)/(u-t)
    assert switch==F('19.695') and budget(obs,switch)==t*switch-a==u*switch-b
    if args.scale is not None:
        print("Required cap in workbook amplitude units",budget(obs,args.scale))
    print("H3. Amplitude omissions verified against", "workbook" if args.qiang else "frozen counts")
    text=(HERE.parent/'atlas/atlas.html').read_text()
    graph=json.loads(text.split('<script id="data" type="application/json">')[1].split('</script>')[0])['records']
    for tag,number,example in [('Lung',57,'W2050548922'),('Kidney',35,'W2083354663'),('Skin',5,'W4392611979')]:
        tagged={k for k,v in graph.items() if 'A₂B' in v['mol'] and tag in v['tags']}
        assert len(tagged)==number and example in tagged
    assert shape((5,6),(2,3),(4,6))=='model excluded'
    assert shape((3,4),(2,3),(4,6))=='model excluded'
    assert shape((1,2),(4,5),(2,3))=='resolved peak'
    assert shape((1,2),(2,4),(3,5))=='undecided'
    assert shape((1,2),(3,4),(5,6))=='rising segment'
    print("H4. Atlas tags and synthetic interval cases verified")
    assert {k for k,v in graph.items() if {'A₂B','TGF-β1'}<=set(v['mol'])}=={'W2075529682','W2791846524'}
    p,q,h,t,s=F('.5'),F('.5'),1,F('.4'),F('.8')
    def marker(x,m):
        return p*x+q*m-h*x*m
    assert marker(1,t)-marker(0,t)==F('.1')
    assert marker(1,t+s)-marker(0,t)==F('-.3')
    print("H5. Two co-mentions and illustrative marker changes verified")
    assert predict(F('.8'),F('.5'),F('.35'))==F('.275')
    for y in [(1,1,0),(3,2,1),(3,2,2),(3,2,0),(3,2,4)]:
        assert predict(*y) is None
    print("H6. Illustrative fourth prediction and failure cases verified")

if __name__=="__main__":
    main()
