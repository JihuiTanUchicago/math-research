#!/usr/bin/env python3
"""Second AI audit of papers/np_completeness.tex (checklist item 27): planted test of the converse direction of
Theorem 11 (forcing), following the proof step by step, with nonzero mixed parts gamma and a nontrivial
kernel element K_Y.  This was left open by the audit of proofs/HARD02_CLIQUE_HARDNESS.md (section 6 chain).

Instance.  X of dimension p, U = span(D_1..D_r) in Lambda^2 X, k >= 1, t = k + r, probes P_i of Lemma 12 with
l = 4t^2 + tp + 1.  A decomposition of Q* = Q + sum D_i P_i into t products is built as
   (k-1 or k) products inside Lambda^2 X,  r products D_i (H_i + P_i),
   optionally one ZERO product (l m)(l m') with l, m, m' vectors of X + Y having both components
   (so gamma != 0, beta != 0 on that pair and K_Y gets a rank-2 summand), or F = G mixed of low rank,
then scrambled by a random symplectic change of basis of H (Lemma 10; verified separately by multiplying out
at small size, test S).  The extraction of the proof is then run on (alpha, gamma, beta):
   S_Y = support of K_Y, M = span of the Y-parts of gamma, lambda_i vanishing on S_Y + Lambda^2 M with
   lambda_i(P_j) = delta_ij (existence asserted), h_i, checks D_i = alpha(h_i), omega(h_i, h_j) = 0,
   completion as in Lemma 10, and finally  Q = sum D_i alpha(h'_i) + sum_{j<=k} alpha(u_j) alpha(v_j)  in Lambda^4 X.
Also: every element of S_Y + Lambda^2 M sampled has rank <= 8t^2 + 2tp; probes have rank 2l (all combinations).
2-forms: Python ints, bit index = position of the pair (i, j), i < j, among all pairs of the n variables
(variables 0..p-1 = X, p.. = Y).   Standard library only.   Usage: python3 audit_np_completeness_forcing.py
"""
import random, itertools
rnd = random.Random(1212)

def rank_rows(rows):
    rows = [r for r in rows if r]; r = 0
    while rows:
        p = rows.pop(); r += 1; low = p & -p
        rows = [x ^ p if x & low else x for x in rows]; rows = [x for x in rows if x]
    return r

class Sp:
    """2-forms on n variables as ints"""
    def __init__(self, n, p):
        self.n, self.p = n, p
        self.pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        self.idx = {pr: k for k, pr in enumerate(self.pairs)}
        self.maskXX = sum(1 << k for k, (i, j) in enumerate(self.pairs) if j < p)
        self.maskYY = sum(1 << k for k, (i, j) in enumerate(self.pairs) if i >= p)
        self.maskXY = sum(1 << k for k, (i, j) in enumerate(self.pairs) if i < p <= j)
    def vv(self, u, v):                      # product of two vectors (bitmasks over variables)
        R = 0
        iu = [i for i in range(self.n) if u >> i & 1]; iv = [i for i in range(self.n) if v >> i & 1]
        for i in iu:
            for j in iv:
                if i != j: R ^= 1 << self.idx[(i, j) if i < j else (j, i)]
        return R
    def rows(self, C):
        r = [0] * self.n; k = 0
        while C:
            low = C & -C; k = low.bit_length() - 1; C ^= low
            i, j = self.pairs[k]; r[i] ^= 1 << j; r[j] ^= 1 << i
        return r
    def rank(self, C): return rank_rows(self.rows(C))
    def mul4X(self, C, D):
        """product of two elements of Lambda^2 X as a frozenset of 4-masks"""
        R = set()
        a = [self.pairs[k] for k in range(len(self.pairs)) if C >> k & 1]
        b = [self.pairs[k] for k in range(len(self.pairs)) if D >> k & 1]
        for (i, j) in a:
            for (u, v) in b:
                if len({i, j, u, v}) == 4: R ^= {(1 << i) | (1 << j) | (1 << u) | (1 << v)}
        return frozenset(R)

