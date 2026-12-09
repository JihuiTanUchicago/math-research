"""Round 1612 (R654) checks for proofs/SGEN_MULTIPARTITE_CLAUDE.md Sections 6 (e) and 7 (b), s = 6, d0 = 13.
mu(p1, beta)_i = sum over j in Delta, v5, v6 of minor(A, [13] - {i,j,l,k}),
A = [alpha5(v5), beta5(v5), gamma5(v5), delta5(v5), alpha6(v6), beta6(v6), gamma6(v6), delta6(v6), eta(v5 v6)].
(1) exact multilinearity: mu is additive separately in each block beta5, beta6, alpha5, alpha6, eta (m = 2).
(2) Monte Carlo of the column small ball: for fixed (gamma, delta, eta, Delta), random alpha rows for |A1| = m rows p1,
    the fraction of beta = (beta5, beta6) with #{p1 : mu(p1, beta) != 0} < m/4, for m = 2..5."""
import random, sys
sys.path.insert(0, '.')
from r1608_mp5 import minor

D0 = 13

def mu(blocks, m, Delta, i, l, k):
    a5, b5, c5, d5, a6, b6, c6, d6, eta = blocks
    out = 0
    for j in range(D0):
        if not (Delta >> j & 1) or j in (i, l, k): continue
        cols = [t for t in range(D0) if t not in (i, j, l, k)]
        for v5 in range(m):
            for v6 in range(m):
                out ^= minor([a5[v5], b5[v5], c5[v5], d5[v5], a6[v6], b6[v6], c6[v6], d6[v6], eta[v5][v6]], cols)
    return out

def rvec(rng, m): return [rng.randrange(1 << D0) for _ in range(m)]

def check1(rng):
    bad = 0; m = 2
    for _ in range(40):
        Delta = rng.randrange(1, 1 << D0); i, l, k = rng.sample(range(D0), 3)
        base = [rvec(rng, m) for _ in range(8)] + [[rvec(rng, m) for _ in range(m)]]
        for blk in (0, 1, 4, 5, 8):
            X = [row[:] if not isinstance(row[0], list) else [r[:] for r in row] for row in base]
            Y = [row[:] if not isinstance(row[0], list) else [r[:] for r in row] for row in base]
            Z = [row[:] if not isinstance(row[0], list) else [r[:] for r in row] for row in base]
            if blk == 8:
                Y[8] = [rvec(rng, m) for _ in range(m)]
                Z[8] = [[X[8][a][b] ^ Y[8][a][b] for b in range(m)] for a in range(m)]
            else:
                Y[blk] = rvec(rng, m); Z[blk] = [X[blk][t] ^ Y[blk][t] for t in range(m)]
            if mu(X, m, Delta, i, l, k) ^ mu(Y, m, Delta, i, l, k) != mu(Z, m, Delta, i, l, k): bad += 1
    return bad

def mc2(m, rng, nbeta=60):
    Delta = rng.randrange(1, 1 << D0); i, l, k = rng.sample(range(D0), 3)
    c5, d5, c6, d6 = (rvec(rng, m) for _ in range(4)); eta = [rvec(rng, m) for _ in range(m)]
    alphas = [(rvec(rng, m), rvec(rng, m)) for _ in range(m)]
    small = 0; counts = []
    for _ in range(nbeta):
        b5, b6 = rvec(rng, m), rvec(rng, m)
        cnt = sum(1 for (a5, a6) in alphas if mu([a5, b5, c5, d5, a6, b6, c6, d6, eta], m, Delta, i, l, k))
        counts.append(cnt); small += cnt < m / 4
    return small / nbeta, sum(counts) / nbeta / m

def _main():
    rng = random.Random(1612)
    print('(1) multilinearity failures (blocks beta5, beta6, alpha5, alpha6, eta):', check1(rng), 'of 200')
    for m in (2, 3, 4, 5):
        fr, mean = mc2(m, rng)
        print('(2) m', m, 'P(#nonzero rows < m/4) =', round(fr, 3), ' mean fraction of nonzero rows', round(mean, 3))

if __name__ == '__main__':
    _main()
