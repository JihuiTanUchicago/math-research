# sc(Phi_G x Phi_G) = SR(T_G (x) T_G) (tight -> antichain -> Sawin-Tao) versus VC, nu, |E|, Q~^2
import itertools, numpy as np, math, sys
from scipy.optimize import milp, LinearConstraint, Bounds
exec(open('r580_asym.py').read().split('# sanity')[0])
def sc(S,timelimit=120):
    keys={}; rows=[]
    for s in S:
        rows.append([keys.setdefault((i,s[i]),len(keys)) for i in range(3)])
    A=np.zeros((len(S),len(keys)))
    for r,cs in enumerate(rows): A[r,cs]=1
    res=milp(np.ones(len(keys)),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(keys)),bounds=Bounds(0,1),options={'time_limit':timelimit})
    return round(res.fun), res.status
def sq(T): return [tuple((a[i],b[i]) for i in range(3)) for a in T for b in T]
rng=random.Random(5); out=[]
cases=[]
for k in range(2,9):
    vs=list(range(k+1)); cases.append((f"path{k}",[[v for v in vs if v%3==i] for i in range(3)],[(i,i+1) for i in range(k)]))
for k in [3,6,9]:
    vs=list(range(k)); cases.append((f"C{k}",[[v for v in vs if v%3==i] for i in range(3)],[(min(i,(i+1)%k),max(i,(i+1)%k)) for i in range(k)]))
for n_per in [2,3,4]:
    for s in range(4): parts,E=graph(n_per,3,77*n_per+s); cases.append((f"rand{n_per}.{s}",parts,E))
for name,parts,E in cases:
    T=support(parts,E); v=vc(sum(len(p) for p in parts),E); h=hstar(T); s2,st=sc(sq(T))
    print(f"{name:9s} |E| {len(E):2d} nu {nu(E)} VC {v} VC^2 {v*v:3d} sc(Phi^2) {s2:3d}{'' if st==0 else '?'} Q~^2 {4**h:6.2f}",flush=True)
