#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_OPTIMAL_SEED_OBSTRUCTION_EQUIVALENCE_CHATGPT.md.
T1 Section 1: affine sampler over GF(32) and GF(64), exact over all seeds (a, b): mean and variance of Z,
   density of bad seeds <= 1/mu + 1/Q; the h sampled wires are nonzero iff Z >= 1 (a != 0).
T2 Section 1: Margulis-Gabber-Galil graph on Z_Q^2: second eigenvalue (power iteration) <= 5 sqrt(2)/8;
   lazy power exponent; exact probability that a walk stays in a set <= density (density + lambda)^(q-1);
   (3/8)^(q-1) <= 2^(-3 lambda); output length q h.
T3 Section 3: seed lower bound on toy linear families (exact collision probabilities).
T4 Sections 2, 4, 5: parameter arithmetic (floating point, assumed constants) and the interval argument.
Standard library only."""
import random, math, itertools
from fractions import Fraction
random.seed(44)

def gfmul(a, c, e, poly):
    r = 0
    while c:
        if c & 1: r ^= a
        c >>= 1; a <<= 1
        if a >> e: a ^= poly
    return r
# ---------------- T1
worst = 0; cases = 0
for (e, poly) in ((5, 0b100101), (6, 0b1000011)):
    Q = 2 ** e
    inv = {a: next(c for c in range(1, Q) if gfmul(a, c, e, poly) == 1) for a in range(1, Q)}
    for trial in range(25):
        h = random.randint(1, Q // 2); w = random.randint(1, Q); M = random.randint(max(w, Q // 2 + 1), Q)
        S = set(random.sample(range(M), w)); B = set(range(h))
        mu = Fraction(w * h, Q); bad = 0; s1 = s2 = 0
        for a in range(Q):
            for b in range(Q):
                Z = sum(1 for x in S if (gfmul(a, x, e, poly) ^ b) in B)
                s1 += Z; s2 += Z * Z
                if a:
                    wires = [inv[a] and gfmul(inv[a], y ^ b, e, poly) for y in range(h)]  # preimages of B
                    out = [1 if (pos in S) else 0 for pos in wires]
                    assert len(set(wires)) == h and (any(out) == (Z >= 1))
                if a == 0 or Z == 0: bad += 1
        mean = Fraction(s1, Q * Q); var = Fraction(s2, Q * Q) - mean ** 2
        assert mean == mu and var == w * Fraction(h, Q) * (1 - Fraction(h, Q)) and var <= mu
        assert Fraction(bad, Q * Q) <= 1 / mu + Fraction(1, Q)
        worst = max(worst, Fraction(bad, Q * Q) / (1 / mu + Fraction(1, Q))); cases += 1
print("T1 sampler: E Z = wh/Q, Var Z = w(h/Q)(1-h/Q), bad density <= 1/mu + 1/Q, wires nonzero iff Z >= 1: %d cases, max ratio %.3f" % (cases, worst))

# ---------------- T2
def mgg_neighbors(x, y, Q):
    return [((x + 2 * y) % Q, y), ((x - 2 * y) % Q, y), ((x + 2 * y + 1) % Q, y), ((x - 2 * y - 1) % Q, y),
            (x, (y + 2 * x) % Q), (x, (y - 2 * x) % Q), (x, (y + 2 * x + 1) % Q), (x, (y - 2 * x - 1) % Q)]
def second_eig(Q, iters=400):
    n = Q * Q; nb = [[u * Q + v for (u, v) in mgg_neighbors(i // Q, i % Q, Q)] for i in range(n)]
    # symmetry of the multigraph
    cnt = {}
    for i in range(n):
        for j in nb[i]: cnt[(i, j)] = cnt.get((i, j), 0) + 1
    assert all(cnt.get((j, i), 0) == c for (i, j), c in cnt.items())
    vec = [random.gauss(0, 1) for _ in range(n)]
    lam = 0
    for it in range(iters):
        m = sum(vec) / n; vec = [t - m for t in vec]
        new = [sum(vec[j] for j in nb[i]) / 8 for i in range(n)]
        new2 = [sum(new[j] for j in nb[i]) / 8 for i in range(n)]
        num = sum(a * c for a, c in zip(vec, new2)); den = sum(a * a for a in vec)
        lam = math.sqrt(max(num / den, 0)); nrm = math.sqrt(sum(a * a for a in new2)) or 1
        vec = [a / nrm for a in new2]
    return lam, nb
bound = 5 * math.sqrt(2) / 8
print("T2 MGG second eigenvalue (abs, normalized) by Q:", end=" ")
graphs = {}
for Q in (2, 4, 5, 8, 12, 16):
    lam, nb = second_eig(Q); graphs[Q] = (lam, nb)
    assert lam <= bound + 1e-9
    print("%d: %.4f" % (Q, lam), end="; ")
print("bound %.4f" % bound)
cpow = math.ceil(math.log(4) / -math.log((1 + bound) / 2))
assert ((1 + bound) / 2) ** cpow <= 0.25 < ((1 + bound) / 2) ** (cpow - 1)
print("   lazy power: ((1 + 5 sqrt2/8)/2)^c <= 1/4 from c =", cpow, "; degree 16^c = 2^%d, so %d fair bits per step" % (4 * cpow, 4 * cpow))
maxr = 0; cases = 0
for Q in (4, 5, 8):
    lam, nb = graphs[Q]; n = Q * Q; lz = (1 + lam) / 2
    for trial in range(40):
        size = random.randint(1, n // 2); Bset = set(random.sample(range(n), size)); dens = size / n
        qq = random.randint(2, 12)
        vec = [1.0 / n if i in Bset else 0.0 for i in range(n)]
        for step in range(qq - 1):
            new = [0.0] * n
            for i in range(n):
                if vec[i]:
                    new[i] += vec[i] / 2
                    for j in nb[i]: new[j] += vec[i] / 16
            vec = [new[i] if i in Bset else 0.0 for i in range(n)]
        pr = sum(vec); bd = dens * (dens + lz) ** (qq - 1)
        assert pr <= bd * (1 + 1e-9); maxr = max(maxr, pr / bd); cases += 1
print("   walk of q vertices inside a set: exact probability <= density (density + lambda)^(q-1), %d cases (lazy MGG, power 1), max ratio %.3f" % (cases, maxr))
for lam10 in range(10, 2000, 7):
    lam = lam10 / 10; q = math.ceil(4 * lam) + 1
    assert (q - 1) * math.log2(8 / 3) >= 3 * lam
    for (Qe, k) in ((20, 4), (30, 64), (40, 1024)):
        Qn = 2 ** Qe; h = math.ceil(Qn / (k * q)); r = math.ceil(64 * k * q)
        assert r * h >= 64 * Qn and q * h <= Qn / k + q
print("   (3/8)^(q-1) <= 2^(-3 lambda), r h/Q >= 64, q h <= Q/k + q on a grid of lambda in [1, 200)")

# ---------------- T3
cases = 0
for trial in range(300):
    n = random.randint(4, 8); b = random.randint(1, n - 1); R = random.randint(1, 12)
    maps = [[random.getrandbits(b) for _ in range(n)] for _ in range(R)]
    def img(mp, x):
        r = 0; j = 0
        while x:
            if x & 1: r ^= mp[j]
            x >>= 1; j += 1
        return r
    coll = [Fraction(sum(1 for mp in maps if img(mp, x) == 0), R) for x in range(1, 2 ** n)]
    t = (n - 1) // b; delta = max(coll)
    assert delta >= Fraction(min(t, R), R)
    assert sum(coll) / len(coll) >= Fraction(2 ** (n - b) - 1, 2 ** n - 1) and delta >= Fraction(2 ** (n - b) - 1, 2 ** n - 1)
    if delta < 1: assert R > t and R >= t / delta
    cases += 1
print("T3 seed bound: max collision >= min(t, R)/R and >= (2^(n-b) - 1)/(2^n - 1), %d random linear families" % cases)

# ---------------- T4
print("T4 polynomial sparsity, lambda = 6 L, assumed degree 16 k and girth log2 M/(8 log2 k):")
print("   L, p, assumed girth, log2(walk term)/lambda, (extra gates)/(n/2^(sqrt(L)/2)) with final width 3 lambda:")
first_ok = None
for L in (64, 256, 1024, 4096, 16384, 65536, 2 ** 18, 2 ** 20, 2 ** 22):
    lam = 6 * L; k = 2 ** math.isqrt(L); q = 4 * lam + 1; r = 64 * k * q
    p = math.ceil(8 * lam / L) + 2; Delta = 16 * k; g = L / (8 * math.log2(k))
    walk = (p + 1) + p * math.log2(r) + (p - 1) * (math.log2(Delta) - L)
    extra_log = math.log2(3 * lam) + math.log2(3) - math.isqrt(L)  # (M_next b)/n with M_next <= 3 n / k
    ratio_log = extra_log + math.sqrt(L) / 2
    ok = walk <= -4 * lam and p <= g and math.log2(r) < L
    if ok and first_ok is None: first_ok = L
    print("   ", L, p, round(g, 1), round(walk / lam, 2), "2^%.1f" % ratio_log, "ok" if ok else "not yet")
print("   first L in this list where p <= girth and the walk term is <= 2^(-4 lambda):", first_ok)
for beta in (0.002, 0.01, 0.05):
    for C in (1, 4):
        cg = 1 / 8  # assumed
        # p = 8 lambda/L + 3 <= c_g L/(beta U) with lambda = C L^2/U  <=>  8 C + 3U/L <= c_g/beta
        print("   quasi-polynomial: beta = %.3f, C = %d, c_g = 1/8: p <= g for large L iff 8C < c_g/beta: %s" % (beta, C, 8 * C < cg / beta))
# interval argument of Section 5
for (c, B) in ((1, 1), (3, 2), (5, 7)):
    for ell in range(c * B + 1, 2000):
        js = [j for j in range(1, 2000 // (c * B) + 2) if c * B * j - c * B < ell <= c * B * j]
        assert len(js) == 1
    gamma, eps = 0.3, 0.2
    j0 = next(j for j in range(1, 10 ** 6) if gamma * (c * B * j - c * B + 1) >= eps * c * B * j)
    assert all(gamma * (c * B * j - c * B + 1) >= eps * c * B * j for j in range(j0, j0 + 1000))
for L in range(16, 400):
    assert 2 + 2 ** (-math.sqrt(L) / 2) <= 2.25
print("   Section 5: every length lies in exactly one interval (l' - cB, l'], hardness transfers for large j; 2n + n/2^(sqrt(L)/2) <= 2.25 n for L >= 16")
print("all tests passed")
