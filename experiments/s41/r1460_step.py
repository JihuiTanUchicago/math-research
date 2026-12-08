# Round 1460: test the one-step inequality f(A) <= (1 - q^2/2) f(A') for the symplectic (Schur) complement A' of a pair (u,v), A_uv = 1,
# where f(A) = E_S[2^(-rank(A_S)/2)], S ~ q-random subset (q = 2p). If it holds for every such pair, C1376 follows by induction.
import numpy as np, math
from r1460_coupling import gf2rank, coupling_bound
rng=np.random.default_rng(14602)
p=math.exp(-2); q=2*p
def schur(A,u,v):
    N=len(A); rest=[i for i in range(N) if i not in (u,v)]
    B=A.copy()
    for i in rest:
        for j in rest:
            B[i,j]=(A[i,j]+A[i,u]*A[v,j]+A[i,v]*A[u,j])%2
    return B[np.ix_(rest,rest)]
worst=0; tests=0; fails=0
for t in range(80):
    N=rng.integers(4,10); U=np.triu((rng.random((N,N))<rng.choice([0.15,0.3,0.5])).astype(np.int64),1); A=(U+U.T)%2
    fA=coupling_bound(A,q)
    for u in range(N):
        for v in range(u+1,N):
            if not A[u,v]: continue
            Ap=schur(A,u,v); fAp=coupling_bound(Ap,q) if len(Ap)>0 else 1.0
            ratio=fA/((1-q*q/2)*fAp); tests+=1; worst=max(worst,ratio); fails+=ratio>1+1e-12
print(f"{tests} (form, pair) tests: max f(A)/((1-q^2/2) f(A')) = {worst:.5f}; violations: {fails}")
# existence of a good pair for each form
rng=np.random.default_rng(14603); bad_forms=0; forms=0
for t in range(120):
    N=rng.integers(4,10); U=np.triu((rng.random((N,N))<rng.choice([0.15,0.3,0.5,0.8])).astype(np.int64),1); A=(U+U.T)%2
    pairs=[(u,v) for u in range(N) for v in range(u+1,N) if A[u,v]]
    if not pairs: continue
    fA=coupling_bound(A,q); forms+=1
    best=min(fA/((1-q*q/2)*(coupling_bound(schur(A,u,v),q) if N>2 else 1.0)) for u,v in pairs)
    bad_forms+=best>1+1e-12
print(f"{forms} forms: forms with no good pair (all pairs violate the one-step inequality): {bad_forms}")
