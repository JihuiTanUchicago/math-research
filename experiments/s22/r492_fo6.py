"""Round 492: direct Lemma FO on dim-6 split killers K1+K2 of S = T1 + T2 (12 variables, 3 pairs), on a random sample per shape.
FO: forced quadrics C_1..C_6 (forms = basis of K); need an alternating 6x6 pi of rank 6 with sum_{j<k} pi_jk C_j C_k = 0 mod (K)."""
import itertools, random, time, sys
import r488
r488.N = 6
from r488 import subspaces, is_killer, rref
def kill_lists(T):
    return {d: [K for K in subspaces(list(range(6)), d) if is_killer(T, K)[0]] for d in (2, 3, 4)}
REPS = {'166656': [(0,2,4),(0,2,5),(0,3,5),(1,2,5),(1,3,4)], '357120': [(0,4,5),(1,2,3)]}
Tb = {k: {sum(1 << a for a in m) for m in v} for k, v in REPS.items()}
KL = {k: kill_lists(T) for k, T in Tb.items()}
def rank_alt(pi):
    rows = [sum(pi[i][j] << j for j in range(6)) for i in range(6)]
    return len(rref(rows))
def fo6(S, K):
    r488.N = 12
    Sy = r488.to_y(S, r488.coords(K))
    C = [set() for _ in range(6)]
    for m in Sy:
        k = m & 63
        if bin(k).count('1') == 1: C[k.bit_length() - 1].add(m & ~63)
    pairs = list(itertools.combinations(range(6), 2))
    idx = {}; vecs = []
    for j, k in pairs:
        pr = set()
        for a in C[j]:
            for b in C[k]:
                if not a & b: pr ^= {a | b}
        v = 0
        for m in pr: idx.setdefault(m, len(idx)); v |= 1 << idx[m]
        vecs.append(v)
    # kernel of the 15 product vectors: solutions pi (bit i <-> pairs[i])
    n = len(vecs); aug = [(vecs[i], 1 << i) for i in range(n)]; basis = []; kern = []
    for v, tag in aug:
        for bv, bt in basis:
            if v ^ bv < v and v >> (bv.bit_length() - 1) & 1: v ^= bv; tag ^= bt
        if v: basis.append((v, tag)); basis.sort(key=lambda x: -x[0])
        else: kern.append(tag)
    # full basis reduction above is greedy; recompute kernel exactly by brute force if small
    sols = 0; full = 0
    kb = rref(kern)
    for c in range(1, 1 << len(kb)):
        bits = 0
        for i in range(len(kb)):
            if c >> i & 1: bits ^= kb[i]
        tot = 0
        for i in range(n):
            if bits >> i & 1: tot ^= vecs[i]
        if tot: continue
        sols += 1
        pi = [[0] * 6 for _ in range(6)]
        for i, (j, k) in enumerate(pairs):
            if bits >> i & 1: pi[j][k] = pi[k][j] = 1
        if rank_alt(pi) == 6: full += 1; break
    return full > 0
rng = random.Random(int(sys.argv[1])); samples = int(sys.argv[2])
for a, b in [('166656', '166656'), ('166656', '357120'), ('357120', '357120')]:
    S = Tb[a] | {m << 6 for m in Tb[b]}
    for da, db in ((2, 4), (3, 3), (4, 2)):
        t0 = time.time(); passed = 0
        for _ in range(samples):
            K1 = rng.choice(KL[a][da]); K2 = [k << 6 for k in rng.choice(KL[b][db])]
            passed += fo6(S, K1 + K2)
        print(f'{a}+{b} shape ({da},{db}): FO-pass {passed}/{samples} sampled split killers ({time.time()-t0:.1f}s)', flush=True)
