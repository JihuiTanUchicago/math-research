# Local gate (DNF of 4-clique terms on random 4-sets) vs global gate (edge-count threshold restricted to the same n):
# signed vs absolute U-expansion tail with K a uniformly random 6-subset of [n], and the law of the distance d_g(W)
# (minimal number of absent pairs to add). n = 12, p = 1/2.
import numpy as np, itertools, math, random
rng=random.Random(1295); n=12; pairs=list(itertools.combinations(range(n),2))
terms=[tuple(sorted(rng.sample(range(n),4))) for _ in range(44)]
termpairs=[list(itertools.combinations(t,2)) for t in terms]
def trunc_tail(fv,k,v0):
    Kset=max(fv,key=len); t=fv[Kset]
    for U,val in fv.items():
        j=len(U)
        if j<v0 and val: t-=val*(-1)**(v0-1-j)*math.comb(k-j-1,v0-1-j)
    return t
nr=np.random.default_rng(1295)
for name in ['local DNF','edge threshold']:
    T={4:[],5:[]}; dist=[]
    N=len(pairs)
    for s in range(20000):
        A=np.triu(nr.random((n,n))<0.5,1); A=A|A.T
        K=sorted(nr.choice(n,6,replace=False).tolist()); Ks=set(K)
        if name=='local DNF':
            miss=[[e for e in tp if not A[e]] for tp in termpairs]
            d=min(len(m) for m in miss); dist.append(d)
            if d==0:
                for v0 in T: T[v0].append(0.0)
                continue
            rel=[set(v for e in m for v in e) for m in miss if all(e[0] in Ks and e[1] in Ks for e in m)]
            def f(U): return int(any(r<=U for r in rel))
        else:
            E=int(A.sum()//2); th=N//2+1; d=max(0,th-E); dist.append(d)
            if d==0:
                for v0 in T: T[v0].append(0.0)
                continue
            def f(U): return int(E+sum(1 for x,y in itertools.combinations(sorted(U),2) if not A[x,y])>=th)
        fv={frozenset(U):f(frozenset(U)) for j in range(7) for U in itertools.combinations(K,j)}
        for v0 in T: T[v0].append(float(trunc_tail(fv,6,v0)))
    dist=np.array(dist)
    law=[np.mean(dist==j) for j in range(1,6)]
    print(f"{name}: law of d_g at 1..5: {[round(x,4) for x in law]}")
    for v0 in T:
        a=np.array(T[v0])
        print(f"   v0={v0}: E[tail]={a.mean():.4g} (se {a.std()/np.sqrt(len(a)):.2g}) E|tail|={np.abs(a).mean():.4g} ratio={abs(a.mean())/max(np.abs(a).mean(),1e-12):.3g}")
