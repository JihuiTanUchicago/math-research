from r31 import *
import random
rng=random.Random(40)
def formval(F,al,be):
    v=0
    for m in F:
        i=(m&-m).bit_length()-1; j=m.bit_length()-1
        v^=((al>>i&1)&(be>>j&1))^((al>>j&1)&(be>>i&1))
    return v
for N,s in [(14,2),(20,3),(16,2)]:
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    As=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.5} for _ in range(s)]
    Q=set()
    for A,B in zip(As,Bs): Q^=wedge(A,B)
    D=pair_tables(Q,N); Z=[0]*N
    hist_true={}; hist_false={}
    for t in range(4000):
        al=rng.randrange(1,1<<N); be=rng.randrange(1,1<<N)
        R=[0]*N
        for a in range(N):
            if al>>a&1:
                for b in range(N):
                    if be>>b&1 and a!=b:
                        M=D.get((min(a,b),max(a,b)),Z)
                        for i in range(N): R[i]^=M[i]
        rk=rank_rows(R)
        true=all(formval(F,al,be)==0 for F in As+Bs)
        h=hist_true if true else hist_false
        h[rk]=h.get(rk,0)+1
    print("N",N,"s",s,"rank histogram, pairs in T:",dict(sorted(hist_true.items())),"| pairs not in T:",dict(sorted(hist_false.items())))
