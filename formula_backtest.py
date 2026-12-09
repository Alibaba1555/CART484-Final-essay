import csv, math, json, sys
from datetime import datetime, timedelta
rows=list(csv.DictReader(open(sys.argv[1])))
k=[c for c in rows[0] if 'time' in c][0]
T={datetime.fromisoformat(r[k]): float(r['temperature_c']) for r in rows}
start=datetime(2026,10,1); origins=[start+timedelta(hours=6*i) for i in range(152)]
def A(h): return 3*(1-math.exp(-h/3))
err={'formula':{}, 'persistence':{}}
used=0
for o in origins:
    if o not in T: continue
    pts=[(i, T[o-timedelta(hours=3-i)]) for i in range(4) if o-timedelta(hours=3-i) in T]
    n=len(pts); mt=sum(p[0] for p in pts)/n; mx=sum(p[1] for p in pts)/n
    d=sum((p[0]-mt)**2 for p in pts); s=sum((p[0]-mt)*(p[1]-mx) for p in pts)/d if d else 0
    s=max(-2,min(2,s))
    # daily cycle from last 14 completed days
    bins={h:[] for h in range(24)}; nd=0
    for dd in range(1,15):
        day=datetime(o.year,o.month,o.day)-timedelta(days=dd)
        vals={h:T[day+timedelta(hours=h)] for h in range(24) if day+timedelta(hours=h) in T}
        if len(vals)<20: continue
        nd+=1; m=sum(vals.values())/len(vals)
        for h,v in vals.items(): bins[h].append(v-m)
    C={h:sum(v)/len(v) for h,v in bins.items() if v}
    if nd<3 or len(C)<24: continue
    used+=1
    base=T[o]-C[o.hour]
    for h in range(1,73):
        t=o+timedelta(hours=h)
        if t not in T: continue
        f=base+C[t.hour]+s*A(h)*math.exp(-h/24)
        err['formula'].setdefault(h,[]).append(abs(f-T[t]))
        err['persistence'].setdefault(h,[]).append(abs(T[o]-T[t]))
out={'origins':used}
for m,e in err.items():
    for a,b in [(1,12),(1,24),(25,48),(49,72)]:
        v=[x for h in range(a,b+1) for x in e.get(h,[])]
        out[f'{m}_{a}_{b}']=round(sum(v)/len(v),2)
print(json.dumps(out,indent=1))
