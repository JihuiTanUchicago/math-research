# nu(H (x) H) for 3-partite H vs nu(H)^2 and fractional nu*(H)^2  (Q(T_H^2) = nu(H^2) by R121)
import itertools, random, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
def matching(H,frac=False):
    V=sorted({(f,e[f]) for e in H for f in range(3)}); A=np.zeros((len(V),len(H)))
    for j,e in enumerate(H):
        for f in range(3): A[V.index((f,e[f])),j]=1
    if frac:
        r=linprog(-np.ones(len(H)),A_ub=A,b_ub=np.ones(len(V)),bounds=(0,1)); return -r.fun
    r=milp(-np.ones(len(H)),constraints=LinearConstraint(A,0,1),integrality=np.ones(len(H)),bounds=Bounds(0,1)); return round(-r.fun)
def square(H): return [tuple((a[f],b[f]) for f in range(3)) for a in H for b in H]
rng=random.Random(2); rows=[]
for t in range(40):
    n=rng.randint(2,4); H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(3,9))})
    v=matching(H); vs=matching(H,True); v2=matching(square(H))
    rows.append((v,vs,v2)); 
for r in rows[:15]: print("nu=%d nu*=%.2f nu(H^2)=%d nu^2=%d nu*^2=%.2f"%(r[0],r[1],r[2],r[0]**2,r[1]**2))
print("cases nu(H^2) > nu^2:",sum(1 for v,vs,v2 in rows if v2>v*v),"of",len(rows),"; nu(H^2) == floor(nu*^2):",sum(1 for v,vs,v2 in rows if v2==int(vs*vs+1e-9)))
print("--- balanced search: nu(H) < n but H^2 has a perfect matching?")
rng=random.Random(5); found=0; tot=0
for t in range(300):
    n=3; H=sorted({tuple(rng.randrange(n) for _ in range(3)) for _ in range(rng.randint(5,10))})
    if any(len({e[f] for e in H})<n for f in range(3)): continue
    v=matching(H)
    if v>=n: continue
    tot+=1; v2=matching(square(H))
    if v2==n*n: found+=1; print("H",H,"nu",v,"nu(H^2)",v2)
print("instances with nu<n:",tot,"; with perfect H^2:",found)
