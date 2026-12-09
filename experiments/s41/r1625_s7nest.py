"""Round 1625 (R666): two-level structure for s = 7 (C1479, r = 2).
Notation as in r1624_s7blocks.py. For fixed (v5, v6) and one v7, define the elementary block
  N_(v5; v6 v7) := J_(v5 v6) with eta(v5, P7) supported on v7 only.
Checks (m = 2, 3):
(1) LINEARITY: J_(v5 v6) is linear in the block eta(v5, P7): J(eta5 + eta5') = J(eta5) + J(eta5') (with alpha5, alpha6
    restricted as for J), and J_(v5 v6) = sum over v7 of N_(v5; v6 v7).
(2) LOCALITY: N_(v5; v6 v7) is invariant under eta(v6 v7') for v7' != v7, under eta(v6' v7) for v6' != v6 and under
    alpha7(p1 v7'), beta7(p2 v7') for v7' != v7.
(3) NONVANISHING CRITERION: N_(v5; v6 v7), as a polynomial in the free rows (alpha5(v5), alpha6(v6), beta5(v5),
    eta(v5 v6), eta(v5 v7), eta(v6 v7)), is nonzero iff the 10 fixed vectors gamma, delta at v5, v6, v7, alpha7(p1 v7),
    beta7(p2 v7), beta6(p2 v6) together with chi are linearly independent on C (tested by random evaluation)."""
import random, sys
sys.path.insert(0, '.')
from r1624_s7blocks import mu, det_chi, D0, rv, rm
from r1594_apexfactor import rank2

def copyV(V):
    return [list(x) if not isinstance(x[0], list) else [r[:] for r in x] for x in V]

def restrictJ(V, m, v5, v6):
    X = copyV(V)
    X[0] = [V[0][t] if t == v5 else 0 for t in range(m)]     # alpha5 at v5
    X[4] = [V[4][t] if t == v6 else 0 for t in range(m)]     # alpha6 at v6
    return X

def N_block(V, m, v5, v6, v7, chi, C):
    X = restrictJ(V, m, v5, v6)
    X[13] = [r[:] for r in X[13]]
    X[13][v5] = [X[13][v5][t] if t == v7 else 0 for t in range(m)]   # eta(v5, P7) at v7 only
    return mu(X, m, chi, C)

def setup(rng, m):
    i, l, k = rng.sample(range(D0), 3); C = [t for t in range(D0) if t not in (i, l, k)]
    chi = 0
    for t in C:
        if rng.random() < 0.5: chi |= 1 << t
    if chi == 0: chi = 1 << C[0]
    V = [rv(rng, m) for _ in range(12)] + [rm(rng, m) for _ in range(3)]
    return V, chi, C

def check12(rng, m, trials):
    bad1 = bad2 = 0; n2 = 0
    for _ in range(trials):
        V, chi, C = setup(rng, m); v5, v6 = 0, 0
        X = restrictJ(V, m, v5, v6); Y = copyV(X); Z = copyV(X)
        e1 = rv(rng, m); e2 = rv(rng, m)
        Y[13] = [r[:] for r in X[13]]; Y[13][v5] = e1
        Z[13] = [r[:] for r in X[13]]; Z[13][v5] = e2
        W = copyV(X); W[13] = [r[:] for r in X[13]]; W[13][v5] = [e1[t] ^ e2[t] for t in range(m)]
        bad1 += (mu(Y, m, chi, C) ^ mu(Z, m, chi, C)) != mu(W, m, chi, C)
        tot = 0
        for v7 in range(m): tot ^= N_block(V, m, v5, v6, v7, chi, C)
        bad1 += tot != mu(restrictJ(V, m, v5, v6), m, chi, C)
        v7 = 0; base = N_block(V, m, v5, v6, v7, chi, C)
        for what in range(4):
            U = copyV(V)
            if what == 0: U[14] = [r[:] for r in V[14]]; U[14][v6] = [V[14][v6][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            if what == 1: U[14] = [r[:] for r in V[14]]; U[14][1][v7] = rng.randrange(1 << D0)
            if what == 2: U[8] = [V[8][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            if what == 3: U[9] = [V[9][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            n2 += 1; bad2 += N_block(U, m, v5, v6, v7, chi, C) != base
    return bad1, bad2, n2

def check3(rng, trials):
    m = 1; agree = 0; tot = 0; nz = 0
    for _ in range(trials):
        V, chi, C = setup(rng, m)
        if rng.random() < 0.5:   # force dependence among the fixed vectors sometimes
            V[2][0] = V[3][0] ^ V[6][0]
        fixed = [V[2][0], V[3][0], V[6][0], V[7][0], V[10][0], V[11][0], V[8][0], V[9][0], V[5][0], chi]
        sub = []
        for f in fixed:
            s = 0
            for t, c in enumerate(C):
                s |= (f >> c & 1) << t
            sub.append(s)
        indep = rank2(sub, len(C)) == len(fixed)
        found = False
        for _ in range(60):
            U = copyV(V)
            U[0] = [rng.randrange(1 << D0)]; U[4] = [rng.randrange(1 << D0)]; U[1] = [rng.randrange(1 << D0)]
            U[12] = [[rng.randrange(1 << D0)]]; U[13] = [[rng.randrange(1 << D0)]]; U[14] = [[rng.randrange(1 << D0)]]
            if mu(U, m, chi, C): found = True; break
        tot += 1; agree += found == indep; nz += found
    return agree, tot, nz

if __name__ == '__main__':
    rng = random.Random(1625)
    for m, tr in ((2, 40), (3, 8)):
        b1, b2, n2 = check12(rng, m, tr)
        print('m', m, ': (1) linearity / decomposition failures', b1, 'of', 2 * tr, '; (2) locality violations', b2, 'of', n2)
    a, t, nz = check3(rng, 200)
    print('(3) nonvanishing criterion agrees in', a, 'of', t, 'cases (nonzero found in', nz, ')')
