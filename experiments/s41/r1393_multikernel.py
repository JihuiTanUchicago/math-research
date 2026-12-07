# Families with several kernels (n = 60, 120; k = 6; threshold density): STARS on 1, 2, 3 distinct edges (4-sets B u {c, v}),
# true adv by Monte Carlo vs the GATE-type sum over kernels  sum_B [adv(K_B) + P_X[K_B] adv(R_B | K_B)]  (conditional advantages
# by Monte Carlo with B forced in both laws) vs g(4)/e.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1393)
n=int(sys.argv[1]); M=int(sys.argv[2]); k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
def g(x): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
def stars_family(B,pool,r,d):
    fam=[]; it=iter(pool)
    for _ in range(r):
        c=next(it); leaves=[next(it) for _ in range(d)]
        for v in leaves: fam.append(tuple(sorted(B+(c,v))))
    return fam
def sample(planted,B,forced=None):
    G=rng.random((B,len(E)))<p
    if planted:
        for t in range(B):
            K=sorted(rng.choice(n,k,replace=False))
            for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
    if forced is not None: G[:,forced]=True
    return G
def prob(fam,planted,forced=None,Mloc=M):
    T=np.array([[eid[e] for e in itertools.combinations(A,2)] for A in fam]); hit=0; Bs=5000
    for _ in range(Mloc//Bs):
        G=sample(planted,Bs,forced); hit+=int(G[:,T].all(2).any(1).sum())
    return hit/Mloc
print(f"n={n} k={k} p={p:.4f} g(4)={g(4):.4f} g(4)/e={g(4)/math.e:.4f} M={M}")
verts=list(range(n)); rng.shuffle(verts)
kernels=[(verts[0],verts[1]),(verts[2],verts[3]),(verts[4],verts[5])]
pool=verts[6:]
r,d=(4,12) if n>=120 else (3,8)
for nk in (1,2,3):
    fam=[]; parts=[]
    for j in range(nk):
        sub=pool[j*(r*(d+1)) % max(1,len(pool)-r*(d+1)):][:r*(d+1)] if len(pool)>=r*(d+1) else pool
        sub=[v for v in pool if v not in sum([list(x) for x in kernels[:nk]],[])][: r*(d+1)]
        rng.shuffle(sub)
        part=stars_family(tuple(sorted(kernels[j])),sub,r,d); parts.append((kernels[j],part)); fam+=part
    fam=list(set(fam))
    adv=prob(fam,True)-prob(fam,False)
    gate=0.0
    for (B,part) in parts:
        eB=eid[tuple(sorted(B))]
        advK=k*(k-1)/(n*(n-1))*(1-p)
        condY=prob(part,True,forced=eB,Mloc=M//2); condX=prob(part,False,forced=eB,Mloc=M//2)
        gate+=advK+p*max(0.0,condY-condX)
    print(f"  {nk} kernel(s): {len(fam)} terms, true adv={adv:+.4f} (se~{math.sqrt(1/M):.4f}), GATE sum={gate:.4f}, g(4)/e={g(4)/math.e:.4f}")
