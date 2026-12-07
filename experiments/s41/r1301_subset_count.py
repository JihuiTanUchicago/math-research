# (A) Lemma DIFF-Phi check: for Phi(U) = sum_T c_T [T inside U] (|T| <= t) on subsets of K and any weights w_1..w_R (R > max Phi),
#     sum_r w_r Tail_{v0}([Phi >= r]) = sum_{j >= 0} (Delta^j w)_1 Tail_{v0}(C(Phi, j+1)), and only j >= ceil(v0/t) - 1 contribute.
# (B) Binomial threshold laws of subset-count gates: max_r |Delta^j w|_r / max w over a window of length m = 12 around the centre and at
#     z = 2 standard deviations, for |S| p'(1-p') = sigma^2, compared with sigma^(-j).
import itertools, math, random
from math import comb, lgamma, log, exp, sqrt
rng=random.Random(1301); k=7; K=list(range(k)); subs=[frozenset(U) for j in range(k+1) for U in itertools.combinations(K,j)]
def tail(G,v0):
    return sum(sum((-1)**(len(U)-len(V))*G[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j)) for U in subs if len(U)>=v0)
ok=True; nonzero_low=0
for trial in range(25):
    t=rng.choice([2,3]); mons=[frozenset(rng.sample(K,rng.randint(2,t))) for _ in range(rng.randint(3,8))]
    Phi={U:sum(1 for m in mons if m<=U) for U in subs}; R=max(Phi.values())+1
    w=[rng.randint(-20,20) for _ in range(R)]
    v0=rng.randint(3,6)
    lhs=sum(w[r-1]*tail({U:int(Phi[U]>=r) for U in subs},v0) for r in range(1,R+1))
    diffs=[w[:]]
    for j in range(1,R): diffs.append([diffs[-1][i+1]-diffs[-1][i] for i in range(len(diffs[-1])-1)])
    rhs=0
    for j in range(R):
        tj=tail({U:comb(Phi[U],j+1) for U in subs},v0)
        if j < math.ceil(v0/t)-1 and tj!=0: nonzero_low+=1
        rhs+=diffs[j][0]*tj
    ok&=(lhs==rhs)
print("(A) identity on 25 random instances:",ok,"; low-order (j < ceil(v0/t)-1) tails nonzero:",nonzero_low)
print("(B)")
def pmf(Nn,p,x): return exp(lgamma(Nn+1)-lgamma(x+1)-lgamma(Nn-x+1)+x*log(p)+(Nn-x)*log(1-p))
for S in [100,1000,10000,100000]:
    p=0.5; mu=S*p; sg=sqrt(S*p*(1-p))
    for z in [0,2]:
        c=int(round(mu+z*sg)); w=[pmf(S,p,c-r) for r in range(1,13)]
        out=[]
        d=w[:]
        for j in range(1,5):
            d=[d[i+1]-d[i] for i in range(len(d)-1)]
            out.append(max(abs(x) for x in d)/max(w)*sg**j)
        print(f"|S|={S} sigma={sg:.2f} z={z}: max|Delta^j w|/max w * sigma^j for j=1..4: {[round(x,3) for x in out]}")
