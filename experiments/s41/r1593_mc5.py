"""Round 1593: Monte Carlo of E 2^(-rank F/2) for the 5-clique flattening submatrix
(rows (a,c), a in A1, c in C; columns (b,d2), b in B, d2 in D1), with S-masks (q) and
directions h1..h4 uniform subsets of S; parts A1, B (L) and C, D1, D2 (R) of size m; p-random G_L, G_R."""
import random, math, sys, time
sys.path.insert(0, '.')
from r1562_cycleflat import rank_big
from r1591_six import det2
rng = random.Random(1593)
def sample(m, p, q):
    L = [('A', i) for i in range(m)] + [('B', i) for i in range(m)]
    R = [('C', i) for i in range(m)] + [('D', i) for i in range(m)] + [('E', i) for i in range(m)]
    G = {}
    def g(u, v):
        k = (min(u, v), max(u, v))
        if k not in G: G[k] = rng.random() < p
        return G[k]
    S = {}; H = {}
    def inS(u, v):
        if (u, v) not in S: S[(u, v)] = rng.random() < q
        return S[(u, v)]
    def hrow(u, v):  # 4-bit vector of h1..h4 on cross edge (u in L, v in R)
        if (u, v) not in H:
            H[(u, v)] = sum((rng.random() < 0.5) << j for j in range(4)) if inS(u, v) else 0
        return H[(u, v)]
    A1 = L[:m]; B = L[m:]; C = R[:m]; D1 = R[m:2 * m]
    rows = [(a, c) for a in A1 for c in C if inS(a, c)]
    cols = [(b, d) for b in B for d in D1 if inS(b, d)]
    M = []
    for (a, c) in rows:
        x = 0
        for jj, (b, d) in enumerate(cols):
            if not (g(a, b) and g(c, d)): continue
            s = 0
            for gg in R:
                if gg in (c, d) or not (g(c, gg) and g(d, gg)): continue
                s ^= det2([hrow(a, d), hrow(a, gg), hrow(b, c), hrow(b, gg)], 4)
            for xx in L:
                if xx in (a, b) or not (g(a, xx) and g(b, xx)): continue
                s ^= det2([hrow(a, d), hrow(b, c), hrow(xx, c), hrow(xx, d)], 4)
            if s: x |= 1 << jj
        M.append(x)
    return rank_big(M), len(rows), len(cols)
t0 = time.time()
for m in (4, 6, 8, 10):
    T = 8 if m <= 8 else 4
    rs = []
    for _ in range(T):
        rs.append(sample(m, 0.5, 0.5))
        if time.time() - t0 > 470: break
    E = sum(2.0 ** (-r / 2) for r, _, _ in rs) / len(rs)
    print('m=%2d samples=%d mean rank=%.1f (rows ~%.0f, cols ~%.0f) rank/m^2=%.3f -log2 E/m^2=%.3f' % (
        m, len(rs), sum(r for r, _, _ in rs) / len(rs), sum(a for _, a, _ in rs) / len(rs), sum(b for _, _, b in rs) / len(rs),
        sum(r for r, _, _ in rs) / len(rs) / m ** 2, -math.log2(E) / m ** 2))
    sys.stdout.flush()
    if time.time() - t0 > 470: break
