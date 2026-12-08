# Round 1459: exact p-biased bias E_p[(-1)^(x^T A x + b.x)] of GF(2) quadratic forms on N = 16 variables versus GF(2) rank of A,
# testing the conjectured bound |E| <= exp(-c p^2 rank(A)) and the witness-pair bound (1 - 2p^2)^t.
import numpy as np, itertools, math
rng=np.random.default_rng(1459)
N=16; p=math.exp(-2)
X=((np.arange(1<<N)[:,None]>>np.arange(N))&1).astype(np.int64); w=X.sum(1); mu=p**w*(1-p)**(N-w)
def gf2rank(A):
    A=A.copy()%2; r=0; rows,cols=A.shape
    for c in range(cols):
        piv=[i for i in range(r,rows) if A[i,c]]
        if not piv: continue
        A[[r,piv[0]]]=A[[piv[0],r]]
        for i in range(rows):
            if i!=r and A[i,c]: A[i]^=A[r]
        r+=1
    return r
def bias(U,b):   # U upper-triangular 0/1 (quadratic monomials), b linear
    q=(np.einsum('ij,jk,ik->i',X,U,X)+X@b)%2
    return float(np.dot(mu,1-2*q))
rows=[]
def test(name,U,b):
    A=(U+U.T)%2; r=gf2rank(A); e=bias(U,b)
    c=-math.log(abs(e))/(p*p*r) if r>0 and abs(e)>0 else float('inf')
    rows.append((c,name,r,e))
for dens in [0.05,0.1,0.2,0.5]:
    for t in range(30):
        U=np.triu((rng.random((N,N))<dens).astype(np.int64),1); b=(rng.random(N)<0.3).astype(np.int64)
        test(f"random dens {dens}",U,b)
U=np.triu(np.ones((N,N),np.int64),1); test("complete graph",U,np.zeros(N,np.int64))
U=np.zeros((N,N),np.int64); U[:8,8:]=1; test("complete bipartite 8x8",U,np.zeros(N,np.int64))
U=np.zeros((N,N),np.int64)
for i in range(8): U[2*i,2*i+1]=1
test("inner product (8 pairs)",U,np.zeros(N,np.int64))
for i in range(8): pass
b=np.ones(N,np.int64); test("inner product + all linear",U,b)
rows.sort()
print(f"N={N} p={p:.4f}: smallest c = -log|E|/(p^2 rank) over {len(rows)} forms (bound exp(-c p^2 rank) holds with c = min):")
for c,name,r,e in rows[:8]: print(f"   c={c:.3f}  {name:28s} rank={r:2d} E={e:+.4f}")
print("   ...")
for c,name,r,e in rows:
    if name.startswith(("complete","inner")): print(f"   c={c:.3f}  {name:28s} rank={r:2d} E={e:+.4f}")
print(f"witness-pair bound for 8 pairs: (1-2p^2)^8 = {(1-2*p*p)**8:.4f}")
