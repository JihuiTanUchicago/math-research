#!/usr/bin/env python3
"""Audit run 131: checks for proofs/SGEN_MULTIPARTITE_CLAUDE.md (s = 6, d0 = 13).
G1 block criterion of Section 10 (i) / 14: the 10 x 10 determinant
   det_C[a5, a6, b5, b6, g5, g6, d5, d6, eta, chi] with (b6, g5, g6, d5, d6, chi) fixed is a
   nonzero function of (a5, a6, b5, eta) iff the six fixed rows are independent on C.
G2 reduction of 13.3: with eta = unit vector e_c (c in C), the determinant equals the 9 x 9
   determinant of the other rows on C - {c}.
G3 'rank of the stack' (Section 6 (e), Lemma A): for maps L_1..L_r : B -> F2^d, the rank of the
   stacked map beta -> (L_p(beta))_p is >= dim span{L_p} / d, and can be < dim span{L_p}.
G4 monomial separation: for s = 6, m = 2, mu as a polynomial in the beta rows is nonzero iff some
   tuple tau has a nonzero term (checked through the bilinear coefficient extraction).
G5 counting in 10 (iv) and 6 (c): 2^m 2^(-c m) is vacuous; the entropy count needed.
G6 Monte Carlo of the column small ball for s = 6 (one coordinate i, hence a lower bound for the
   vector mu): P over beta of #{p1 : mu(p1, beta) != 0} <= m/4, m = 2..7, against Binomial(m, 1/2).
Python 3 standard library only.  Run: python3 audits/scripts/audit_sgen_multipartite.py
"""
import random, math, itertools
random.seed(131)
D0 = 13