def symplectic_scramble(t, steps=40):
    """random symplectic basis of H = F_2^{2t} with standard form omega(e_j, f_j) = 1.
    vectors: ints of 2t bits, bit 2j = e_j, bit 2j+1 = f_j.  Returns list [e'_1, f'_1, ...]."""
    def om(a, b):
        s = 0
        for j in range(t):
            s ^= ((a >> 2 * j) & 1) & ((b >> (2 * j + 1)) & 1) ^ ((a >> (2 * j + 1)) & 1) & ((b >> 2 * j) & 1)
        return s
    basis = [1 << i for i in range(2 * t)]
    for _ in range(steps):
        a = rnd.randrange(1, 1 << (2 * t))
        basis = [v ^ a if om(v, a) else v for v in basis]      # transvection
    for j in range(t):
        for l in range(t):
            assert om(basis[2 * j], basis[2 * l + 1]) == (j == l)
            assert om(basis[2 * j], basis[2 * l]) == 0 and om(basis[2 * j + 1], basis[2 * l + 1]) == 0
    return basis, om

def comb(vec, forms):
    R = 0; i = 0
    while vec:
        if vec & 1: R ^= forms[i]
        vec >>= 1; i += 1
    return R

def test_S():
    """Lemma 10 / equation (inv): sum Psi(e'_j) Psi(f'_j) is the same for every symplectic basis (multiplied out)."""
    n = 7; A = Sp(n, n); c = 0
    for _ in range(200):
        t = rnd.randint(1, 3)
        forms = [rnd.randrange(1 << len(A.pairs)) for _ in range(2 * t)]
        Q = frozenset()
        for j in range(t): Q ^= A.mul4X(forms[2 * j], forms[2 * j + 1])
        basis, om = symplectic_scramble(t)
        Q2 = frozenset()
        for j in range(t): Q2 ^= A.mul4X(comb(basis[2 * j], forms), comb(basis[2 * j + 1], forms))
        assert Q == Q2; c += 1
    print("S  invariance of sum Psi(e_j)Psi(f_j) under symplectic change of basis: %d cases OK (n = 7, t <= 3)" % c)

def solve_functional(vanish, P, i):
    """functional lam on bit-vectors (as int mask: lam(v) = parity(lam & v)) with lam(w) = 0 for w in vanish,
    lam(P[j]) = delta_ij.  Returns None if impossible."""
    eqs = [(w, 0) for w in vanish] + [(Pj, int(j == i)) for j, Pj in enumerate(P)]
    piv = {}
    for v, b in eqs:
        while v:
            h = v.bit_length() - 1
            if h in piv: v ^= piv[h][0]; b ^= piv[h][1]
            else: piv[h] = (v, b); break
        if v == 0 and b: return None
    lam = 0
    for h in sorted(piv):               # back substitution from low pivots: set bit h to satisfy equation
        v, b = piv[h]
        if (bin(lam & v).count("1") & 1) != b: lam ^= 1 << h
    for v, b in eqs: assert bin(lam & v).count("1") & 1 == b
    return lam

def par(x): return bin(x).count("1") & 1

