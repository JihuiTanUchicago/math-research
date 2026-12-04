# Does det(Phi) divide det R(Phi), R(Phi) = X^T diag(Phi,..,Phi) Z (X, Z: n^2 x r)?  Test: det R on random singular Phi.
import random, sys
p=10007; n=int(sys.argv[1]); r=int(sys.argv[2]); trials=int(sys.argv[3])
def det(M):
    M=[row[:] for row in M]; m=len(M); d=1
    for c in range(m):
        piv=next((i for i in range(c,m) if M[i][c]%p),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d=d*M[c][c]%p; inv=pow(M[c][c],p-2,p)
        for i in range(c+1,m):
            f=M[i][c]*inv%p
            if f: M[i]=[(a-f*b)%p for a,b in zip(M[i],M[c])]
    return d%p
rnd=lambda a,b:[[random.randrange(p) for _ in range(b)] for _ in range(a)]
def mul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B)))%p for j in range(len(B[0]))] for i in range(len(A))]
nz_sing=0; nz_gen=0
for t in range(trials):
    X=rnd(n*n,r); Z=rnd(n*n,r)
    U=rnd(n,n-1); W=rnd(n-1,n); Phi=mul(U,W)  # rank <= n-1
    D=[[0]*(n*n) for _ in range(n*n)]
    for s in range(n):
        for a in range(n):
            for b in range(n): D[s*n+a][s*n+b]=Phi[a][b]
    Xt=[list(c) for c in zip(*X)]
    R=mul(mul(Xt,D),Z)
    if det(R): nz_sing+=1
print(f"n={n} r={r}: det R nonzero at singular Phi in {nz_sing}/{trials} trials")