def rank(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p == 0: continue
        r += 1; lb = p & -p
        rows = [x ^ p if x & lb else x for x in rows]
    return r

def restrict(v, cols):
    return sum(((v >> c) & 1) << t for t, c in enumerate(cols))

def det(rows, cols):
    assert len(rows) == len(cols)
    return 1 if rank([restrict(v, cols) for v in rows]) == len(cols) else 0

def rv(): return random.getrandbits(D0)

# ---------------- G1
n_ind = n_dep = bad = 0
for trial in range(400):
    i, l, k = random.sample(range(D0), 3)
    C = [c for c in range(D0) if c not in (i, l, k)]
    fixed = [rv() for _ in range(5)]
    chi = 0
    while restrict(chi, C) == 0: chi = rv()
    if trial % 2:   # force a dependency on C
        fixed[4] = fixed[0] ^ fixed[1] ^ chi
    fx = fixed + [chi]
    indep = rank([restrict(v, C) for v in fx]) == 6
    nz = any(det([rv(), rv(), rv(), rv()] + fx, C) for _ in range(60))
    if indep: n_ind += 1
    else: n_dep += 1
    if nz != indep: bad += 1
print("G1 independent cases %d, dependent cases %d, mismatches %d" % (n_ind, n_dep, bad))

# ---------------- G2
bad = nzc = 0
for trial in range(2000):
    i, l, k = random.sample(range(D0), 3)
    C = [c for c in range(D0) if c not in (i, l, k)]
    c = random.choice(C)
    rows = [rv() for _ in range(9)]
    lhs = det(rows[:8] + [1 << c] + rows[8:], C)
    rhs = det(rows, [x for x in C if x != c])
    nzc += lhs
    bad += lhs != rhs
print("G2 cases 2000, nonzero %d, mismatches %d" % (nzc, bad))

# ---------------- G3
def span_dim(maps):            # maps: list of lists of d row-vectors (bitmasks over B)
    nb = max(max(r.bit_length() for r in L) for L in maps) or 1
    flat = []
    for L in maps:
        v = 0
        for t, r in enumerate(L): v |= r << (t * 64)
        flat.append(v)
    return rank(flat)
def stack_rank(maps):
    return rank([r for L in maps for r in L])
bad = strict = 0
d, nB = 3, 12
for trial in range(3000):
    r = random.randint(1, 8)
    base = [random.getrandbits(nB) for _ in range(random.randint(1, 4))]
    def rnd():
        v = 0
        for b in base:
            if random.random() < .5: v ^= b
        return v
    maps = [[rnd() for _ in range(d)] for _ in range(r)]
    sd, sr = span_dim(maps), stack_rank(maps)
    if sr * d < sd: bad += 1
    if sr < sd: strict += 1
print("G3 cases 3000, violations of stack >= span/d: %d, cases with stack < span: %d" % (bad, strict))
ex = [[1, 0, 0], [0, 1, 0]]
print("G3 example L1 = E_11, L2 = E_21: span %d, stack rank %d" % (span_dim(ex), stack_rank(ex)))

# ---------------- G4 (s = 6, m = 2)
bad = cases = nzcases = 0
m = 2
for trial in range(120):
    i, l, k = random.sample(range(D0), 3)
    C = [c for c in range(D0) if c not in (i, l, k)]
    chi = 0
    while restrict(chi, C) == 0: chi = rv()
    al5 = [rv() for _ in range(m)]; al6 = [rv() for _ in range(m)]
    g5 = [rv() for _ in range(m)]; g6 = [rv() for _ in range(m)]
    d5 = [rv() for _ in range(m)]; d6 = [rv() for _ in range(m)]
    eta = [[rv() for _ in range(m)] for _ in range(m)]
    if trial % 3 == 0:        # kill all tuples but one through a dependent gamma row
        for v in range(m):
            if v: g5[v] = d5[v]
    def term(v5, v6, b5, b6):
        return det([al5[v5], al6[v6], b5, b6, g5[v5], g6[v6], d5[v5], d6[v6], eta[v5][v6], chi], C)
    def mu(B5, B6):
        return sum(term(v5, v6, B5[v5], B6[v6]) for v5 in range(m) for v6 in range(m)) & 1
    # per-tuple nonzero (as a bilinear form in (beta5(v5), beta6(v6)))
    tup_nz = any(term(v5, v6, 1 << a, 1 << b) for v5 in range(m) for v6 in range(m)
                 for a in range(D0) for b in range(D0))
    # mu nonzero as a polynomial: evaluate on unit vectors at one vertex per part (others zero)
    mu_nz = False
    for v5 in range(m):
        for v6 in range(m):
            for a in range(D0):
                for b in range(D0):
                    B5 = [0] * m; B6 = [0] * m; B5[v5] = 1 << a; B6[v6] = 1 << b
                    if mu(B5, B6): mu_nz = True
    cases += 1; nzcases += mu_nz
    bad += (mu_nz != tup_nz)
print("G4 cases %d, mu nonzero in %d, mismatches %d" % (cases, nzcases, bad))

# ---------------- G5
def H(x): return 0 if x in (0, 1) else -x * math.log2(x) - (1 - x) * math.log2(1 - x)
for c in (0.01, 0.05, 0.1):
    print("G5 c = %.2f: exponent of 2^m 2^(-c m) per m = %+.3f (positive = vacuous)" % (c, 1 - c))
print("G5 needed: H(2 c_ball/a) a < c_rank/d0 with a = |A1|/m; e.g. a = 0.01, c_rank = 0.001, d0 = 13:")
for cb in (1e-5, 1e-6, 1e-7):
    print("   c_ball = %.0e: H-term %.3e against %.3e" % (cb, H(2 * cb / 0.01) * 0.01, 0.001 / 13))

# ---------------- G6
def G6(m, nconf=8, nbeta=300):
    small = tot = 0; mean = 0.0
    for _ in range(nconf):
        i, l, k = random.sample(range(D0), 3)
        C = [c for c in range(D0) if c not in (i, l, k)]
        chi = 0
        while restrict(chi, C) == 0: chi = rv()
        g5 = [rv() for _ in range(m)]; g6 = [rv() for _ in range(m)]
        d5 = [rv() for _ in range(m)]; d6 = [rv() for _ in range(m)]
        eta = [[rv() for _ in range(m)] for _ in range(m)]
        al = [([rv() for _ in range(m)], [rv() for _ in range(m)]) for _ in range(m)]
        for _ in range(nbeta):
            B5 = [rv() for _ in range(m)]; B6 = [rv() for _ in range(m)]
            cnt = 0
            for a5, a6 in al:
                x = 0
                for v5 in range(m):
                    for v6 in range(m):
                        x ^= det([a5[v5], a6[v6], B5[v5], B6[v6], g5[v5], g6[v6], d5[v5], d6[v6], eta[v5][v6], chi], C)
                cnt += x
            tot += 1; small += (4 * cnt <= m); mean += cnt / m
    binom = sum(math.comb(m, j) for j in range(m // 4 + 1)) / 2 ** m
    return small / tot, mean / tot, binom
for m in (2, 3, 4, 5, 6, 7):
    fr, mean, bn = G6(m)
    print("G6 m = %d: P(#nonzero <= m/4) = %.4f (Binomial(m,1/2): %.4f), mean fraction nonzero %.3f" % (m, fr, bn, mean))
