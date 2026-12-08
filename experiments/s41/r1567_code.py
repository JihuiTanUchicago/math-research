"""Round 1567: CODE-CUBIC (R610) exact checks.

Coordinate images a_0..a_(L-1) in F_(2^r) = columns of an r x L generator matrix.
P(x,y,z) = Tr(A(x) B(y) C(z)), A(x) = sum x_i a_i (same images for B, C).
 (1) min over gamma != 0 of #{i : Tr(gamma a_i) = 1} equals the code minimum distance d
     (computed both ways);
 (2) exact spanning-failure probability for q-random J (enumerating J for L <= 14)
     is <= (2^r - 1)(1-q)^d, and after deleting any D coordinates <= (2^r - 1)(1-q)^(d - D);
 (3) SPARSE-VDC quantity with planted deletion: for random S, deleted set K,
     S1 = S - K with spanning images, E_h 2^(-rank M_h[S1,S1]/2) <= 2^(-r) + 2^(-r/2).
"""
import random, itertools, sys
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1566_trace import mul, trace, POLY

rng = random.Random(1567)
bad = 0; cnt = 0
for r in (4, 5, 6):
    for L in (2 * r, 3 * r):
        if L > 14:
            continue
        imgs = [rng.randrange(1, 1 << r) for _ in range(L)]
        if rank_big(imgs) < r:
            continue
        d_trace = min(sum(trace(mul(g, a, r), r) for a in imgs) for g in range(1, 1 << r))
        d_code = min(bin(sum(((bin(lam & a).count('1') & 1) << i) for i, a in enumerate(imgs))).count('1') for lam in range(1, 1 << r))
        cnt += 1
        if d_trace != d_code:
            bad += 1; print('dist mismatch', r, L)
        d = d_trace
        for q in (0.3, 0.6):
            for D in (0, 1, 2):
                if d - D <= 0:
                    continue
                dele = set(rng.sample(range(L), D))
                live = [i for i in range(L) if i not in dele]
                pf = 0.0
                for mask in range(1 << len(live)):
                    J = [live[t] for t in range(len(live)) if mask >> t & 1]
                    pr = q ** len(J) * (1 - q) ** (len(live) - len(J))
                    if rank_big([imgs[j] for j in J]) < r:
                        pf += pr
                bound = (2 ** r - 1) * (1 - q) ** (d - D)
                cnt += 1
                if pf > bound + 1e-12:
                    bad += 1; print('span FAIL', r, L, q, D, pf, bound)
print('checks (1)+(2):', cnt, 'failures', bad)

# (3) r = 4, L = 6, N = 18
r, L = 4, 6
while True:
    imgs = [rng.randrange(1, 16) for _ in range(L)]
    if rank_big(imgs) == r:
        break
N = 3 * L
coef = {}
for i in range(L):
    for j in range(L):
        for k in range(L):
            if trace(mul(mul(imgs[i], imgs[j], r), imgs[k], r), r):
                coef[(i, L + j, 2 * L + k)] = 1
bad3 = 0; tested = 0
for _ in range(400):
    S = [v for v in range(N) if rng.random() < 0.7]
    K = set(rng.sample(range(N), 2))
    S1 = [v for v in S if v not in K]
    parts = [[v % L for v in S1 if v // L == t] for t in range(3)]
    if any(rank_big([imgs[i] for i in pr]) < r for pr in parts):
        continue
    idx = {v: t for t, v in enumerate(S1)}
    sl = {g: [0] * len(S1) for g in S1}
    for (a, b, c) in coef:
        for g, u, v in ((a, b, c), (b, a, c), (c, a, b)):
            if g in idx and u in idx and v in idx:
                sl[g][idx[u]] ^= 1 << idx[v]
                sl[g][idx[v]] ^= 1 << idx[u]
    tot = 0.0
    for mask in range(1 << len(S1)):
        M = [0] * len(S1)
        for t, g in enumerate(S1):
            if mask >> t & 1:
                M = [x ^ y for x, y in zip(M, sl[g])]
        tot += 2.0 ** (-rank_big(M) / 2)
    E = tot / 2 ** len(S1)
    tested += 1
    if E > 2.0 ** (-r) + 2.0 ** (-r / 2) + 1e-12:
        bad3 += 1; print('FAIL3', E)
print('check (3): tested', tested, 'failures', bad3)
