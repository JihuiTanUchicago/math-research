# Greedy plucking at n = 60, k = 6, threshold density. A kernel B is plucked when the Janson bound certifies robustness:
#   P[no member of F_B | K_B] <= exp(-mu_B + Delta_B/2) <= beta  (or the extended form), largest kernels first; F_B -> {B}.
# Terms of mixed sizes; |B| <= 1 makes the OR constant 1 (stop). Then: local overlap D = Delta/mu (general Janson), true adv (MC),
# SM bound g_max (1 + D), JH bound, with g_max = max over term sizes of g(size).
import numpy as np, itertools, math, sys
from collections import defaultdict
rng=np.random.default_rng(1389)
n=60; k=6; p=n**(-2/(k-1)); beta=float(sys.argv[2]) if len(sys.argv)>2 else 1e-3; L1=math.log(1/beta); M=int(sys.argv[1])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
e2=lambda s: s*(s-1)//2
def g(x): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
def kernel_stats(B,FB):
    b=len(B); mu=sum(p**(e2(len(A))-e2(b)) for A in FB); D=0.0
    for A1,A2 in itertools.permutations(FB,2):
        s=len(A1&A2)
        if e2(s)-e2(b)>0: D+=p**(e2(len(A1))+e2(len(A2))-e2(s)-e2(b))
    jan=min(math.exp(-mu+D/2), math.exp(-mu*mu/(2*D)) if D>=mu else 1.0)
    return mu,D,jan
def pluck(fam):
    fam=set(frozenset(A) for A in fam); steps=0
    while True:
        cands=defaultdict(set)
        for A in fam:
            for b in range(len(A)-1,-1,-1):
                for B in itertools.combinations(sorted(A),b): cands[frozenset(B)].add(A)
        done=False
        for B in sorted(cands,key=lambda B:-len(B)):
            FB=cands[B]
            if len(FB)<2: continue
            mu,D,jan=kernel_stats(B,list(FB))
            if jan<=beta:
                if len(B)<=1: return {frozenset()},steps+1
                fam-=FB; fam.add(B); steps+=1; done=True; break
        if not done: return fam,steps
def evaluate(fam):
    fam=[A for A in fam]
    if any(len(A)<=1 for A in fam): return None
    mu=sum(p**e2(len(A)) for A in fam); D=0.0
    for A1,A2 in itertools.permutations(fam,2):
        s=len(A1&A2)
        if s>=2: D+=p**(e2(len(A1))+e2(len(A2))-e2(s))
    sizes=sorted(set(len(A) for A in fam)); gmax=max(g(s) for s in sizes)
    terms=[np.array([eid[e] for e in itertools.combinations(sorted(A),2)]) for A in fam]
    hits={"X":0,"Y":0}; B=5000
    for law in "XY":
        for _ in range(M//B):
            G=rng.random((B,len(E)))<p
            if law=="Y":
                for t in range(B):
                    K=sorted(rng.choice(n,k,replace=False))
                    for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
            on=np.zeros(B,bool)
            for T in terms: on|=G[:,T].all(1)
            hits[law]+=int(on.sum())
    adv=(hits["Y"]-hits["X"])/M; PX=hits["X"]/M
    jan=min(1.0,math.exp(-mu+D/2), math.exp(-mu*mu/(2*D)) if D>=mu else 1.0)
    return dict(m=len(fam),sizes=sizes,mu=mu,D=D,DoverMu=D/mu,adv=adv,PX=PX,SM=gmax*(1+D/mu),JH=gmax*mu*jan)
print(f"n={n} k={k} p={p:.4f} beta={beta} ln(1/beta)={L1:.2f} M={M}")
for (l,v,mu0) in ((3,60,5),(3,60,20),(3,20,5),(3,12,3),(4,12,0.5),(4,16,2)):
    m=int(round(mu0/p**e2(l))); win=rng.choice(n,v,replace=False)
    allsets=list(itertools.combinations(sorted(win),l))
    fam=[allsets[i] for i in rng.choice(len(allsets),min(m,len(allsets)),replace=False)]
    out,steps=pluck(fam)
    ev=evaluate(out)
    if ev is None: print(f"  l={l} v={v} m0={len(fam)} (mu0={mu0}): plucked to constant 1 after {steps} steps"); continue
    print(f"  l={l} v={v} m0={len(fam)} (mu0={mu0}): {steps} plucks -> {ev['m']} terms sizes {ev['sizes']}, mu={ev['mu']:.2f}, Delta/mu={ev['DoverMu']:.3f} (ln(1/beta)={L1:.1f}), P_X={ev['PX']:.3f}, adv={ev['adv']:+.4f}, SM={ev['SM']:.3f}, JH={ev['JH']:.3f}")
