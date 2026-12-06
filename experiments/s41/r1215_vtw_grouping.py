# Round 1215: grouped creation counts on a VTW blow-up of H_97 (d = 6), random blob labels, density p uniform on [0.4,0.6].
# DNF families as in r1197 (spread copies; sunflowers with triangle cores and single-edge petals; two-level). Exact
# discrepancy given X (planted pair uniform over planted-type pairs = pairs between non-adjacent distinct blobs),
# lambda = E[#satisfied terms], Lambda_grp = E[#satisfied groups]; reports n_H * disc / Lambda (group constant proxy)
# and n_H * disc / lambda, with n_H the expected number of host pairs.
import numpy as np
from sympy import primitive_root
rng=np.random.default_rng(1215)
pH=97; g=primitive_root(pH); C0=set(pow(g,6*i,pH) for i in range((pH-1)//6)); S=set(range(1,pH))-C0
AH=np.zeros((pH,pH),bool)
for x in range(pH):
    for s in S: AH[x,(x+s)%pH]=True
NA=(~AH)&~np.eye(pH,dtype=bool)
B=2; m=pH*B
iu=np.triu_indices(m,1); P=len(iu[0])
def pid(a,b):
    a,b=min(a,b),max(a,b); return a*m-a*(a+1)//2+(b-a-1)
def run(terms,groups,T):
    disc=0.0; lam=0.0; Lam=0.0; nH=0.0
    terms=[np.array(t) for t in terms]
    for t in range(T):
        lab=rng.permutation(np.repeat(np.arange(pH),B)); la=lab[iu[0]]; lb=lab[iu[1]]
        host=AH[la,lb]; plant=NA[la,lb]; nH+=host.sum()
        p=0.4+0.2*rng.random(); X=(rng.random(P)<p)&host
        miss=np.array([(~X[tm]).sum() for tm in terms]); sat=miss==0
        lam+=sat.sum(); Lam+=len({gg for gg,s in zip(groups,sat) if s})
        if sat.any(): continue
        S1=set()
        for tm,mm in zip(terms,miss):
            if mm==1: S1.add(int(tm[~X[tm]][0]))
        if S1: disc+=plant[np.array(sorted(S1))].sum()/plant.sum()
    nH/=T
    return nH*disc/T, lam/T, Lam/T
out=[]
def rnd_tri(): v=rng.choice(m,3,replace=False); return [pid(v[0],v[1]),pid(v[1],v[2]),pid(v[0],v[2])]
fams=[]
fams.append(("spread: 200 random triangles",[rnd_tri() for _ in range(200)],None))
fams.append(("spread: 60 random P3",[[pid(*v[:2]),pid(*v[1:])] for v in (rng.choice(m,3,replace=False) for _ in range(60))],None))
for r,Pp in [(3,30),(6,30),(3,80)]:
    terms=[]; groups=[]
    for i in range(r):
        c=rng.choice(m,3,replace=False); core=[pid(c[0],c[1]),pid(c[1],c[2]),pid(c[0],c[2])]
        for _ in range(Pp):
            v=int(rng.choice([x for x in range(m) if x not in c])); terms.append(core+[pid(int(c[rng.integers(3)]),v)]); groups.append(i)
    fams.append((f"sunflowers r={r} petals={Pp}",terms,groups))
for name,terms,groups in fams:
    if groups is None: groups=list(range(len(terms)))
    nd,l,L=run(terms,groups,1500)
    out.append(f"VTW(H_97, B={B}, m={m}) {name}: n_H*disc {nd:.3f}, lambda {l:.3f}, Lambda_grp {L:.3f}; n_H*disc/lambda {nd/max(l,1e-9):.3f}, n_H*disc/Lambda_grp {nd/max(L,1e-9):.3f}")
    print(out[-1],flush=True)
open('experiments/s41/r1215_out.txt','w').write("\n".join(out)+"\n")
