"""Round 1577: exact checks for R620 BILINEAR-LIGHT.
(1) For fixed X (t x j) of rank r and k with iid Bernoulli(beta) entries (beta <= 1/2):
    P(weight(X k) < w0) <= |Ball_t(w0 - 1)| (1 - beta)^r.     (all X up to 3 x 4, exact)
(2) Counting step: if all t rows of a t x s 0/1 matrix have weight < c s, then fewer than
    c s / tau columns have weight >= tau t (checked on random matrices).
(3) Exact P(all rows of XY have weight < w) for tiny t, j, s with iid entries, against the bound
    sum over r of P(rank X = r) * min(1, 2^s (|Ball_t(tau t)| (1-beta)^r)^(s - floor(c s/tau)))."""
import itertools, random, math, sys
from math import comb
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
def wt(x): return bin(x).count('1')
bad = 0; n = 0
for t in (1, 2, 3):
    for j in (1, 2, 3, 4):
        for Xrows in itertools.product(range(1 << j), repeat=t):
            r = rank_big(list(Xrows))
            for beta in (0.135, 0.3, 0.5):
                dist = {}
                for k in range(1 << j):
                    pk = beta ** wt(k) * (1 - beta) ** (j - wt(k))
                    v = sum(((wt(Xrows[i] & k) & 1) << i) for i in range(t))
                    dist[wt(v)] = dist.get(wt(v), 0) + pk
                for w0 in range(1, t + 1):
                    lhs = sum(pv for w, pv in dist.items() if w < w0)
                    rhs = sum(comb(t, w) for w in range(w0)) * (1 - beta) ** r
                    n += 1
                    if lhs > rhs + 1e-12:
                        bad += 1
print('(1) column bound: %d cases, failures %d' % (n, bad))
rng = random.Random(1577)
bad2 = 0
for _ in range(3000):
    t = rng.randint(1, 8); s = rng.randint(1, 8); c = rng.choice([0.1, 0.2, 0.3]); tau = rng.choice([0.2, 0.4, 0.6])
    M = [[1 if rng.random() < 0.15 else 0 for _ in range(s)] for _ in range(t)]
    if all(sum(row) < c * s for row in M):
        heavy = sum(1 for b in range(s) if sum(M[i][b] for i in range(t)) >= tau * t)
        if not heavy < c * s / tau + 1e-12:
            bad2 += 1
print('(2) counting step: failures', bad2)
# (3) tiny exact
bad3 = 0; n3 = 0
for (t, j, s) in ((2, 2, 2), (2, 3, 2), (2, 2, 3), (3, 3, 2)):
    for a_, b_ in ((0.3, 0.3), (0.135, 0.135), (0.5, 0.5)):
        w = 1  # rows light means weight < 1, i.e. zero rows
        lhs = 0.0
        pr_rank = {}
        for X in itertools.product(range(1 << j), repeat=t):
            px = 1.0
            for row in X: px *= a_ ** wt(row) * (1 - a_) ** (j - wt(row))
            r = rank_big(list(X)); pr_rank[r] = pr_rank.get(r, 0) + px
            for Y in itertools.product(range(1 << j), repeat=s):  # columns of Y
                py = 1.0
                for col in Y: py *= b_ ** wt(col) * (1 - b_) ** (j - wt(col))
                ok = all(sum(wt(X[i] & Y[bb]) & 1 for bb in range(s)) < w for i in range(t))
                if ok: lhs += px * py
        # bound with c s = w (rows weight < w = c s), tau = 1/t (columns of weight >= 1 must be < c s / tau)
        c = w / s; tau = 1.0 / t
        rhs = 0.0
        for r, pr in pr_rank.items():
            light_cols_needed = s - math.floor(c * s / tau - 1e-12)
            per = sum(comb(t, x) for x in range(math.ceil(tau * t))) * (1 - b_) ** r
            rhs += pr * min(1.0, comb(s, max(0, light_cols_needed)) * per ** max(0, light_cols_needed))
        n3 += 1
        if lhs > rhs + 1e-12:
            bad3 += 1; print('FAIL3', t, j, s, a_, lhs, rhs)
print('(3) tiny exact bilinear bound: %d cases, failures %d' % (n3, bad3))
