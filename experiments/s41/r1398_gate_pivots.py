# Pivotal pairs for an AND gate g = f1 AND f2 (R414 instance: n = 60, k = 6, spread triangle ORs, P_X[f] about 1/2) and for the
# non-monotone error event E = g AND NOT f3 (gate error propagated through R = x OR f3). PIV-G: for any event E,
# adv(E) <= sum_a [k]_a/[n]_a E_X[#minimal switching a-sets]; pair part = [k]_2/[n]_2 E_X[N_2].
# Monotone ORs of monomials with <= m edges: E N_2 <= m (1-p) P[A]/p (PAIR generalised), here m = 6 for g.
import numpy as np, itertools, math, sys
rng=np.random.default_rng(1398)
n=60; k=6; p=n**(-2/(k-1)); M=int(sys.argv[1])
E=list(itertools.combinations(range(n),2)); eid={e:i for i,e in enumerate(E)}
allT=list(itertools.combinations(range(n),3)); rng.shuffle(allT)
mf=int(round(math.log(2)/p**3))
F=[np.array([[eid[(a,b)],eid[(a,c)],eid[(b,c)]] for (a,b,c) in allT[i*mf:(i+1)*mf]]) for i in range(3)]
f2w=k*(k-1)/(n*(n-1))
B=2000; N2g=0; N2E=0; Pg=0; PE=0
for _ in range(M//B):
    G=rng.random((B,len(E)))<p
    on=[]; single=[]
    for Fi in F:
        pres=G[:,Fi]            # B x m x 3
        cnt=pres.sum(2)
        on.append((cnt==3).any(1))
        # missing edge of triangles with exactly two present edges
        miss=np.where(cnt==2, Fi[np.arange(Fi.shape[0])[None,:].repeat(B,0), np.argmin(pres,axis=2)], -1)
        single.append(miss)
    g=on[0]&on[1]; Ev=g&~on[2]
    Pg+=int(g.sum()); PE+=int(Ev.sum())
    for t in range(B):
        s1=set(single[0][t][single[0][t]>=0]); s2=set(single[1][t][single[1][t]>=0]); s3=set(single[2][t][single[2][t]>=0])
        # pivotal pairs for g: g(N)=0 and g(N+uv)=1
        if not g[t]:
            if on[0][t]: piv=s2
            elif on[1][t]: piv=s1
            else: piv=s1&s2
            N2g+=len(piv)
            # E(N)=0 because g=0; E(N+uv)=1 needs g'=1 and f3'=0
            if not on[2][t]: N2E+=len(piv-s3)
        else:
            # g=1: E(N)=0 iff f3=1; adding an edge cannot switch f3 off, so no pivotal pair for E
            pass
EN2g=N2g/M; EN2E=N2E/M; PgX=Pg/M
print(f"n={n} k={k} p={p:.4f} M={M}: P_X[g]={PgX:.3f}  E N_2(g)={EN2g:.3f} (PAIR-type bound 6(1-p)P/p={6*(1-p)*PgX/p:.3f})  pair part of PIV for g = {f2w*EN2g:.4f}")
print(f"   E N_2(E = g AND NOT f3)={EN2E:.3f}  pair part of PIV-G for E = {f2w*EN2E:.4f}")
print("   compare (R414, n = 60): adv(g) = 0.059, differential charge through R = x OR f3: 0.013")
