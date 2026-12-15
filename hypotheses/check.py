"""Recheck the frozen exploratory contrasts offline or audit both workbooks."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import csv

HERE = Path(__file__).resolve().parent
FREQ = ["8", "16", "24", "32"]
CASES = ["CMT1A", "deletion-2m", "deletion-6m"]
CMT_FREQ = ["5.6","8","11.3","16","22.6","32","42.25"]
HEADER = ["case","kHz","loss","delay_ms","min_drop1_delay_ms","max_drop1_delay_ms"]

def from_books(cmt, qiang):
    from openpyxl import load_workbook
    def sheet(path, checksum):
        assert sha256(path.read_bytes()).hexdigest() == checksum, path
        return load_workbook(path,data_only=True).worksheets[0]
    def data(cells):
        return [F(str(c.value)) for c in cells if c.value is not None]
    def mean(v):
        return sum(v)/len(v)
    def trim(v):
        return [(sum(v)-x)/(len(v)-1) for x in v]

    c = sheet(cmt, "9522b2776c7b93420324023eb51fd4c6afd6e1b71d98989ebe029221e40d1c72")
    q = sheet(qiang, "255c4b226291b487202f1674f9a147f7a911aadf4fb6f289f51e76a60e578a21")
    assert c["D82"].value == "Wildtype" and c["V82"].value == "CMT1A"
    rows = []
    for i, freq in enumerate(CMT_FREQ):
        a, t = c[97+i], c[104+i]
        assert str(a[2].value) == str(t[2].value) == freq
        loss = mean(data(a[3:21]))-mean(data(a[21:29]))
        delay = mean(data(t[21:29]))-mean(data(t[3:21]))
        rows.append([CASES[0],freq,str(loss),str(delay),"",""])
    for j, age in enumerate(["2M","6M"]):
        for i, freq in enumerate(FREQ):
            def pair(start):
                b = start+6*j
                assert q[b-1][1].value == "control "+age
                assert q[b+11][1].value == "eAdora2b-/- "+age
                assert q[b+i][0].value == q[b+i+12][0].value == freq+"KHz"
                x,y = data(q[b+i][1:6]),data(q[b+i+12][1:6])
                assert len(x)==len(y)==5
                return x,y
            x,y = pair(97)
            u,v = pair(122)
            trims = [b-a for a in trim(u) for b in trim(v)]
            rows.append([CASES[j+1],freq,str(mean(x)-mean(y)),str(mean(v)-mean(u)),
                         str(min(trims)),str(max(trims))])
    return rows

def check(rows):
    assert [(x[0],x[1]) for x in rows] == [(s,f) for s in CASES for f in (CMT_FREQ if s==CASES[0] else FREQ)]
    by_case = {(s,f):(F(a),F(t)) for s,f,a,t,*_ in rows}
    ratios = {}
    with (HERE.parent/'atlas/abr.csv').open() as stream:
        points = list(csv.reader(stream))[1:]
    assert len(points)==7
    for p in points:
        a,t = by_case[CASES[0],p[0]]
        assert a>0 and t>0
        assert abs(float(a)-(float(p[6])-float(p[8]))) < 1e-12
        assert abs(float(t)-(float(p[12])-float(p[10]))) < 1e-12
        ratios[p[0]] = a/t
    assert by_case[CASES[0],"5.6"]==(F(13,150),F(17,72))
    assert by_case[CASES[0],"11.3"]==(F(86,225),F(27,200))
    def ceiling(values):
        return min(values)/max(values)
    cap = ceiling(ratios.values())
    assert cap == F(9477,73100)
    assert all(cap*q <= min(ratios.values()) <= q for q in ratios.values())
    print("CMT1A maximum r", cap, float(cap))
    for key in CMT_FREQ:
        r = ceiling([q for f,q in ratios.items() if f!=key])
        print("Omit",key,"kHz",round(float(r),6))
        assert r < F(1,4)
    for i,f in enumerate(FREQ):
        a2,t2 = by_case[CASES[1],f]
        a6,t6 = by_case[CASES[2],f]
        assert a2>0 and t2<0 and a6<0 and t6>0
        lo2,hi2 = map(F,rows[7+i][-2:])
        lo6,hi6 = map(F,rows[11+i][-2:])
        assert lo2 <= t2 <= hi2 and lo6 <= t6 <= hi6
        print(f,"kHz. Loss at 6m",float(a6),"delays and interaction (µs)",
              *[float(x*1000) for x in (t2,t6,t6-t2,lo6-hi2,hi6-lo2)])
    print("All descriptive constraints reproduced.")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--workbooks",nargs=2,type=Path,metavar=("CASSINOTTI","QIANG"))
    args=parser.parse_args()
    with (HERE/"contrasts.csv").open() as stream:
        header,*rows=csv.reader(stream)
    assert header==HEADER
    if args.workbooks:
        assert rows==from_books(*args.workbooks)
        print("Both source workbooks agree with every cell.")
    check(rows)
