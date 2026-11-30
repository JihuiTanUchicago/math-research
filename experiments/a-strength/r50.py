# Round 50. (a) Wick form: Omega invertible, Theta = Omega^-1:
#   Z = det(Omega) * sum over families S of pairwise disjoint monomials of Q of det(Theta[union S]).
# (b) 3^s evaluation: 1 + AB = E(A+B) + E(A) + E(B), so
#   Z(Omega, sum A_i B_i) = sum over c in {A_i+B_i, A_i, B_i}^s of pf(Omega + sum c_i).
import random, itertools
def det2(M):
    M=[r[:] for r in M]; n=len(M)
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return 0
        M[c],M[p]=M[p],M[c]
        for r in range(c+1,n):
            if M[r][c]: M[r]=[a^b for a,b in zip(M[r],M[c])]
    return 1
def inv2(M):
    n=len(M); A=[M[i][:]+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((r for r in range(c,n) if A[r][c]),None)
        if p is None: return None
        A[c],A[p]=A[p],A[c]
        for r in range(n):
            if r!=c and A[r][c]: A[r]=[a^b for a,b in zip(A[r],A[c])]
    return [r[n:] for r in A]
def mat(edges,N):
    M=[[0]*N for _ in range(N)]
    for m in edges:
        i,j=[k for k in range(N) if (m>>k)&1]; M[i][j]^=1; M[j][i]^=1
    return M
def brute(F,N):
    by=[[] for _ in range(N)]
    for m in F: by[(m&-m).bit_length()-1].append(m)
    full=(1<<N)-1
    def rec(cov):
        if cov==full: return 1
        v=(~cov&full); v=(v&-v).bit_length()-1; r=0
        for m in by[v]:
            if m&cov==0: r^=rec(cov|m)
        return r
    return rec(0)
rng=random.Random(5); bad=0; tot=0
while tot<40:
    N=8; Om={sum(1<<i for i in c) for c in itertools.combinations(range(N),2) if rng.random()<0.5}
    Th=inv2(mat(Om,N))
    if Th is None: continue
    Q=[sum(1<<i for i in c) for c in itertools.combinations(range(N),4) if rng.random()<0.08]
    Z=brute(Om|set(Q),N); W=0
    for k in range(len(Q)+1):
        for S in itertools.combinations(Q,k):
            u=0; ok=True
            for m in S:
                if u&m: ok=False; break
                u|=m
            if not ok: continue
            idx=[i for i in range(N) if (u>>i)&1]
            W^=det2([[Th[i][j] for j in idx] for i in idx]) if idx else 1
    tot+=1; bad+=(Z!=W)
print('Wick form mismatches',bad,'/',tot)
def pmul(P,Q):
    out=set()
    for m in P:
        for q in Q:
            if m&q==0: out^={m|q}
    return out
bad=0; tot=0
for trial in range(30):
    N=rng.choice([8,10]); s=rng.choice([1,2,3])
    rq=lambda: {sum(1<<i for i in c) for c in itertools.combinations(range(N),2) if rng.random()<0.4}
    Om=rq(); As=[rq() for _ in range(s)]; Bs=[rq() for _ in range(s)]
    Q=set()
    for A,B in zip(As,Bs): Q^=pmul(A,B)
    Z=brute(Om|Q,N) if not (Om&Q) else None
    Z=brute(set(Om)^Q,N)  # degrees differ, so plain union
    W=0
    for ch in itertools.product(range(3),repeat=s):
        F=set(Om)
        for c,A,B in zip(ch,As,Bs): F^= (A^B) if c==0 else (A if c==1 else B)
        W^=det2(mat(F,N))
    tot+=1; bad+=(Z!=W)
print('3^s evaluation mismatches',bad,'/',tot)
