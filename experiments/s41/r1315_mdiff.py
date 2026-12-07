# Lemma MDIFF check: for count statistics Phi_1, Phi_2 on subsets of K and any weights w(r1, r2) on [1,R1] x [1,R2]:
#   sum_{r} w(r) Tail([Phi_1 >= r1][Phi_2 >= r2]) = sum_{j1, j2} (Delta_1^j1 Delta_2^j2 w)(1, 1) Tail(C(Phi_1, j1+1) C(Phi_2, j2+1)),
# and Tail(C(Phi_1, j1+1) C(Phi_2, j2+1)) = 0 unless t (j1 + j2 + 2) >= v0. Exact integer arithmetic.
import itertools, math, random
rng=random.Random(1315); k=7; K=list(range(k)); subs=[frozenset(U) for j in range(k+1) for U in itertools.combinations(K,j)]
def tail(G,v0):
    return sum(sum((-1)**(len(U)-len(V))*G[frozenset(V)] for j in range(len(U)+1) for V in itertools.combinations(sorted(U),j)) for U in subs if len(U)>=v0)
ok=True; low=0
for trial in range(12):
    t=2; m1=[frozenset(rng.sample(K,2)) for _ in range(rng.randint(2,5))]; m2=[frozenset(rng.sample(K,2)) for _ in range(rng.randint(2,5))]
    P1={U:sum(1 for m in m1 if m<=U) for U in subs}; P2={U:sum(1 for m in m2 if m<=U) for U in subs}
    R1=max(P1.values())+1; R2=max(P2.values())+1
    w=[[rng.randint(-9,9) for _ in range(R2)] for _ in range(R1)]
    v0=rng.randint(3,6)
    lhs=sum(w[a-1][b-1]*tail({U:int(P1[U]>=a and P2[U]>=b) for U in subs},v0) for a in range(1,R1+1) for b in range(1,R2+1))
    def mdiff(j1,j2):
        return sum((-1)**(j1-i1+j2-i2)*math.comb(j1,i1)*math.comb(j2,i2)*w[i1][i2] for i1 in range(j1+1) for i2 in range(j2+1))
    rhs=0
    for j1 in range(R1):
        for j2 in range(R2):
            tj=tail({U:math.comb(P1[U],j1+1)*math.comb(P2[U],j2+1) for U in subs},v0)
            if t*(j1+j2+2)<v0 and tj!=0: low+=1
            rhs+=mdiff(j1,j2)*tj
    ok&=(lhs==rhs)
print("MDIFF identity on 12 random instances:",ok,"; low-order tails nonzero:",low)
