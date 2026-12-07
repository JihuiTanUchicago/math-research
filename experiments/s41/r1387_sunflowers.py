# Unions of r sunflowers (distinct random cores of size c, petals = disjoint (l-c)-sets outside the core), dominated law at
# threshold density, n = 60, k = 6. Terms K_(core u petal). True adv by Monte Carlo; mu, Delta, Delta/mu, JH and SM bounds;
# summed HARRIS-S: r (max g/e + G_core(c)), G_core(c) = sum_(a=2)^c C(c,a) [k]_a/[n]_a p^(C(c,2)-C(a,2)).
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1387)
n=60; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
def g(x): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
def Gcore(c): return sum(math.comb(c,a)*math.perm(k,a)/math.perm(n,a)*p**(math.comb(c,2)-math.comb(a,2)) for a in range(2,c+1))
def family(r,l,c,mpet):
    fam=[]
    for _ in range(r):
        core=list(rng.choice(n,c,replace=False)); rest=[v for v in range(n) if v not in core]; rng.shuffle(rest)
        npet=min(mpet,len(rest)//(l-c))
        for t in range(npet): fam.append(tuple(sorted(core+rest[t*(l-c):(t+1)*(l-c)])))
    return list(set(fam))
print(f"n={n} k={k} p={p:.4f} g(3)={g(3):.4f} g(4)={g(4):.4f} Gcore(2)={Gcore(2):.4e} Gcore(3)={Gcore(3):.4e}")
for (l,c,mpet) in ((3,2,26),(3,1,29),(4,3,57)):
    for r in (1,4,16,64):
        fam=family(r,l,c,mpet); m=len(fam); mu=m*p**math.comb(l,2)
        sets=[set(T) for T in fam]; Delta=0.0
        for i in range(m):
            for j in range(m):
                if i!=j:
                    s=len(sets[i]&sets[j])
                    if s>=2: Delta+=p**(2*math.comb(l,2)-math.comb(s,2))
        FE=np.array([[eid[e] for e in itertools.combinations(T,2)] for T in fam])
        hits={"X":0,"Y":0}; B=5000
        for law in "XY":
            for _ in range(M//B):
                G=rng.random((B,len(E)))<p
                if law=="Y":
                    for t in range(B):
                        K=sorted(rng.choice(n,k,replace=False))
                        for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
                hits[law]+=int(G[:,FE].all(2).any(1).sum())
        PX=hits["X"]/M; adv=(hits["Y"]-hits["X"])/M
        jan=min(1.0,math.exp(-mu+Delta/2), math.exp(-mu*mu/(2*Delta)) if Delta>=mu else 1.0)
        jh=g(l)*mu*jan; sm=g(l)*(1+Delta/mu); hs=r*(g(l)/math.e+Gcore(c))
        print(f"  l={l} c={c} r={r:2d} m={m:4d} mu={mu:6.2f} Delta/mu={Delta/mu:6.2f} P_X={PX:.3f} adv={adv:+.4f} (se~{math.sqrt(0.5/M):.4f}) JH={jh:.3f} SM={sm:.3f} sumHARRIS-S={hs:.3f} harris(measured)={(1-PX)*mu*g(l):.3f}")
