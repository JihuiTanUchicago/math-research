# Independent checks for R229: (1) N(phi) divisible by prod m_j! over Z (d=3,5), and N(phi)=0 for noninjective phi when d even;
# (2) full composite identity Det(<A1..Ad>T) = sum_{phi fibres<p} sum_J ... mod p, for d=3 and d=5.
import itertools, random, sys
from math import prod, factorial
random.seed(int(sys.argv[1]))
def sgn(s):
    c=sum(1 for i in range(len(s)) for j in range(i+1,len(s)) if s[i]>s[j]); return -1 if c%2 else 1
def Det(S,q,d):  # S dict index-tuple -> int, signs in factors 2..d
    P=list(itertools.permutations(range(q))); tot=0
    for sig in itertools.product(P,repeat=d-1):
        s=prod(sgn(x) for x in sig)
        tot+=s*prod(S[(i,)+tuple(x[i] for x in sig)] for i in range(q))
    return tot
def Nphi(X,phi,q,d):
    return Det({(i,)+r:X[(phi[i],)+r] for i in range(q) for r in itertools.product(range(q),repeat=d-1)},q,d)
bad1=0; tests1=0
for d in (3,4,5):
    for _ in range(30 if d<5 else 8):
        q=3; n=2
        X={c:random.randint(-3,3) for c in itertools.product(*([range(n)]+[range(q)]*(d-1)))}
        for phi in itertools.product(range(n),repeat=q):
            v=Nphi(X,phi,q,d); m=[phi.count(a) for a in set(phi)]; tests1+=1
            if d%2==1 and v%prod(factorial(x) for x in m): bad1+=1
            if d%2==0 and max(m)>1 and v!=0: bad1+=1
print('divisibility/vanishing tests',tests1,'bad',bad1)
# (2) composite identity
bad2=0; t2=0
for p,d,q,ns in [(3,3,3,(3,4,4)),(2,3,2,(3,3,3)),(3,5,3,(2,3,3,3,3)),(2,5,2,(3,2,3,2,3))]:
    for _ in range(6 if d==5 else 20):
        T={c:random.randrange(p) for c in itertools.product(*[range(x) for x in ns])}
        A=[[[random.randrange(p) for _ in range(ns[k])] for _ in range(q)] for k in range(d)]
        # S = (A1 x ... x Ad) T
        S={}
        for idx in itertools.product(range(q),repeat=d):
            S[idx]=sum(T[c]*prod(A[k][idx[k]][c[k]] for k in range(d)) for c in T if T[c])%p
        lhs=Det(S,q,d)%p
        rhs=0
        def det(M):
            P=list(itertools.permutations(range(len(M)))); return sum(sgn(s)*prod(M[i][s[i]] for i in range(len(M))) for s in P)
        Js=[list(itertools.combinations(range(ns[k]),q)) for k in range(1,d)]
        for phi in itertools.product(range(ns[0]),repeat=q):
            if max(phi.count(a) for a in set(phi))>=p: continue
            a1=prod(A[0][i][phi[i]] for i in range(q))
            if a1%p==0: continue
            for J in itertools.product(*Js):
                c=prod(det([[A[k+1][i][J[k][j]] for j in range(q)] for i in range(q)]) for k in range(d-1))
                if c%p==0: continue
                sub={(i,)+r:T[(phi[i],)+tuple(J[k][r[k]] for k in range(d-1))] for i in range(q) for r in itertools.product(range(q),repeat=d-1)}
                rhs+=a1*c*Det(sub,q,d)
        t2+=1
        if (lhs-rhs)%p: bad2+=1
print('composite identity tests',t2,'mismatches',bad2)
