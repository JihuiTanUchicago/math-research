# Round 1418: certificate size W and the t-split of detection.
# (A) trivial detector C = OR_V AND_{L subset V, |L| = l} [L clique], leaves = l-clique indicators.
#     Exact: W = C(k,l). For output switches 0 -> 1, the minimal number t of switching leaves needed
#     = min over k-sets V clique in Y of #(l-subsets of V not cliques in X). Distribution of t.
# (B) layered circuits of r1415: tree-certificate size (DP: OR -> min, AND -> sum; an upper bound on
#     the minimal leaf-certificate, exact for formulas), max over sampled X with C(X) = 1.
import random, itertools, sys
from math import comb
sys.path.insert(0,'experiments/s41')
def plant(adj,K):
    Y=adj[:]
    for u in K:
        for v in K:
            if u!=v: Y[u]|=1<<v
    return Y
def kcl(adj,n,k):
    out=[]
    def ext(cl,cand):
        if len(cl)==k: out.append(cl); return
        while cand:
            v=(cand&-cand).bit_length()-1; cand&=cand-1
            ext(cl+[v],cand&adj[v])
    ext([],(1<<n)-1); return out
def isclq(T,adj): return all(adj[T[i]]>>T[j]&1 for i in range(len(T)) for j in range(i+1,len(T)))
def trivial(n,k,l,samples,seed=61):
    rnd=random.Random(seed); p=comb(n,k)**(-1/comb(k,2))
    hist={}; sw=0; offX=0
    for _ in range(samples):
        adj=[0]*n
        for u in range(n):
            for v in range(u+1,n):
                if rnd.random()<p: adj[u]|=1<<v; adj[v]|=1<<u
        if kcl(adj,n,k): continue
        offX+=1
        K=rnd.sample(range(n),k); Y=plant(adj,K)
        best=None
        for V in kcl(Y,n,k):
            t=sum(1 for L in itertools.combinations(V,l) if not isclq(L,adj))
            best=t if best is None else min(best,t)
        sw+=1; hist[best]=hist.get(best,0)+1
    return p,{t:round(c/sw,3) for t,c in sorted(hist.items())}
print("(A) trivial detector, l = 3: W = C(k,l); distribution of the minimal number t of switching leaves")
for n,k in [(16,5),(20,5),(24,5),(20,6),(24,6)]:
    p,h=trivial(n,k,3,400)
    small=sum(c for t,c in h.items() if t<=k/2)
    print(f"n={n} k={k} p={p:.3f} W={comb(k,3)} k/2={k/2} P[t<=k/2]={small:.3f} dist={h}")
    sys.stdout.flush()
