# Round 1469: unconditional cubic bias bound |E_p[(-1)^C]|^2 <= E_h[ 2^(-rank(M_h restricted to supp h)/2) ],
# M_h_{jk} = sum_i c_{ijk} h_i (alternating matrix of the quadratic part of D_h C), h iid Bernoulli(2p(1-p)). Exact check, N = 10-12.
import numpy as np, itertools, math
rng=np.random.default_rng(1469)
def gf2rank(M):
    M=M.copy()%2; r=0; R,C=M.shape
    for c in range(C):
        piv=[i for i in range(r,R) if M[i,c]]
        if not piv: continue
        M[[r,piv[0]]]=M[[piv[0],r]]
        for i in range(R):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
    return r
p=math.exp(-2); ph=2*p*(1-p)
for N in [10,12]:
    X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int64); w=X.sum(1); mu=p**w*(1-p)**(N-w)
    for t in range(4):
        tri=list({tuple(sorted(rng.choice(N,3,replace=False))) for _ in range(rng.integers(N,4*N))})
        quad=list({tuple(sorted(rng.choice(N,2,replace=False))) for _ in range(rng.integers(0,N))}); lin=rng.integers(0,2,N)
        c=(sum(X[:,i]*X[:,j]*X[:,k] for i,j,k in tri)+sum(X[:,i]*X[:,j] for i,j in quad)+X@lin)%2
        lhs=float(np.dot(mu,1-2*c))**2
        bound=0.0
        for hm in range(1<<N):
            h=X[hm]; wh=ph**h.sum()*(1-ph)**(N-h.sum()); S=np.nonzero(h)[0]
            if len(S)<2: bound+=wh; continue
            M=np.zeros((N,N),np.int64)
            for (i,j,k) in tri:
                for a,b,cc in ((i,j,k),(j,i,k),(k,i,j)):
                    if h[a]: M[b,cc]^=1; M[cc,b]^=1
            bound+=wh*2.0**(-gf2rank(M[np.ix_(S,S)])/2)
        print(f"N={N} form {t}: {len(tri)} cubic monomials: |E_p|^2 = {lhs:.5f} <= bound {bound:.5f}: {lhs<=bound+1e-12}")
