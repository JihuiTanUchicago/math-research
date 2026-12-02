import itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
exec(open('r580_asym.py').read().split('# sanity')[0])
E=[('v0','v1','p01'),('p12','v1','v2'),('v3','p23','v2'),('v3','v4','p34')]
def power(n): return [tuple(tuple(e[i] for e in c) for i in range(3)) for c in itertools.product(E,repeat=n)]
def sc(S):
    keys=sorted({(i,s[i]) for s in S for i in range(3)},key=str); A=np.zeros((len(S),len(keys)))
    for r,s in enumerate(S):
        for i in range(3): A[r,keys.index((i,s[i]))]=1
    res=milp(np.ones(len(keys)),constraints=LinearConstraint(A,1,np.inf),integrality=np.ones(len(keys)),bounds=Bounds(0,1)); return round(res.fun)
for n in [1,2,3]: print(f"path tensor power {n}: sc = SR = {sc(power(n))}, Q~^n = {2**(1.5*n):.2f}",flush=True)
for k in [12,15,18]:
    vs=list(range(k)); parts=[[v for v in vs if v%3==i] for i in range(3)]
    h=hstar(support(parts,[(min(i,(i+1)%k),max(i,(i+1)%k)) for i in range(k)])); print(f"C{k}: Q~ {2**h:.4f}, (k/3)*2^h(1/3) = {k/3*2**(-(1/3)*math.log2(1/3)-(2/3)*math.log2(2/3)):.4f}",flush=True)
