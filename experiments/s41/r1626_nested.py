"""Round 1626 (R667): exact checks for the NESTED ROW PROCESS at s = 8 (apex parts 5..8, d0 = 26, |C| = 23).
mu = sum over (v5, v6, v7, v8) of det[A_tau; chi] on C, A_tau = rows a_t(v_t), b_t(v_t), g_t(v_t), d_t(v_t)
(t = 5..8) and e_tt1(v_t, v_t1) (6 pairs): 22 rows + chi = 23 x 23.
J_(v5 v6) := mu with a5 supported on v5 and a6 on v6.
(1) MULTILINEARITY in the v5-private blocks: J is linear in e57(v5, .) and in e58(v5, .) separately.
(2) DECOMPOSITION and LOCALITY at depth 2: with e58(v5, .) fixed, J = sum over v7 of G(v5; v6 v7), G = J with
    e57(v5, .) supported on v7; G(v5; v6 v7) is invariant under e67(v6, v7') (v7' != v7), e67(v6', v7) (v6' != v6),
    a7, b7 at other v7, and does not depend on e57 at other v7 (by construction).
(3) DEPTH-3 DECOMPOSITION: G(v5; v6 v7) is linear in e68(v6, .) and equals the sum over v8 of O(v5; v6; v7 v8) =
    G with e68(v6, .) supported on v8; O is invariant under e78(v7, v8') (v8' != v8) and a8, b8 at other v8.
(4) GENERAL NONVANISHING: det[A; chi] as a polynomial in a set F of free rows is nonzero iff the remaining (fixed)
    rows together with chi are independent on C (random splits, random and forced-dependent fixed rows)."""
import random, itertools, sys
sys.path.insert(0, '.')
from r1624_s7blocks import det_chi
from r1594_apexfactor import rank2

D0 = 26; PARTS = [5, 6, 7, 8]; PAIRS = list(itertools.combinations(PARTS, 2))

def rv(rng, m): return [rng.randrange(1 << D0) for _ in range(m)]

def new(rng, m):
    V = {}
    for t in PARTS:
        for x in 'abgd': V[(x, t)] = rv(rng, m)
    for (t, u) in PAIRS: V[('e', t, u)] = [rv(rng, m) for _ in range(m)]
    return V

def cp(V): return {k: ([r[:] for r in v] if isinstance(v[0], list) else v[:]) for k, v in V.items()}

def mu(V, m, chi, C):
    s = 0
    for tau in itertools.product(range(m), repeat=4):
        vt = dict(zip(PARTS, tau)); rows = []
        for t in PARTS:
            for x in 'abgd': rows.append(V[(x, t)][vt[t]])
        for (t, u) in PAIRS: rows.append(V[('e', t, u)][vt[t]][vt[u]])
        s ^= det_chi(rows, chi, C)
    return s

def setup(rng, m):
    i, l, k = rng.sample(range(D0), 3); C = [t for t in range(D0) if t not in (i, l, k)]
    chi = 0
    for t in C:
        if rng.random() < 0.5: chi |= 1 << t
    return new(rng, m), chi or (1 << C[0]), C

def J(V, m, v5, v6, chi, C):
    X = cp(V)
    X[('a', 5)] = [V[('a', 5)][t] if t == v5 else 0 for t in range(m)]
    X[('a', 6)] = [V[('a', 6)][t] if t == v6 else 0 for t in range(m)]
    return mu(X, m, chi, C)

def with_row(V, key, idx, row):
    X = cp(V); X[key] = [r[:] for r in V[key]]; X[key][idx] = row; return X

