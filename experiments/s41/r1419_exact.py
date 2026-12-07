# Round 1419: minimal switching-leaf count t for exact detectors with triangle leaves.
# (A) cover detector: C = OR_V AND over a greedy triangle cover of the edges of V (exact on graphs).
#     For a switch: t = min over k-sets V clique in Y (and in the circuit) of #cover triangles of V not cliques in X.
# (B) half detector: OR over a random half of the k-sets, full triangle sets (trivial-style).
# Prediction for exact circuits (Lemma EXACT): P[t <= t0] <= P[some V: missing X-edges inside E(K), count <= 3 t0];
# reported for V = K: P[Bin(C(k,2), 1-p) <= 3 t0].
import random, itertools, sys
from math import comb
sys.path.insert(0,'experiments/s41')
from r1418_cert import plant, kcl, isclq
def cover(Vs):
    edges=set(itertools.combinations(Vs,2)); tri=[]
    while edges:
        best=max(itertools.combinations(Vs,3),key=lambda T: sum(1 for e in itertools.combinations(T,2) if e in edges))
        tri.append(best)
        for e in itertools.combinations(best,2): edges.discard(e)
    return tri
def run(n,k,mode,samples,seed=71):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    fam=None
    if mode=='half':
        allV=list(itertools.combinations(range(n),k)); fam=set(rnd.sample(allV,len(allV)//2))
    hist={}; sw=0; cnt=0
    while cnt<samples:
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        Vs0=[tuple(V) for V in kcl(adj,n,k)]
        if (mode=='cover' and Vs0) or (mode=='half' and any(V in fam for V in Vs0)): continue
        cnt+=1
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        best=None
        for V in kcl(Y,n,k):
            V=tuple(V)
            if mode=='half' and V not in fam: continue
            tris=cover(V) if mode=='cover' else list(itertools.combinations(V,3))
            t=sum(1 for T in tris if not isclq(T,adj))
            best=t if best is None else min(best,t)
        if best is not None:
            sw+=1; hist[best]=hist.get(best,0)+1
    return p,sw/samples,{t:round(c/max(sw,1),3) for t,c in sorted(hist.items())}
def bintail(N,q,x):
    from math import comb as C
    return sum(C(N,j)*q**j*(1-q)**(N-j) for j in range(0,x+1))
print("mode n k p W adv P[t<=k/2 | switch] dist | Bin tail P[K misses <= 3*floor(k/2) edges]")
for mode in ('cover','half'):
    for n,k in [(16,5),(20,5),(24,5),(20,6)]:
        p,adv,h=run(n,k,mode,300)
        W=len(cover(tuple(range(k)))) if mode=='cover' else comb(k,3)
        small=sum(c for t,c in h.items() if t<=k/2)
        print(f"{mode} {n} {k} {p:.3f} {W} {adv:.3f} {small:.3f} {h} | {bintail(comb(k,2),1-p,3*(k//2)):.3f}")
        sys.stdout.flush()
