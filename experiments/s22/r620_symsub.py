# Symmetric subrank over F2 of the symmetrized order-4 hypergraph tensor S_H = sum_{sigma in S4} sigma(T_H) on V = V1+V2+V3+E
import itertools, random, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def qs_ge(n,cells,q):
    pool=IDPool(); cl=[]
    A=[[pool.id(('A',i,a)) for a in range(n)] for i in range(q)]
    def AND(xs):
        v=pool.id(('and',)+tuple(xs)); cl.extend([[-v,x] for x in xs]); cl.append([v]+[-x for x in xs]); return v
    for idx in itertools.product(range(q),repeat=4):
        lits=[AND([A[idx[f]][c[f]] for f in range(4)]) for c in cells]
        cur=lits[0]
        for x in lits[1:]:
            y=pool.id(('x',cur,x)); cl.extend([[-y,cur,x],[-y,-cur,-x],[y,-cur,x],[y,cur,-x]]); cur=y
        cl.append([cur] if len(set(idx))==1 else [-cur])
    s=Cadical153(bootstrap_with=cl); r=s.solve(); s.delete(); return r
def nu3(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
rng=random.Random(3); n=2
for t in range(10):
    H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(2,4))})
    N=3*n+len(H); base=[(a,n+b,2*n+c,3*n+j) for j,(a,b,c) in enumerate(H)]
    cells=sorted({tuple(c[p] for p in perm) for c in base for perm in itertools.permutations(range(4))})
    v=nu3(H); t0=time.time(); q=0
    for r in range(1,v+2):
        if qs_ge(N,cells,r): q=r
        else: break
    print(f"H={H} nu={v} Qs_F2={q} [{time.time()-t0:.0f}s]",flush=True)
