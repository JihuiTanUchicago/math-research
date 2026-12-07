# Lemma JH (Janson-Harris): for A = OR_t [K_(A_t)] (|A_t| = l) under Y = N + E(K), dominated law,
#   adv(A) <= P[A(N) = 0] * mu * g(l)   (R402, any family),  mu = m p^C(l,2),
#   P[A(N) = 0] <= exp(-mu + Delta/2), and <= exp(-mu^2/(2 Delta)) if Delta >= mu   (Janson; Delta over ordered overlapping pairs),
#   Delta = sum_(i != j, |A_i cap A_j| >= 2) p^(2C(l,2) - C(s_ij,2)).
# Families: m random l-subsets of a vertex window of size v (smaller v -> more overlap). Monte Carlo of adv and of P[A(N)=0].
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1385)
n=int(sys.argv[1]); M=int(sys.argv[2]); l=int(sys.argv[3]); k=6; p=n**(-2/(k-1))
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
def g(x): return sum(math.comb(x,a)*p**(-math.comb(a,2))*math.perm(k,a)/math.perm(n,a) for a in range(2,x+1))
print(f"n={n} k={k} p={p:.4f} l={l} g(l)={g(l):.4e} max g/e={g(l)/math.e:.4e} M={M}")
for (v,mu_target) in [(n,1.0),(n,3.0),(max(l+2,n//3),1.0),(max(l+2,n//3),3.0),(max(l+2,n//6),1.0),(max(l+2,n//6),3.0)]:
    m=max(1,int(round(mu_target/p**math.comb(l,2))))
    win=rng.choice(n,v,replace=False)
    fam=[tuple(sorted(rng.choice(win,l,replace=False))) for _ in range(m)]
    fam=list(set(fam)); m=len(fam); mu=m*p**math.comb(l,2)
    Delta=0.0
    for i in range(m):
        Si=set(fam[i])
        for j in range(m):
            if i==j: continue
            s=len(Si&set(fam[j]))
            if s>=2: Delta+=p**(2*math.comb(l,2)-math.comb(s,2))
    FE=np.array([[eid[e] for e in itertools.combinations(T,2)] for T in fam])
    hits={"X":0,"Y":0}; B=10000
    for law in "XY":
        for _ in range(M//B):
            G=rng.random((B,len(E)))<p
            if law=="Y":
                for t in range(B):
                    K=sorted(rng.choice(n,k,replace=False))
                    for a,b in itertools.combinations(K,2): G[t,eid[(a,b)]]=True
            hits[law]+=int(G[:,FE].all(2).any(1).sum())
    PX=hits["X"]/M; adv=(hits["Y"]-hits["X"])/M
    harris=(1-PX)*mu*g(l)
    jan=min(1.0,math.exp(-mu+Delta/2), math.exp(-mu*mu/(2*Delta)) if Delta>=mu else 1.0)
    jh=jan*mu*g(l)
    print(f"  window v={v:3d} m={m:5d} mu={mu:.2f} Delta={Delta:.3f}: adv={adv:+.4f} (s.e.~{math.sqrt(0.5/M):.4f})  Harris(measured P[A=0])={harris:.4f}  JH bound={jh:.4f}  indep max g/e={g(l)/math.e:.4f}  P_X[A]={PX:.3f} Janson P[A=0]<= {jan:.3f}")
