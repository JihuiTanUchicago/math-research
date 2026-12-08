# Round 1481: harder tests of C1389 (minimum-fill pivot is Hall-good): (1) graphs with no no-fill pivot, recursively along the elimination;
# (2) adversarial local search on 9-10 vertices maximizing the Hall deficiency of the minimum-fill pivot.
import itertools, sys, io, contextlib, random, time
sys.path.insert(0,'experiments/s41')
with contextlib.redirect_stdout(io.StringIO()):
    from r1461_pivot import adj_from, sub_rank, schur
    from r1472_canon import data
def deficiency(a,u,v):
    D=data(a,u,v); bad=[S for S,(y,x0,c) in D.items() if x0==y-1]
    adjl={S:[S-{w} for w in S if D[S-{w}][0]==D[S][0]-1 and D[S-{w}][2]>0] for S in bad}; owner={}
    def aug(S,seen):
        for T in adjl[S]:
            for i in range(D[T][2]):
                k=(T,i)
                if k in seen: continue
                seen.add(k)
                if k not in owner or aug(owner[k],seen): owner[k]=S; return True
        return False
    return len(bad)-sum(aug(S,set()) for S in bad)
def minfill(a):
    N=len(a); E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
    return min(E,key=lambda e:schur(a,*e)[1]) if E else None
def recursive_ok(a):
    steps=0
    while any(a):
        e=minfill(a); f=schur(a,*e)[1]
        if f>0 and deficiency(a,*e)>0: return False,steps
        a,_=schur(a,*e); steps+=1
    return True,steps
random.seed(1481); t0=time.time()
for N,cnt in [(7,1500),(8,800),(9,300)]:
    P=list(itertools.combinations(range(N),2)); nofree=0; fails=0
    for _ in range(cnt):
        a=adj_from(N,[e for e in P if random.random()<random.choice([0.3,0.45,0.6,0.75])])
        if sub_rank(a,list(range(N)))==0: continue
        E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]
        if min(schur(a,*e)[1] for e in E)==0: continue
        nofree+=1; ok,_=recursive_ok(a); fails+= not ok
    print(f"N={N}: {cnt} random graphs, {nofree} without a no-fill pivot; recursive minimum-fill elimination with a Hall failure: {fails}  ({time.time()-t0:.0f}s)")
for N,iters in [(9,700),(10,250)]:
    P=list(itertools.combinations(range(N),2)); best=0
    for restart in range(3):
        a=adj_from(N,[e for e in P if random.random()<0.5]); cur=0
        for it in range(iters//3):
            e=random.choice(P); b=list(a); b[e[0]]^=1<<e[1]; b[e[1]]^=1<<e[0]
            if not any(b): continue
            pv=minfill(b); d=deficiency(b,*pv) if schur(b,*pv)[1]>0 else 0
            if d>=cur: a,cur=b,d
        best=max(best,cur)
    print(f"adversarial search N={N}: largest Hall deficiency of the minimum-fill pivot found = {best}  ({time.time()-t0:.0f}s)")
# check (REC) and domination on minimum-fill Hall failures (first-step failures among the 9-vertex no-no-fill graphs)
with contextlib.redirect_stdout(io.StringIO()):
    from r1467_recur import pivot_ok
    from r1465_interp import hist
    from r1466_dom import dom_gap
random.seed(14811); N=9; P=list(itertools.combinations(range(N),2)); shown=0
for _ in range(600):
    a=adj_from(N,[e for e in P if random.random()<random.choice([0.3,0.45,0.6,0.75])])
    if sub_rank(a,list(range(N)))==0: continue
    E=[(x,y) for x in range(N) for y in range(x+1,N) if a[x]>>y&1]; e=minfill(a)
    if schur(a,*e)[1]==0 or deficiency(a,*e)==0: continue
    HA=hist(a); hall=sum(deficiency(a,*x)==0 for x in E); rec=sum(pivot_ok(a,x[0],x[1],HA) for x in E)
    print(f"min-fill Hall failure: masks {a}; min-fill pivot {e} deficiency {deficiency(a,*e)}, (REC) for it: {pivot_ok(a,e[0],e[1],HA)}; Hall-good pivots {hall}/{len(E)}; (REC)-good pivots {rec}/{len(E)}; C1382 gap {dom_gap(a):+.1e}")
    shown+=1
    if shown>=4: break
