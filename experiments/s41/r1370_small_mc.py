# Small check of the clique-family counterexample: F = all l-subsets of U (|U| = u), G(u, p) Monte Carlo.
# For every kernel size b, estimate P[some A in F with A > B has K_A present | K_B present] (B a fixed b-set, forced clique).
import numpy as np, itertools, math
rng=np.random.default_rng(1370)
def run(u,l,p,M=20000):
    subs={b:[c for c in itertools.combinations(range(u),l) if set(range(b))<=set(c)] for b in range(l)}
    pairs={b:[[(i,j) for i,j in itertools.combinations(c,2)] for c in subs[b]] for b in range(l)}
    out=[]
    for b in range(l):
        hit=0
        idx=[np.array(pp) for pp in pairs[b]]
        for _ in range(M):
            A=np.triu(rng.random((u,u))<p,1); A=A|A.T
            A[:b,:b]=True
            if any(A[ix[:,0],ix[:,1]].all() for ix in idx): hit+=1
        mark=math.comb(u-b,l-b)*p**(math.comb(l,2)-math.comb(b,2))
        out.append((b,hit/M,mark))
    return out
for (u,l,p) in [(11,5,0.5),(16,6,0.5),(9,4,0.3)]:
    print(f"u={u} l={l} p={p} |F|={math.comb(u,l)} |F| p^C(l,2)={math.comb(u,l)*p**math.comb(l,2):.3f}")
    for b,pr,mk in run(u,l,p,M=4000 if u>12 else 20000):
        print(f"   kernel size b={b}: P[some petal clique | K_B] = {pr:.4f} (Markov bound {mk:.3f})")
