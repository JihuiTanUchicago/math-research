# Parity bias of the triangle count of G(n, 1/2).
# (A) Exact E(-1)^T for n <= 8 via one-vertex reduction: E(-1)^T = E_{X'} (-1)^{T(X')} E_y (-1)^{Q_{X'}(y)}, Q(y) = sum_{u<w} y_u y_w X'_uw.
# (B) Bound |E(-1)^T| <= E_{X'} 2^(-rank_GF2(A(X'))/2) (Gauss sum of the quadratic form Q; A(X') alternating over GF(2)): Monte Carlo of
#     the right side for n up to 80, compared with 2^(-(n-1)/2); also with K = 4 vertices removed (conditioning on pairs touching K).
import numpy as np, itertools, sys
def tri_parity(A):  # A: (B, m, m) 0/1 int
    return (np.einsum('bij,bjk,bki->b',A,A,A)//6)&1
def gf2_rank(M):
    M=M.copy()%2; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i; break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
        if r==rows: break
    return r
print("(A) exact")
for n in range(3,9):
    m=n-1; pairs=list(itertools.combinations(range(m),2)); P=len(pairs)
    ys=np.array(list(itertools.product([0,1],repeat=m)),dtype=np.int64)  # (2^m, m)
    total=0.0; chunk=1<<14
    for start in range(0,1<<P,chunk):
        idx=np.arange(start,min(start+chunk,1<<P))
        bits=((idx[:,None]>>np.arange(P))&1).astype(np.int64)
        A=np.zeros((len(idx),m,m),dtype=np.int64)
        for k,(a,b) in enumerate(pairs): A[:,a,b]=bits[:,k]; A[:,b,a]=bits[:,k]
        par=tri_parity(A)
        Q=(np.einsum('yi,bij,yj->by',ys,A,ys)//2)&1   # sum_{u<w} y_u y_w A_uw mod 2
        g=np.mean(1-2*Q,axis=1)
        total+=np.sum((1-2*par)*g)
    print(f"n={n}: E(-1)^T = {total/(1<<P):.6g}   2^(-(n-1)/2) = {2**(-(n-1)/2):.4g}")
print("(B) Monte Carlo of E 2^(-rank/2)")
rng=np.random.default_rng(1309)
for n in [10,20,40,80]:
    for removed in [1,5]:
        m=n-removed; S=400; vals=[]
        for s in range(S):
            A=np.triu(rng.integers(0,2,(m,m)),1); A=(A+A.T)%2
            vals.append(2.0**(-gf2_rank(A)/2))
        print(f"n={n}, star over {m} vertices: E 2^(-rank/2) = {np.mean(vals):.3e}, 2^(-m/2) = {2**(-m/2):.3e}, ratio = {np.mean(vals)/2**(-m/2):.3f}")
