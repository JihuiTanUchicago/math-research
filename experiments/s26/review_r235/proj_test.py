"""R235 review: sanity tests of the generic-projection lemma and the Vandermonde family.
(1) exact: T = G.<k> (rank k) embedded in n^d, integer random pi in {1..N}, projected to m=k^{d-1};
    Q(T')>=k iff the k projected factor vectors are independent in every factor (T' has rank <= k).
(2) exact: Vandermonde family V_t[i,j]=t^{i(j-1)}, i=1..m: for random/adversarial subspaces U of dim m,
    count bad t in 0..P-1, P=(n-1)m(m+1)/2+1 (claim: <= (n-1)m(m+1)/2 bad, so some t works).
(3) numeric: T = G.(<k> (+) R) over R, project to k^2, search witness by Levenberg-Marquardt;
    negative control: real 2x2x2 with hyperdeterminant < 0 (Q_R = 1) embedded and projected.
"""
import random, itertools, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import least_squares

def rank_exact(rows):
    M=[[Fraction(x) for x in r] for r in rows]; r=0
    if not M: return 0
    cols=len(M[0])
    for c in range(cols):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r

def matvec(P,v): return [sum(a*b for a,b in zip(row,v)) for row in P]

random.seed(1)
print("(1) exact rank-k test")
for (k,d,n) in [(2,3,7),(3,3,12),(2,4,10),(3,3,9)]:
    m=k**(d-1); N=2*d*k**(d-1)*m; fails=0; trials=40
    for _ in range(trials):
        # factor vectors with small integer entries; force a dependency-prone structure: sparse
        facs=[[[random.choice([0,0,0,1,-1,2]) for _ in range(n)] for _ in range(k)] for _ in range(d)]
        if any(rank_exact(F)<k for F in facs): continue
        ok=True
        for F in facs:
            P=[[random.randint(1,N) for _ in range(n)] for _ in range(min(m,n))]
            if rank_exact([matvec(P,v) for v in F])<k: ok=False
        fails+= (not ok)
    print(f"  k={k} d={d} n={n} m={m} N={N}: failures {fails}/{trials}")

print("(2) Vandermonde family bad-t counts")
def vand(t,m,n): return [[t**(i*(j)) for j in range(n)] for i in range(1,m+1)]
for (m,n) in [(2,6),(3,7),(4,9)]:
    P=(n-1)*m*(m+1)//2+1; worst=0
    for trial in range(25):
        if trial%2==0:
            B=[[random.randint(-2,2) for _ in range(n)] for _ in range(m)]
        else:  # adversarial: kernel-ish of small Vandermonde / sparse supports
            B=[[0]*n for _ in range(m)]
            for i in range(m):
                for j in random.sample(range(n),2): B[i][j]=random.choice([1,-1])
        if rank_exact(B)<m: continue
        bad=0
        for t in range(P):
            V=vand(t,m,n)
            if rank_exact([matvec(V,b) for b in B])<m: bad+=1  # rank of m x m matrix V*B^T
        worst=max(worst,bad)
    print(f"  m={m} n={n}: P={P}, max #bad t in 0..P-1 = {worst} (bound {P-1})")

print("(3) numeric LM witness search over R")
def contract(T,mats):
    for ax,M in enumerate(mats): T=np.moveaxis(np.tensordot(M,T,axes=(1,ax)),0,ax)
    return T
def find_witness(T,k,starts=30,rng=np.random.default_rng(0)):
    shp=T.shape; D=np.zeros((k,)*3)
    for i in range(k): D[i,i,i]=1
    sizes=[k*s for s in shp]
    def res(x):
        A=x[:sizes[0]].reshape(k,shp[0]); B=x[sizes[0]:sizes[0]+sizes[1]].reshape(k,shp[1]); C=x[sizes[0]+sizes[1]:].reshape(k,shp[2])
        return (contract(T,[A,B,C])-D).ravel()
    best=1e9
    for _ in range(starts):
        r=least_squares(res,rng.standard_normal(sum(sizes)),method='trf',max_nfev=3000,xtol=1e-15,ftol=1e-15,gtol=1e-15)
        best=min(best,np.linalg.norm(r.fun))
        if best<1e-10: break
    return best
rng=np.random.default_rng(5)
k=2; n=7; m=k*k
for case in range(4):
    core=np.zeros((n,n,n))
    for i in range(k): core[i,i,i]=1
    core[k:,k:,k:]=rng.standard_normal((n-k,)*3)
    G=[rng.standard_normal((n,n)) for _ in range(3)]
    T=contract(core,G)
    pis=[rng.integers(1,2*3*k*k*m+1,(m,n)).astype(float) for _ in range(3)]
    Tp=contract(T,pis); Tp/=np.abs(Tp).max()
    print(f"  positive case {case}: projected {Tp.shape}, best residual {find_witness(Tp,k):.2e}")
# negative: real 2x2x2 with Delta<0 : T = e1e1e1 - e1e2e2 - e2e1e2 - e2e2e1 (complex mult) has Q_R=1
c=np.zeros((n,n,n)); c[0,0,0]=1; c[0,1,1]=-1; c[1,0,1]=1; c[1,1,0]=1
G=[rng.standard_normal((n,n)) for _ in range(3)]
T=contract(c,G); pis=[rng.integers(1,49,(m,n)).astype(float) for _ in range(3)]
Tp=contract(T,pis); Tp/=np.abs(Tp).max()
print(f"  negative control (C as R-algebra, Q_R=1): best residual {find_witness(Tp,k):.2e}")
