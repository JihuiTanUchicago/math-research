# Round 1460: coupling x = y AND z (y uniform, z ~ Bernoulli(2p)): |E_p[(-1)^P]| <= E_z[2^(-rank(A_S)/2)].
# Test whether E_z[2^(-rank(A_S)/2)] <= (1-2p^2)^(rank(A)/2) (route to C1376) and compare with exact biases.
import numpy as np, itertools, math
rng=np.random.default_rng(1460)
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
def coupling_bound(A,q):
    N=len(A); tot=0.0
    for mask in range(1<<N):
        S=[i for i in range(N) if mask>>i&1]; s=len(S)
        rk=gf2rank(A[np.ix_(S,S)]) if s>1 else 0
        tot+=q**s*(1-q)**(N-s)*2.0**(-rk/2)
    return tot
def exact_bias(U,b,p):
    N=len(U); X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int64); w=X.sum(1); mu=p**w*(1-p)**(N-w)
    qv=(np.einsum('ij,jk,ik->i',X,U,X)+X@b)%2; return float(np.dot(mu,1-2*qv))
p=math.exp(-2); q=2*p
def run(name,U,b=None):
    N=len(U); b=np.zeros(N,np.int64) if b is None else b; A=(U+U.T)%2; r=gf2rank(A)
    cb=coupling_bound(A,q); ex=abs(exact_bias(U,b,p)); target=(1-2*p*p)**(r/2)
    print(f"{name:26s} N={N:2d} rank={r:2d}: |exact|={ex:.5f}  coupling={cb:.5f}  (1-2p^2)^(r/2)={target:.5f}  coupling<=target: {cb<=target+1e-12}  exact<=target: {ex<=target+1e-12}")
U=np.zeros((4,4),np.int64); U[0,1]=U[1,2]=U[2,3]=1; run("path P4 (w-u-v-x)",U)
for bb in itertools.product([0,1],repeat=4): pass
worst=max((abs(exact_bias(U,np.array(bb),p)),bb) for bb in itertools.product([0,1],repeat=4)); print(f"   P4 worst linear part: |E|={worst[0]:.5f} with b={worst[1]}")
U=np.zeros((2,2),np.int64); U[0,1]=1; run("single pair",U)
U=np.zeros((6,6),np.int64); U[0,1]=U[1,2]=U[2,3]=U[3,4]=U[4,5]=1; run("path P6",U)
U=np.triu(np.ones((8,8),np.int64),1); run("complete K8",U)
U=np.zeros((8,8),np.int64)
for i in range(4): U[2*i,2*i+1]=1
run("inner product 4 pairs",U)
cnt=0; viol_c=0; viol_e=0
for t in range(60):
    N=10; U=np.triu((rng.random((N,N))<rng.choice([0.1,0.2,0.4])).astype(np.int64),1); A=(U+U.T)%2; r=gf2rank(A)
    if r==0: continue
    cb=coupling_bound(A,q); tg=(1-2*p*p)**(r/2); cnt+=1; viol_c+=cb>tg+1e-12
    for bb in range(1<<N if N<=10 else 1):
        pass
    e=max(abs(exact_bias(U,(rng.random(N)<0.5).astype(np.int64),p)) for _ in range(8)); viol_e+=e>tg+1e-12
print(f"random N=10 forms: {cnt} tested; coupling bound exceeds (1-2p^2)^(r/2) in {viol_c}; exact bias (8 random linear parts each) exceeds it in {viol_e}")
