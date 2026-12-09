"""Round 1616 (R658) audit-support checks for proofs/SGEN_MULTIPARTITE_CLAUDE.md.
(1) Dependency tracking, s = 5, m = 2: every condition C(p3, p4, k) of Section 3 is invariant under arbitrary
    changes of the p4-private family of the OTHER p4 (v(., p4'), delta(p4', .), y(., p4')), and does change under
    the own family for some backgrounds (nontriviality). 30 backgrounds x 20 perturbations.
(2) DESIGNATED-UNIT repair of Section 11 (s = 6): if the eta row of a tuple equals a designated unit vector e_c with
    c outside {i, l, k, j0}, then det[A; chi] is still a nonzero polynomial in the beta rows for most random alpha,
    gamma, delta (estimated frequency), for random Delta and the NONDEGENERACY choice of (i, l, k)."""
import random, sys
sys.path.insert(0, '.')
from r1591_six import det2
from r1608_mp5 import minor

def cond(V, m, p3, p4, k):
    u, v, w, a, b, c, d, x, y = V
    s = 0
    for p1 in range(m):
        if not x[p1][p3]: continue
        for p2 in range(m):
            if not y[p2][p4]: continue
            for q in range(m):
                s ^= det2([u[p1][p2], v[p1][p4], w[p3][p2], 1 << k, a[p1][q], b[p2][q], c[p3][q], d[p4][q]], 8)
    return s

def rnd(rng, m):
    R = lambda: [[rng.randrange(256) for _ in range(m)] for _ in range(m)]
    B = lambda: [[rng.randint(0, 1) for _ in range(m)] for _ in range(m)]
    return [R(), R(), R(), R(), R(), R(), R(), B(), B()]

def check1(rng):
    m = 2; viol = 0; nontriv = 0; tests = 0
    for _ in range(30):
        V = rnd(rng, m)
        for p4 in range(m):
            other = 1 - p4
            for k in range(8):
                for p3 in range(m):
                    base = cond(V, m, p3, p4, k)
                    for _ in range(20):
                        W = [[row[:] for row in blk] for blk in V]
                        for p1 in range(m): W[1][p1][other] = rng.randrange(256)       # v(., p4')
                        for q in range(m): W[6][other][q] = rng.randrange(256)         # delta(p4', .)
                        for p2 in range(m): W[8][p2][other] = rng.randint(0, 1)        # y(., p4')
                        tests += 1; viol += cond(W, m, p3, p4, k) != base
                        Z = [[row[:] for row in blk] for blk in V]
                        for p1 in range(m): Z[1][p1][p4] = rng.randrange(256)
                        for q in range(m): Z[6][p4][q] = rng.randrange(256)
                        nontriv += cond(Z, m, p3, p4, k) != base
    return viol, tests, nontriv

def check2(rng):
    D0 = 13; ok = 0; tot = 0
    for _ in range(150):
        Delta = rng.randrange(1, 1 << D0)
        j0 = next(j for j in range(D0) if Delta >> j & 1)
        i, l, k = rng.sample([t for t in range(D0) if t != j0], 3)
        C = [t for t in range(D0) if t not in (i, l, k)]
        chi = 0
        for t in C:
            if Delta >> t & 1: chi |= 1 << t
        cdes = rng.choice([t for t in C if t != j0])
        eta = 1 << cdes
        # rows: a5 b5 c5 d5 a6 b6 c6 d6 eta ; random alpha, gamma, delta; test polynomial in beta5, beta6 by sampling
        a5, c5, d5, a6, c6, d6 = (rng.randrange(1 << D0) for _ in range(6))
        nz = False
        for _ in range(40):
            b5, b6 = rng.randrange(1 << D0), rng.randrange(1 << D0)
            val = 0
            for j in C:
                if chi >> j & 1:
                    val ^= minor([a5, b5, c5, d5, a6, b6, c6, d6, eta], [t for t in C if t != j])
            if val: nz = True; break
        tot += 1; ok += nz
    return ok, tot

if __name__ == '__main__':
    rng = random.Random(1616)
    v, t, n = check1(rng)
    print('(1) cross-p4 dependency violations', v, 'of', t, '; own-family changes observed', n)
    ok, tot = check2(rng)
    print('(2) designated-unit eta: nonzero polynomial in beta found for', ok, 'of', tot, 'random (Delta, alpha, gamma, delta)')
