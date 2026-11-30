# Numerical check of the structural claim behind Theorem 6': with independent B_ab, every element of ker M_Q
# has zero component in Lambda^2(W') (pairs of cover coordinates), i.e. K is inside W ^ X.
from r12b import flattening
from dc import *
import random, itertools
rng=random.Random(34); ok=tot=0; dep=0
for _ in range(60):
    N=rng.choice([10,12,14]); k=rng.choice([2,3,4]); dens=rng.choice([0.2,0.5])
    ms=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4)]
    Q={m for m in ms if pc(m&((1<<k)-1))>=2 and rng.random()<dens}
    if not Q: continue
    # independence of the B_ab
    B={}
    for m in Q:
        xs=m&((1<<k)-1)
        if pc(xs)==2: B.setdefault(xs,0); B[xs]^=1<<hash(m>>k)%(1<<60)
    Bv={}
    yp={p:i for i,p in enumerate(itertools.combinations(range(k,N),2))}
    for m in Q:
        xs=m&((1<<k)-1)
        if pc(xs)==2:
            ys=[i for i in range(k,N) if m>>i&1]; Bv[xs]=Bv.get(xs,0)^(1<<yp[tuple(ys)])
    indep=len(rank_basis(list(Bv.values())))==k*(k-1)//2
    pairs,kern,rank=flattening(Q,N)
    bad=0
    for t in kern:
        i=0
        while t:
            if t&1:
                a,b=pairs[i]
                if a<k and b<k: bad+=1
            t>>=1;i+=1
    if indep: tot+=1; ok+=(bad==0)
    else: dep+=1
print("instances with independent B_ab:",tot,"kernel inside W^X in",ok,"; skipped (dependent B_ab):",dep)
