# Round 1197: discrepancy versus lambda (expected number of satisfied terms) and grouped Lambda on SPW.
# DNF families: (A) random copies of P3 / triangle (spread); (B) sunflower DNFs: r cores = random triangles, each with
# P petals = single edges from a core vertex to random outside vertices (terms = core + one petal).
# Discrepancy = E[D(X+e) - D(X)] with e uniform in the planted part, estimated exactly given X (count of flipping planted
# pairs / |G_a|); lambda = E[#satisfied terms]; Lambda_grp = E[#satisfied sunflower groups]; reports n * disc,
# lambda and Lambda_grp.
import numpy as np
rng=np.random.default_rng(1197)
def pid(a,b,m):
    a,b=min(a,b),max(a,b); return a*m-a*(a+1)//2+(b-a-1)
def run(m,q,wa,rho,terms,groups,T):
    iu=np.triu_indices(m,1); P=len(iu[0]); n=P
    disc=0.0; lam=0.0; Lam=0.0
    for t in range(T):
        p=0.4+0.2*rng.random()
        lab=np.where(rng.random(m)<wa,0,1+rng.integers(0,q,m)); la=lab[iu[0]]; lb=lab[iu[1]]
        host=la!=lb; inA=(la==0)&(lb==0)
        dens=np.where(host,np.where((la==0)|(lb==0),rho*p,p),0.0)
        X=rng.random(P)<dens
        miss=np.array([(~X[tm]).sum() for tm in terms])
        sat=miss==0; lam+=sat.sum()
        Lam+=len({g for g,s in zip(groups,sat) if s})
        nG=inA.sum()
        if sat.any() or nG==0: continue
        S1=set()
        for tm,mm in zip(terms,miss):
            if mm==1:
                j=[e for e in tm if not X[e]][0]; S1.add(j)
        S1=np.array(sorted(S1),dtype=int)
        if len(S1): disc+=inA[S1].sum()/nG
    return n*disc/T, lam/T, Lam/T
out=[]; m,q,wa,rho=80,4,0.3,0.5
for name,builder in [('A: P3 copies',lambda: [(list(map(int,rng.choice(m,3,replace=False))),[(0,1),(1,2)]) for _ in range(40)]),
                     ('A: triangle copies',lambda: [(list(map(int,rng.choice(m,3,replace=False))),[(0,1),(1,2),(0,2)]) for _ in range(60)])]:
    cps=builder(); terms=[[pid(v[a],v[b],m) for a,b in E] for v,E in cps]; groups=list(range(len(terms)))
    nd,l,L=run(m,q,wa,rho,terms,groups,1500)
    out.append(f"{name}: n*disc {nd:.2f}, lambda {l:.2f}, Lambda_grp {L:.2f}, n*disc/lambda {nd/max(l,1e-9):.2f}"); print(out[-1],flush=True)
for r,Pp in [(3,20),(6,20),(3,60)]:
    terms=[]; groups=[]
    for i in range(r):
        c=list(map(int,rng.choice(m,3,replace=False))); core=[pid(c[0],c[1],m),pid(c[1],c[2],m),pid(c[0],c[2],m)]
        for _ in range(Pp):
            v=int(rng.choice([x for x in range(m) if x not in c])); terms.append(core+[pid(c[int(rng.integers(3))],v,m)]); groups.append(i)
    nd,l,L=run(m,q,wa,rho,terms,groups,1500)
    out.append(f"B: sunflowers r={r} petals={Pp}: n*disc {nd:.2f}, lambda {l:.2f}, Lambda_grp {L:.2f}, n*disc/lambda {nd/max(l,1e-9):.2f}, n*disc/Lambda_grp {nd/max(L,1e-9):.2f}"); print(out[-1],flush=True)
open('experiments/s41/r1197_out.txt','w').write("\n".join(out)+"\n")
