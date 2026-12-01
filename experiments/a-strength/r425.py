# r425.py (round 411): audit of R062: random valid P (monomials sharing a variable with m0, of all four kinds, plus
# pairs g^{+-f} m0) of size up to K, P' = m0; full linear algebra; report max rows. usage: p lam K trials seed
import sys,random
K,TR=int(sys.argv[3]),int(sys.argv[4]); random.seed(int(sys.argv[5])); sys.argv=sys.argv[:3]
src=open('r399.py').read().split("hist={}; best=(0,None); t0=time.time()")[0]
exec(src)
hist={}
for it in range(TR):
    m0=random.choice(reps)
    Nb=[m for m in cross if m!=m0 and set(m)&set(m0)]
    k=random.randint(1,K)
    P=set(random.sample(Nb,min(k,len(Nb))))
    if random.random()<0.5:
        f=random.randrange(1,p); P|={tuple(sorted(tr(v,f) for v in m0)),tuple(sorted(tr(v,p-f) for v in m0))}
    # validity check
    s=set()
    for m in P:
        if not set(m)&set(m0): s^={canon(m+m0)}
    assert not s
    B=basis_of(basis_of(G1[m0])+gens_P(tuple(P))); r=sum(1 for a in range(p) if red(B,Trow[a])==0)
    hist[r]=hist.get(r,0)+1
print('p',p,'lambda',lam,'random valid P up to',K,'monomials (+ optional pair g^{+-f} m0),',TR,'trials: rows histogram',dict(sorted(hist.items())),flush=True)
