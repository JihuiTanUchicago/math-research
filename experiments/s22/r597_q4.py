# Subrank over F2 of order-4 tensors T_H: 3-partite 3-uniform H plus private index per edge (part 4). Compare with matching nu(H), cover VC(H).
import itertools, random, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def subrank_ge(dims,cells,r):
    pool=IDPool(); cl=[]; d=len(dims)
    M=[[[pool.id(('M',f,i,a)) for a in range(dims[f])] for i in range(r)] for f in range(d)]
    def AND(xs):
        v=pool.id(('and',)+tuple(xs)); cl.extend([[-v,x] for x in xs]); cl.append([v]+[-x for x in xs]); return v
    for idx in itertools.product(range(r),repeat=d):
        lits=[AND([M[f][idx[f]][c[f]] for f in range(d)]) for c in cells]
        cur=lits[0]
        for x in lits[1:]:
            y=pool.id(('x',cur,x)); cl.extend([[-y,cur,x],[-y,-cur,-x],[y,-cur,x],[y,cur,-x]]); cur=y
        cl.append([cur] if len(set(idx))==1 else [-cur])
    s=Cadical153(bootstrap_with=cl); res=s.solve(); s.delete(); return res
def nu(H):
    for k in range(len(H),0,-1):
        for M in itertools.combinations(H,k):
            if all(len({e[i] for e in M})==k for i in range(3)): return k
    return 0
def vc(H,n):
    V=[(i,v) for i in range(3) for v in range(n)]
    for k in range(len(V)+1):
        for C in itertools.combinations(V,k):
            if all(any((i,e[i]) in C for i in range(3)) for e in H): return k
import sys; rng=random.Random(int(sys.argv[1])); n=3; found=0
for t in range(200):
    H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(5,8))})
    a,b=nu(H),vc(H,n)
    if a==b: continue
    cells=[(e[0],e[1],e[2],j) for j,e in enumerate(H)]; dims=[n,n,n,len(H)]
    t0=time.time(); q=a+1 if subrank_ge(dims,cells,a+1) else a
    print(f"H={H} nu={a} VC={b} Q_F2={'>=' if q>a else ''}{q} [{time.time()-t0:.0f}s]",flush=True); found+=1
    if found>=8: break
