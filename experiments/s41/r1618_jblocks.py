"""Round 1618 (R660): SGEN soft spot 13.6. The J-block J_(v5 v6) is the part of mu(p1, beta) in which only the
apex rows alpha5(p1 v5) and alpha6(p1 v6) are nonzero among the alpha rows; check (s = 6, m = 2, 3) that it is
invariant under arbitrary changes of eta(v5' v6') for every other pair and of beta5, beta6 at other vertices, and
that it does depend on eta(v5 v6) (nontriviality)."""
import random, sys
sys.path.insert(0, '.')
from r1612_colball import mu, rvec, D0

def run(m, rng, trials):
    viol = nontriv = tests = 0
    for _ in range(trials):
        Delta = rng.randrange(1, 1 << D0); i, l, k = rng.sample(range(D0), 3)
        a5, b5, c5, d5, a6, b6, c6, d6 = (rvec(rng, m) for _ in range(8))
        eta = [rvec(rng, m) for _ in range(m)]
        v5, v6 = rng.randrange(m), rng.randrange(m)
        A5 = [a5[t] if t == v5 else 0 for t in range(m)]; A6 = [a6[t] if t == v6 else 0 for t in range(m)]
        base = mu([A5, b5, c5, d5, A6, b6, c6, d6, eta], m, Delta, i, l, k)
        for _ in range(10):
            E2 = [row[:] for row in eta]; B5 = b5[:]; B6 = b6[:]
            for x in range(m):
                for y in range(m):
                    if (x, y) != (v5, v6): E2[x][y] = rng.randrange(1 << D0)
            for t in range(m):
                if t != v5: B5[t] = rng.randrange(1 << D0)
                if t != v6: B6[t] = rng.randrange(1 << D0)
            tests += 1
            viol += mu([A5, B5, c5, d5, A6, B6, c6, d6, E2], m, Delta, i, l, k) != base
            E3 = [row[:] for row in eta]; E3[v5][v6] = rng.randrange(1 << D0)
            nontriv += mu([A5, b5, c5, d5, A6, b6, c6, d6, E3], m, Delta, i, l, k) != base
    return viol, tests, nontriv

if __name__ == '__main__':
    rng = random.Random(1618)
    for m, tr in ((2, 30), (3, 15)):
        v, t, n = run(m, rng, tr)
        print('m', m, 'J-block invariance violations', v, 'of', t, '; changes under own eta(v5 v6):', n, 'of', t)
