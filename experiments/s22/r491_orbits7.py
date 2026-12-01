"""Round 491: representatives of the 11 nonzero GL7(F2)-orbits of cubics in E = Lambda(F2^7) (count 11 from arXiv:2606.28473, Table 1).
Invariant: histogram over v != 0 of rank of the contraction omega(v, ., .) (alternating 7x7 matrix over F2), plus number of
dim-<=2 killers. Candidates: random cubics of all densities, sparse cubics, embedded 6-variable orbit representatives."""
import itertools, random, sys
import numpy as np
n = 7
mons = [c for c in itertools.combinations(range(n), 3)]
def rank2(rows):
    r = 0; rows = rows[:]
    for col in range(n):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> col & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> col & 1: rows[i] ^= rows[r]
        r += 1
    return r
def invariant(T):                    # T: set of 3-tuples
    hist = {}
    for v in range(1, 1 << n):
        M = [0] * n
        for (a, b, c) in T:
            for (x, y, z) in ((a, b, c), (b, c, a), (c, a, b)):
                if v >> x & 1: M[y] ^= 1 << z; M[z] ^= 1 << y
        r = rank2(M); hist[r] = hist.get(r, 0) + 1
    return tuple(sorted(hist.items()))
rng = random.Random(1)
seen = {}
cands = []
for dens in [0.05, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
    for _ in range(300):
        cands.append({m for m in mons if rng.random() < dens})
for k in range(1, 6):
    for _ in range(400): cands.append(set(rng.sample(mons, k)))
for T in cands:
    if not T: continue
    I = invariant(T)
    if I not in seen or len(T) < len(seen[I]): seen[I] = T
print('distinct invariant classes found:', len(seen))
for I, T in sorted(seen.items(), key=lambda kv: len(kv[1])):
    print(len(T), sorted(T), I)
