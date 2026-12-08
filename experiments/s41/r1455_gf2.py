# Round 1455: exact planted-minus-null biases of GF(2) characters chi_S on the slice, and the clique-count parity.
from fractions import Fraction as Fr
from itertools import combinations
from math import comb, exp, log
from mpmath import mp, mpf, binomial as B
mp.dps=50
def hyp_sign(N,K,t):
    # E[(-1)^H], H ~ Hypergeometric(population N, successes K, draws t)
    s=mpf(0)
    for h in range(0,t+1):
        if h<=K and t-h<=N-K: s+=(-1)**h*B(K,h)*B(N-K,t-h)
    return s/B(N,t)
def delta(n,k,m,S):
    V=sorted({v for e in S for v in e}); v=len(V); M=comb(n,2); K2=k*(k-1)//2; s=len(S)
    null=hyp_sign(M,m,s); pl=mpf(0)
    for r in range(0,min(v,k)+1):
        for W in combinations(V,r):
            pW=B(n-v,k-r)/B(n,k)
            Ws=set(W); a=sum(1 for (x,y) in S if x in Ws and y in Ws)
            pl+=pW*(-1)**a*hyp_sign(M-K2,m-K2,s-a)
    return pl-null, null
shapes={"edge":[(0,1)],"2-path":[(0,1),(1,2)],"2-matching":[(0,1),(2,3)],"triangle":[(0,1),(0,2),(1,2)],
 "3-star":[(0,1),(0,2),(0,3)],"4-cycle":[(0,1),(1,2),(2,3),(0,3)],"K4":list(combinations(range(4),2))}
for n in [12,100,1000]:
    k=max(3,round(log(n))); M=comb(n,2); m=round(exp(-2)*M)
    print(f"n={n} k={k} m={m}")
    for name,S in shapes.items():
        d,nl=delta(n,k,m,S); print(f"   {name:10s} Delta={float(d):+.3e}  (null E chi={float(nl):+.3e})")
# clique-count parity (degree C(k,2) GF(2) polynomial): null P[cl_k >= 1] <= E_X[cl_k]; planted count >= 1
for n in [40,10**3,10**6]:
    k=round(log(n)); M=comb(n,2); m=round(exp(-2)*M); K2=k*(k-1)//2
    Ecl=B(n,k)
    for i in range(K2): Ecl*=mpf(m-i)/(M-i)
    print(f"n={n} k={k}: degree C(k,2)={K2}, E_X[cl_k]={float(Ecl):.3e} (advantage of clique-count parity >= 1 - 2 E_X[cl_k] - P_Y[extra cliques], about 1)")
