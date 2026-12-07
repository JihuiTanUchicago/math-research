# Composition of a clique-indicator DNF D and an edge-count threshold G (exhaustive, n = 7, all 2^21 graphs, p = 1/2, K = all 7 vertices).
# Tail_{v0}(f) = sum_{|U| >= v0} Moebius_U of U -> E_W f(W + E(U)).  Decomposition for the product:
#   E_W[D G](W+U) = E_W[D(W+U) G(W)]  (T1: D under the measure tilted by G at W)  +  E_W[D(W+U) (G(W+U) - G(W))]  (T2: cross term).
# OR: D v G = D + G - D G, so Tail(D v G) = Tail(D) + Tail(G) - Tail(D G).
import numpy as np, itertools, random
n=7; E=list(itertools.combinations(range(n),2)); Ne=len(E); idx={e:i for i,e in enumerate(E)}
X=np.arange(1<<Ne,dtype=np.int64); cnt=np.zeros(1<<Ne,dtype=np.int64)
for b in range(Ne): cnt+=(X>>b)&1
w=np.full(1<<Ne,0.5**Ne)
def clique_mask(S): return sum(1<<idx[e] for e in itertools.combinations(sorted(S),2))
rng=random.Random(1347)
subsets=[frozenset(U) for r in range(n+1) for U in itertools.combinations(range(n),r)]
umask={U:clique_mask(U) for U in subsets}
def profile(F):   # U -> E_W F(W + E(U)), F given as an array over states
    return {U: float(np.dot(w,F[X|umask[U]])) for U in subsets}
def tail(prof,v0):
    tot=0.0
    for U in subsets:
        if len(U)>=v0:
            tot+=sum((-1)**(len(U)-len(V))*prof[V] for r in range(len(U)+1) for V in map(frozenset,itertools.combinations(sorted(U),r)))
    return tot
for trial in range(3):
    s=4; fam=[rng.sample(range(n),s) for _ in range(rng.choice([3,6,10]))]
    D=np.zeros(1<<Ne)
    for S in fam:
        mk=clique_mask(S); D=np.maximum(D,((X&mk)==mk).astype(float))
    theta=int(np.median(cnt))+rng.choice([0,1,2]); G=(cnt>=theta).astype(float)
    pD=profile(D); pG=profile(G); pDG=profile(D*G); pOR=profile(np.maximum(D,G))
    pT1={U: float(np.dot(w,D[X|umask[U]]*G)) for U in subsets}
    for v0 in [4,5]:
        tD,tG,tDG,tOR,t1=tail(pD,v0),tail(pG,v0),tail(pDG,v0),tail(pOR,v0),tail(pT1,v0)
        t2=tDG-t1
        print(f"fam={len(fam)} K4-terms, theta={theta}, v0={v0}: Tail D={tD:+.4f} G={tG:+.4f} DG={tDG:+.4f} (T1 tilted={t1:+.4f}, T2 cross={t2:+.4f}) DvG={tOR:+.4f} check={tD+tG-tDG:+.4f}; Pr[G]*Tail D={np.dot(w,G)*tD:+.4f}")
