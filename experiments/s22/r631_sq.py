# tau(H x H) for k-partite H (Kronecker square: parts V_f x V_f, edges = pairs of edges).
# Compare with tau*nu, tau*tau_frac, tau^2. sr(T_H^{(x)2}) = tau(H^2) (private index pairs stay private).
import random, itertools, numpy as np, sys
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
def tau_lp(E, integral=True):
    verts=sorted({(f,e[f]) for e in E for f in range(len(e))}); idx={v:i for i,v in enumerate(verts)}
    A=np.zeros((len(E),len(verts)))
    for r,e in enumerate(E):
        for f,v in enumerate(e): A[r,idx[(f,v)]]=1
    if integral:
        res=milp(c=np.ones(len(verts)),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(verts)),bounds=Bounds(0,1))
    else:
        res=linprog(np.ones(len(verts)),A_ub=-A,b_ub=-np.ones(len(E)),bounds=(0,1))
    return res.fun
def nu(E):
    # max matching by ILP
    verts=sorted({(f,e[f]) for e in E for f in range(len(e))}); idx={v:i for i,v in enumerate(verts)}
    A=np.zeros((len(verts),len(E)))
    for r,e in enumerate(E):
        for f,v in enumerate(e): A[idx[(f,v)],r]=1
    res=milp(c=-np.ones(len(E)),constraints=LinearConstraint(A,0,1),integrality=np.ones(len(E)),bounds=Bounds(0,1))
    return -res.fun
rng=random.Random(int(sys.argv[1])); k=int(sys.argv[2])
for t in range(int(sys.argv[3])):
    n=rng.randint(3,5)
    E=sorted({tuple(rng.randrange(n) for _ in range(k)) for _ in range(rng.randint(n,2*n+2))})
    E2=[tuple((e[f],g[f]) for f in range(k)) for e in E for g in E]
    t1=round(tau_lp(E)); tf=tau_lp(E,False); v=round(nu(E)); t2=round(tau_lp(E2)); tf2=tau_lp(E2,False)
    print(f"|E|={len(E)} tau={t1} tau*={tf:.3f} nu={v} | tau(H^2)={t2} tau*(H^2)={tf2:.3f} tau*nu={t1*v} tau*tau*={t1*tf:.2f} tau^2={t1*t1} tau*^2={tf*tf:.3f}",flush=True)