def instance(p, r, k, zero_kind, deficit):
    t = k + r; ell = 4 * t * t + t * p + 1
    ny = 2 * ell + r - 1; n = p + ny
    A = Sp(n, p)
    X2 = [A.idx[(i, j)] for i in range(p) for j in range(i + 1, p)]
    def randX2():
        return sum(1 << q for q in X2 if rnd.random() < .5)
    # independent D_i
    while True:
        D = [randX2() for _ in range(r)]
        if rank_rows(D[:]) == r: break
    # probes: u_j = variable p + j (j < ell), v_m = variable p + ell + m
    P = []
    for i in range(1, r + 1):
        x = 0
        for j in range(ell): x ^= 1 << A.idx[(p + j, p + ell + j + i - 1)]
        P.append(x)
    for c in range(1, 1 << r):
        assert A.rank(comb(c, P)) == 2 * ell > 8 * t * t + 2 * t * p
    # decomposition
    real = k - (1 if (zero_kind or deficit) else 0)
    pairs = [(randX2(), randX2()) for _ in range(real)]
    Hs = [randX2() for _ in range(r)]
    Q = frozenset()
    for F, G in pairs: Q ^= A.mul4X(F, G)
    for Di, Hi in zip(D, Hs): Q ^= A.mul4X(Di, Hi)
    forms = []
    for F, G in pairs: forms += [F, G]
    for Di, Hi, Pi in zip(D, Hs, P): forms += [Di, Hi ^ Pi]
    def mixed_vec():
        return rnd.randrange(1, 1 << p) | (rnd.randrange(1, 1 << 6) << (p + rnd.randrange(ny - 6)))
    if zero_kind == "shared":
        l, m, m2 = mixed_vec(), mixed_vec(), mixed_vec()
        forms += [A.vv(l, m), A.vv(l, m2)]
    elif zero_kind == "square":
        F = A.vv(mixed_vec(), mixed_vec()) ^ A.vv(mixed_vec(), mixed_vec())
        forms += [F, F]
    elif zero_kind == "probe":            # F = G = P_1 + mixed low rank: beta of high rank on a zero product
        F = P[0] ^ A.vv(mixed_vec(), mixed_vec())
        forms += [F, F]
    elif deficit:
        forms += [0, 0]
    assert len(forms) == 2 * t
    basis, om = symplectic_scramble(t)
    Psi = [comb(b, forms) for b in basis]          # Psi(e'_j), Psi(f'_j): the decomposition handed to the proof
    alpha = [x & A.maskXX for x in Psi]; gamma = [x & A.maskXY for x in Psi]; beta = [x & A.maskYY for x in Psi]
    # degree (0,4): K_Y = sum beta(e_j) ^ beta(f_j); support = image of K^sharp on coordinate functionals
    SY = []
    for q in range(len(A.pairs)):
        if not (A.maskYY >> q & 1): continue
        v = 0
        for j in range(t):
            if beta[2 * j] >> q & 1: v ^= beta[2 * j + 1]
            if beta[2 * j + 1] >> q & 1: v ^= beta[2 * j]
        if v: SY.append(v)
    # reduce SY to a basis
    bs = []
    for v in SY:
        for b in bs: v = min(v, v ^ b)
        if v: bs.append(v)
    SY = bs
    assert len(SY) <= 2 * t
    # M = span of y_m(h): rows of gamma restricted
    Mv = []
    for g in gamma:
        rows = A.rows(g)
        for m in range(p):
            y = rows[m] >> p << p
            if y: Mv.append(y)
    mb = []
    for v in Mv:
        for b in mb: v = min(v, v ^ b)
        if v: mb.append(v)
    assert len(mb) <= 2 * t * p
    L2M = [A.vv(a, b) for a, b in itertools.combinations(mb, 2)]
    W = SY + L2M
    maxrk = 0
    for _ in range(30):
        w = 0
        for x in W:
            if rnd.random() < .5: w ^= x
        maxrk = max(maxrk, A.rank(w))
    assert maxrk <= 8 * t * t + 2 * t * p
    lam = [solve_functional(W, P, i) for i in range(r)]
    assert all(x is not None for x in lam)
    # control: a functional with lam(P_j) = delta_ij that is NOT required to vanish on S_Y + Lambda^2 M
    # (random one); count how often alpha(h_i) = D_i or the isotropy then fails
    global CTRL
    for i in range(r):
        l0 = solve_functional([], P, i) ^ 0
        # randomize on a complement: flip random bits outside the supports of the P_j
        free = A.maskYY & ~sum(P)
        l0 ^= rnd.getrandbits(len(A.pairs)) & free
        x = 0
        for j in range(t):
            if par(l0 & beta[2 * j + 1]): x |= 1 << (2 * j)
            if par(l0 & beta[2 * j]): x |= 1 << (2 * j + 1)
        CTRL[0] += 1
        if comb(x, alpha) != D[i]: CTRL[1] += 1
    # h_i in coordinates of the scrambled basis (index 2j = e'_j, 2j+1 = f'_j)
    def omH(a, b):
        s = 0
        for j in range(t):
            s ^= ((a >> 2 * j) & 1) & ((b >> (2 * j + 1)) & 1) ^ ((a >> (2 * j + 1)) & 1) & ((b >> 2 * j) & 1)
        return s
    h = []
    for i in range(r):
        x = 0
        for j in range(t):
            if par(lam[i] & beta[2 * j + 1]): x |= 1 << (2 * j)
            if par(lam[i] & beta[2 * j]): x |= 1 << (2 * j + 1)
        h.append(x)
    for i in range(r):
        assert comb(h[i], alpha) == D[i], "alpha(h_i) != D_i"
        for j in range(r): assert omH(h[i], h[j]) == 0
    # completion (Lemma 10)
    g = []
    for j in range(r):
        gj = next(v for v in range(1, 1 << (2 * t)) if all(omH(h[i], v) == (i == j) for i in range(r)))
        g.append(gj)
    hp = []
    for j in range(r):
        v = g[j]
        for i in range(j):
            if omH(g[i], g[j]): v ^= h[i]
        hp.append(v)
    for i in range(r):
        for j in range(r):
            assert omH(h[i], hp[j]) == (i == j) and omH(hp[i], hp[j]) == 0
    hyper = h + hp
    perp = [v for v in range(1 << (2 * t)) if all(omH(v, w) == 0 for w in hyper)]
    assert len(perp) == 1 << (2 * (t - r))
    uv = []; rest = set(perp)
    cur = [v for v in perp if v]
    span = {0}
    while len(uv) < 2 * (t - r):
        u = next(v for v in cur if v not in span and all(omH(v, w) == 0 for w in uv))
        v = next(w for w in cur if omH(u, w) == 1 and all(omH(w, z) == 0 for z in uv))
        uv += [u, v]
        span = {s ^ a for s in span for a in (0, u, v, u ^ v)}
    # degree (4,0)
    R = frozenset()
    for i in range(r): R ^= A.mul4X(D[i], comb(hp[i], alpha))
    for j in range(t - r): R ^= A.mul4X(comb(uv[2 * j], alpha), comb(uv[2 * j + 1], alpha))
    assert R == Q, "degree (4,0) identity fails"
    return (n, ell, len(SY), len(mb), maxrk, sum(1 for x in gamma if x))

CTRL = [0, 0]
if __name__ == "__main__":
    test_S()
    plan = [(4, 1, 1, "shared", False, 6), (4, 1, 1, "square", False, 4), (4, 1, 1, "probe", False, 4),
            (4, 1, 1, None, False, 4), (4, 1, 2, "shared", False, 3), (5, 2, 1, "shared", False, 2),
            (5, 2, 1, "probe", False, 2), (5, 2, 2, None, True, 1)]
    for p, r, k, zk, dfc, reps in plan:
        seen = set()
        for _ in range(reps): seen.add(instance(p, r, k, zk, dfc))
        t = k + r
        print("F  p=%d r=%d k=%d t=%d threshold=%d zero product=%s: %d instances OK; "
              "(n, l, dim S_Y, dim M, max rank sampled in S_Y + L2M, nonzero gamma parts) = %s"
              % (p, r, k, t, 8 * t * t + 2 * t * p, zk, reps, sorted(seen)))
    print("control: functional not vanishing on S_Y + Lambda^2 M: alpha(h_i) != D_i in %d of %d" % (CTRL[1], CTRL[0]))
    print("ALL CHECKS PASSED")
