# Loss per independent statistic (C1286 restricted). Base statistics Psi_1..Psi_d on subsets U of K (|K| = 7), each a sum of random
# monomials of size 2 (t = 2). Gates f_i = [a_i . (Psi(U) + psi) >= theta_i], a_i in {1,2}^d, k gates, combined by h = [at least s of k].
# Weighted function G(U) = sum_{psi in box} prod_l lambda^(psi_l) h(...), box [-B, B]^d. Exact rational arithmetic.
# Fitted exponent of |Tail_{v0}(G)| between lambda - 1 = 1/1000 and 1/10000, compared with ceil(v0/t) - d and ceil(v0/t) - k.
import itertools, math, random
from fractions import Fraction as Fr
rng=random.Random(1293)
k_=7; K=list(range(k_)); subs=[frozenset(U) for j in range(k_+1) for U in itertools.combinations(K,j)]
def tail(G,v0):
    tot=Fr(0)
    for U in subs:
        if len(U)>=v0:
            tot+=sum((-1)**(len(U)-len(V))*G[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j))
    return tot
def run(d,k,v0,B):
    mons=[[frozenset(rng.sample(K,2)) for _ in range(5)] for l in range(d)]
    a=[[rng.choice([1,2]) for l in range(d)] for i in range(k)]
    th=[rng.randint(-2,4) for i in range(k)]; s=(k+1)//2
    Psi={U:[sum(1 for m in mons[l] if m<=U) for l in range(d)] for U in subs}
    vals=[]
    for e in [Fr(1,1000),Fr(1,10000)]:
        lam=1+e; pw={x:lam**x for x in range(-B,B+1)}
        G={}
        for U in subs:
            tot=Fr(0); P=Psi[U]
            for psi in itertools.product(range(-B,B+1),repeat=d):
                cnt=sum(1 for i in range(k) if sum(a[i][l]*(P[l]+psi[l]) for l in range(d))>=th[i])
                if cnt>=s:
                    w=Fr(1)
                    for l in range(d): w*=pw[psi[l]]
                    tot+=w
            G[U]=tot
        vals.append(abs(tail(G,v0)))
    if vals[1]==0: return float('nan')
    return math.log10(vals[0]/vals[1])
import sys
CASES=[(1,2,12),(1,4,12),(1,6,12),(2,2,8),(2,4,8),(2,6,8)] if len(sys.argv)<2 else [(2,2,20),(2,4,20),(2,6,20)]
for d,k,B in CASES:
    for v0 in [5,7]:
        ex=run(d,k,v0,B)
        print(f"d={d} k={k} v0={v0}: fitted exponent {ex:.3f}; ceil(v0/2)-d = {math.ceil(v0/2)-d}; ceil(v0/2)-k = {math.ceil(v0/2)-k}")
