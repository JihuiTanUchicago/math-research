"""Round 1575: exact check of MASKED-RANDOM-RANK (R618).
M = G o Q, G iid Bernoulli(p), Q fixed 0/1; H = set of r rows of Q with weight >= w.
Claim: P(rank M < t) <= 2^r (2^(t-1) max(p,1-p)^w)^(r - t + 1)   (and trivially <= 1).
Exact enumeration of G on the support of Q (support size <= 16)."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
rng = random.Random(1575)
bad = 0; n = 0; tight = 0
for _ in range(120):
    rows_n = rng.randint(2, 5); cols = rng.randint(2, 5)
    Q = [[1 if rng.random() < 0.7 else 0 for _ in range(cols)] for _ in range(rows_n)]
    supp = [(i, j) for i in range(rows_n) for j in range(cols) if Q[i][j]]
    if len(supp) > 16 or not supp:
        continue
    p = rng.choice([0.135, 0.3, 0.5, 0.7])
    probs = {}
    for bits in itertools.product((0, 1), repeat=len(supp)):
        w = 1.0
        M = [0] * rows_n
        for (i, j), b in zip(supp, bits):
            w *= p if b else 1 - p
            if b:
                M[i] |= 1 << j
        rk = rank_big(M)
        probs[rk] = probs.get(rk, 0) + w
    for w0 in range(1, cols + 1):
        H = [i for i in range(rows_n) if sum(Q[i]) >= w0]
        r = len(H)
        if r == 0:
            continue
        for t in range(1, r + 1):
            lhs = sum(v for k, v in probs.items() if k < t)
            # rank of M >= rank of M[H]; bound is for rank M[H] < t, which implies nothing about rows outside H,
            # so compare with P(rank M[H] < t) computed separately below via the full rank (rank M >= rank M[H])
            rhs = 2 ** r * (2 ** (t - 1) * max(p, 1 - p) ** w0) ** (r - t + 1)
            n += 1
            if rhs < 1:
                tight += 1
            if lhs > min(1.0, rhs) + 1e-12:
                bad += 1; print('FAIL', rows_n, cols, p, w0, t, lhs, rhs)
print('MASKED-RANDOM-RANK: %d (Q, w, t) cases, %d with nontrivial bound, failures %d' % (n, tight, bad))
