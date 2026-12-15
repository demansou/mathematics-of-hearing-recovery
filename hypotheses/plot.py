"""Render the descriptive comparisons in evidence.md using the frozen CSV."""
from check import HERE, CASES, CMT_FREQ, FREQ, F, check, csv

with (HERE/"contrasts.csv").open() as stream:
    rows = list(csv.reader(stream))[1:]
check(rows)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 488" role="img">',
       '<title>Two sensitivity checks on published mouse group means</title>',
       '<rect width="900" height="488" rx="8" fill="#f5f8f6"/>',
       '<g font-family="Arial,sans-serif" fill="#183947">']
navy,teal,rust,grid="#183947","#067169","#ab421d","#c6d7d5"
def text(x,y,t,sz=16,anchor="start",color=navy,weight=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-size="{sz}" font-weight="{weight}">{t}</text>')
def line(x,y,u,v,color=grid,w=1):
    svg.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{w}"/>')
def dot(x,y,c):
    svg.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{c}" stroke="white"/>')
text(28,35,'H1    /    AGE AND LATENCY',15,color=teal,weight=700)
text(28,69,'Age contrast in the latency gap',23,weight=700)
text(28,96,'Six months minus two months, in µs')
text(478,35,'H2    /    SHARED CALIBRATION',15,color=teal,weight=700)
text(478,69,'Largest compatible weight r',23,weight=700)
text(478,96,'One frequency omitted at a time')
line(451,28,451,457)
X=lambda x:153+1.24*x
Z=lambda z:572+float(z)*1050
for v in range(-50,201,50):
    x=X(v)
    text(x,138,v,14,'middle')
    line(x,147,x,371,navy if v==0 else grid)
for v in [0,.05,.1,.15,.2,.25]:
    x=Z(v)
    text(x,138,v,14,'middle',rust if v==.25 else navy)
    line(x,147,x,371,rust if v==.25 else grid,2 if v==.25 else 1)
for i,f in enumerate(FREQ):
    y=180+53*i
    _,_,_,t2,l2,h2=rows[7+i]
    _,_,_,t6,l6,h6=rows[11+i]
    mid,lo,hi=[1000*float(F(a)-F(b)) for a,b in [(t6,t2),(l6,h2),(h6,l2)]]
    text(28,y+5,f+' kHz')
    line(X(lo),y,X(hi),y,teal,4)
    dot(X(mid),y,navy)
    text(X(mid),y-12,'+'+str(round(mid)),14,'middle',navy,700)
q={f:F(a)/F(t) for case,f,a,t,*_ in rows if case==CASES[0]}
for i,k in enumerate(['None']+CMT_FREQ):
    remaining=[v for f,v in q.items() if f!=k]
    x=Z(min(remaining)/max(remaining))
    y=162+28*i
    text(478,y+5,k+(' kHz' if i else ''),15)
    line(Z(0),y,x,y,teal if i else navy,4)
    dot(x,y,teal if i else navy)
text(28,405,'Dots show observed contrasts. Lines span',16)
text(28,427,'every omission of one value per group.',16)
text(28,460,'Qiang et al. 2021  ·  90 dB',15,color=teal,weight=700)
text(478,405,'Every upper bound stays below the',16)
text(478,427,'illustrative weight of 0.25 (orange).',16)
text(478,460,'Cassinotti et al. 2024  ·  80 dB SPL',15,color=teal,weight=700)
(HERE/'sensitivity.svg').write_text('\n'.join(svg+['</g></svg>','']))
