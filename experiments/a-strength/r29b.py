# Check: over F2, E(A^B) = 1 + A^B for 2-forms A, B, hence for Q = sum_i A_i B_i,
#   Z(Omega,Q) = sum over subsets S of top coefficient of E(Omega) * prod_{i in S} A_i B_i.
from dc import *
from grassmann import brute
import random, itertools
rng=random.Random(30)
def wedge(A,B):
    out=set()
    for a in A:
        for b in B:
            if a&b==0: out^={a|b}
    return out
def Eform(T):
    out={0}
    for m in T: out=out^wedge(out,{m})
    return out
ok=tot=0; nz=0; e_ok=e_tot=0
for trial in range(60):
    N=rng.choice([8,10]); s=rng.choice([1,2,3])
    mon2=[(1<<i)|(1<<j) for i in range(N) for j in range(i)]
    As=[{m for m in mon2 if rng.random()<0.3} for _ in range(s)]; Bs=[{m for m in mon2 if rng.random()<0.3} for _ in range(s)]
    Q=set()
    for A,B in zip(As,Bs): Q^=wedge(A,B)
    # identity E(AB) = 1 + AB for a single product
    AB=wedge(As[0],Bs[0]); e_tot+=1; e_ok+=(Eform(AB)==({0}^AB))
    Om={m for m in mon2 if rng.random()<0.4}
    EO=Eform(Om); full=(1<<N)-1; z=0
    for r in range(s+1):
        for S in itertools.combinations(range(s),r):
            P=set(EO)
            for i in S: P=wedge(wedge(P,As[i]),Bs[i])
            z^=(full in P)
    zb=brute(Om,Q,N); tot+=1; ok+=(z==zb); nz+=zb
print("E(A^B) == 1 + A^B:",e_ok,"/",e_tot)
print("Z via 2^s expansion == brute force:",ok,"/",tot,"nonzero",nz)
