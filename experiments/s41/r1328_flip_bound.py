# Depth-free bound from Lemma TAILF: for Boolean g on subsets of K (any depth), Tail_{v0}(g) = 0 if g is constant on subsets of K,
# and |Tail_{v0}(g)| <= B(k, v0) = 1 + sum_{i < v0} C(k, i) C(k-i-1, v0-i-1) otherwise. Also the exact maximum over monotone g
# for small k (brute force over up-sets is too large; use threshold-of-size functions g = [|V| >= s] and random monotone g).
import math, itertools, random
def B(k,v0): return 1+sum(math.comb(k,i)*math.comb(k-i-1,v0-i-1) for i in range(v0))
for v0 in [3,5,7]:
    print(f"v0={v0}:", [(k,B(k,v0), round(B(k,v0)/k**(v0-1),3)) for k in [8,16,32,64]])
k=8; masks=range(1<<k); pc=[bin(U).count('1') for U in masks]
def tail(G,v0):
    G=list(G)
    for i in range(k):
        for U in masks:
            if U>>i&1: G[U]-=G[U^(1<<i)]
    return sum(G[U] for U in masks if pc[U]>=v0)
rng=random.Random(1328)
for v0 in [5,7]:
    best=0
    for s in range(1,k+1): best=max(best,abs(tail([int(pc[U]>=s) for U in masks],v0)))
    for _ in range(300):   # random monotone g: up-closure of random sets
        gens=[rng.randrange(1<<k) for _ in range(rng.randint(1,6))]
        g=[int(any(U&x==x for x in gens)) for U in masks]
        best=max(best,abs(tail(g,v0)))
    print(f"k=8 v0={v0}: max |Tail| found = {best}, bound B = {B(8,v0)}")
