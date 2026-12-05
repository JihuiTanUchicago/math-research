# Referee test for R234 over F_2: exact Pr[random (A_1,...,A_{d-1}) extends to a witness] (d=3),
# and min over witnesses of Pr[random A_1 completes (A_2*,A_3*)], vs bounds 2^{-k^3}, 2^{-2k^3}.
import itertools, random, sys
import numpy as np
def mats(k,n):
    for bits in itertools.product([0,1],repeat=k*n):
        yield np.array(bits,dtype=np.int64).reshape(k,n)
def rank2(M):
    M=M.copy()%2; r=0; rows,cols=M.shape
    for c in range(cols):
        p=[i for i in range(r,rows) if M[i,c]]
        if not p: continue
        M[[r,p[0]]]=M[[p[0],r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
        if r==rows: break
    return r
def extends(T,A,B,k):
    # v_{ij} = T(a_i,b_j,.) ; need diag independent mod offdiag span
    V=np.einsum('ia,jb,abc->ijc',A,B,T)%2
    off=[V[i,j] for i in range(k) for j in range(k) if i!=j]
    dia=[V[i,i] for i in range(k)]
    ro=rank2(np.array(off)) if off else 0
    return rank2(np.array(off+dia))==ro+k
def unit(k):
    U=np.zeros((k,k,k),dtype=np.int64)
    for i in range(k): U[i,i,i]=1
    return U
def run(n,k,seed,trials=None):
    rng=np.random.default_rng(seed)
    T=rng.integers(0,2,(n,n,n))
    As=list(mats(k,n))
    good=0; tot=0
    pairs=[(A,B) for A in As for B in As] if trials is None else [(As[rng.integers(len(As))],As[rng.integers(len(As))]) for _ in range(trials)]
    witAB=[]
    for A,B in pairs:
        tot+=1
        if extends(T,A,B,k): good+=1; witAB.append((A,B))
    res=dict(n=n,k=k,seed=seed,p_pair=good/tot,bound_pair=2.0**(-2*k**3))
    if good and k==2:
        # min over witnesses (B*,C*) of Pr_A[A completes]; enumerate C* for a few witness pairs
        U=unit(k); minp=1.0; cnt=0
        for (A0,B0) in witAB[:40]:
            for C in As:
                if (np.einsum('ia,jb,kc,abc->ijk',A0,B0,C,T)%2==U).all():
                    # fraction of A completing (B0,C)
                    W=np.einsum('jb,kc,abc->ajk',B0,C,T)%2   # n x k x k
                    f=sum(((np.einsum('ia,ajk->ijk',A,W)%2)==U).all() for A in As)/len(As)
                    minp=min(minp,f); cnt+=1; break
        res.update(min_pr_A1=minp,bound_A1=2.0**(-k**3),witnesses_checked=cnt)
    return res
for n,k in [(3,2),(4,2),(3,3)]:
    for s in range(4 if k==2 else 2):
        print(run(n,k,s), flush=True)