def checks(rng, m, trials):
    b1 = b2 = b3 = 0; n = 0
    for _ in range(trials):
        V, chi, C = setup(rng, m); v5 = v6 = v7 = v8 = 0
        for key in (('e', 5, 7), ('e', 5, 8)):
            r1, r2 = rv(rng, m), rv(rng, m)
            A = J(with_row(V, key, v5, r1), m, v5, v6, chi, C); B = J(with_row(V, key, v5, r2), m, v5, v6, chi, C)
            Cc = J(with_row(V, key, v5, [x ^ y for x, y in zip(r1, r2)]), m, v5, v6, chi, C)
            b1 += (A ^ B) != Cc
        def G(W, w7):
            row = [W[('e', 5, 7)][v5][t] if t == w7 else 0 for t in range(m)]
            return J(with_row(W, ('e', 5, 7), v5, row), m, v5, v6, chi, C)
        tot = 0
        for w7 in range(m): tot ^= G(V, w7)
        b2 += tot != J(V, m, v5, v6, chi, C)
        base = G(V, v7)
        for pert in range(4):
            U = cp(V)
            if pert == 0: U[('e', 6, 7)] = [r[:] for r in V[('e', 6, 7)]]; U[('e', 6, 7)][v6] = [V[('e', 6, 7)][v6][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            if pert == 1: U[('e', 6, 7)] = [r[:] for r in V[('e', 6, 7)]]; U[('e', 6, 7)][1][v7] = rng.randrange(1 << D0)
            if pert == 2: U[('a', 7)] = [V[('a', 7)][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            if pert == 3: U[('b', 7)] = [V[('b', 7)][t] if t == v7 else rng.randrange(1 << D0) for t in range(m)]
            n += 1; b2 += G(U, v7) != base
        def O(W, w8):
            row = [W[('e', 6, 8)][v6][t] if t == w8 else 0 for t in range(m)]
            return G(with_row(W, ('e', 6, 8), v6, row), v7)
        tot = 0
        for w8 in range(m): tot ^= O(V, w8)
        b3 += tot != G(V, v7)
        base = O(V, v8)
        for pert in range(3):
            U = cp(V)
            if pert == 0: U[('e', 7, 8)] = [r[:] for r in V[('e', 7, 8)]]; U[('e', 7, 8)][v7] = [V[('e', 7, 8)][v7][t] if t == v8 else rng.randrange(1 << D0) for t in range(m)]
            if pert == 1: U[('a', 8)] = [V[('a', 8)][t] if t == v8 else rng.randrange(1 << D0) for t in range(m)]
            if pert == 2: U[('b', 8)] = [V[('b', 8)][t] if t == v8 else rng.randrange(1 << D0) for t in range(m)]
            n += 1; b3 += O(U, v8) != base
    return b1, b2, b3, n

def check4(rng, trials):
    agree = 0; nz = 0
    for _ in range(trials):
        nrows = 22; C = list(range(23)); chi = rng.randrange(1, 1 << 23)
        rows = [rng.randrange(1 << 23) for _ in range(nrows)]
        free = set(rng.sample(range(nrows), rng.randint(1, 8)))
        fixed = [r for i, r in enumerate(rows) if i not in free]
        if rng.random() < 0.5 and len(fixed) >= 2:
            j = next(i for i in range(nrows) if i not in free)
            rows[j] = fixed[-1] ^ fixed[-2] if fixed[-1] != rows[j] else fixed[0]
            fixed = [r for i, r in enumerate(rows) if i not in free]
        indep = rank2(fixed + [chi], 23) == len(fixed) + 1
        found = False
        for _ in range(40):
            R = [r if i not in free else rng.randrange(1 << 23) for i, r in enumerate(rows)]
            if det_chi(R, chi, C): found = True; break
        agree += found == indep; nz += found
    return agree, nz

if __name__ == '__main__':
    rng = random.Random(1626)
    b1, b2, b3, n = checks(rng, 2, 12)
    print('s = 8, m = 2: (1) multilinearity failures', b1, 'of 24; (2) depth-2 decomposition/locality failures', b2, '; (3) depth-3 failures', b3, '; perturbations', n)
    a, nz = check4(rng, 300)
    print('(4) general nonvanishing criterion agrees in', a, 'of 300 (nonzero found', nz, ')')
