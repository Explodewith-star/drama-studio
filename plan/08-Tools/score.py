"""One consolidated review per blind ID. Does not create media or decide final release."""
import csv,sys,statistics,math
def load(p):
    with open(p,encoding="utf-8-sig",newline="") as f:
        return list(csv.reader(f))[1:]
def check(flag,msg):
    if not flag: raise SystemExit('INCOMPLETE: '+msg)
check(len(sys.argv)==3,"score.py runs.csv scores.csv")
runs,scores=map(load,sys.argv[1:])
check(len(runs)==len(scores)==30,'30 rows per file required')
ratings={}
for r in scores:
    check(len(r)>=11 and r[0].strip() and r[0] not in ratings and r[10].strip(),'blind ID / reviewer')
    try: v=list(map(float,r[1:8]))
    except ValueError: raise SystemExit('INCOMPLETE: scores must be numeric')
    check(all(math.isfinite(i) and 0<=i<=100 for i in v) and r[8] in ('0','1') and r[9] in ('0','1'),'score range / flags')
    ratings[r[0]]=(sum(a*b for a,b in zip(v,[25,20,15,15,10,10,5]))/100,v[0],int(r[8]),int(r[9]))
expected={(e,str(i),str(j)) for e in ['ComfyUI','WanGP'] for i in [14,16,17] for j in [4217,6329,8191,12011,16007]}
check(set(tuple(r[:3]) for r in runs)==expected,'sample grid')
check(len(set(r[3] for r in runs))==30 and set(r[3] for r in runs)==set(ratings),'blind IDs do not match')
check(all(len(r)>=6 and r[4].strip() and r[5].strip() for r in runs),'file / setup evidence required')
ok=True
for shot in ['ALL','14','16','17']:
    def summary(e):
        z=[ratings[r[3]] for r in runs if r[0]==e and shot in ('ALL',r[1])]
        return [statistics.mean(x) if k<2 else sum(x) for k,x in enumerate(zip(*z))]
    c,w=summary('ComfyUI'),summary('WanGP')
    delta=[a-b for a,b in zip(c,w)]
    print(shot,'delta total / character / rejected / severe:', [round(v,3) for v in delta],'ComfyUI severe:',c[3])
    ok &= delta[0]>=-1e-8 and delta[1]>=-1e-8 and c[3]==0 and (shot!='ALL' or delta[2]<=0)
print('REVIEW: numeric criteria met, human decision required' if ok else 'HOLD: investigate and repeat')
sys.exit(0 if ok else 2)
