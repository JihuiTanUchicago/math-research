#!/usr/bin/env python3
"""Second AI audit of proofs/FPT_STEP4_PROJECTION.md (P0, P1, P3).
Standard library only.  Run: python3 audits/scripts/audit_fpt_step4_projection.py
"""
import itertools, random
random.seed(20261130)

# ---------- exterior algebra over F_2: elements = sets of bitmask monomials
def mul(P, Q):
    R = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                R ^= {a | b}
    return R

def vec(mask):                       # vector as a set of degree-one monomials
    return {1 << i for i in range(mask.bit_length()) if mask >> i & 1}

def par(x): return bin(x).count("1") & 1

# ---------- P1: exhaustive, n = 4
n = 4
triples = list(itertools.combinations(range(n), 3))
def tri(w, x, y, z):                 # w(x,y,z) = iota_z iota_y iota_x w
    s = 0
    for k, (a, b, c) in enumerate(triples):
        if w >> k & 1:
            for (p, q, r) in itertools.permutations((a, b, c)):
                s ^= (x >> p) & (y >> q) & (z >> r) & 1
    return s
worst = min(sum(tri(w, x, y, z) for x in range(16) for y in range(16) for z in range(16))
            for w in range(1, 16))
print("P1: n=4, min over 15 nonzero w of #{(x,y,z): w(x,y,z)=1} =", worst, "of 4096; bound 512:",
      "OK" if worst >= 512 else "FAIL")

# ---------- P0: random check, n = 5, D = 6
n = 5; D = 6; ok = 0
triples5 = list(itertools.combinations(range(n), 3))
def tri5(wset, x, y, z):
    s = 0
    for m in wset:
        a, b, c = [i for i in range(n) if m >> i & 1]
        for (p, q, r) in itertools.permutations((a, b, c)):
            s ^= (x >> p) & (y >> q) & (z >> r) & 1
    return s
for _ in range(200):
    w = {(1 << a) | (1 << b) | (1 << c) for (a, b, c) in triples5 if random.random() < .5}
    pis = [random.randrange(32) for _ in range(D)]          # rows pi_i in V^*
    img = [sum(((pis[i] >> a) & 1) << i for i in range(D)) for a in range(n)]  # pi(z_a)
    lhs = set()
    for m in w:
        a, b, c = [i for i in range(n) if m >> i & 1]
        lhs ^= mul(mul(vec(img[a]), vec(img[b])), vec(img[c]))
    rhs = {(1 << i) | (1 << j) | (1 << k) for (i, j, k) in itertools.combinations(range(D), 3)
           if tri5(w, pis[i], pis[j], pis[k])}
    ok += lhs == rhs
print("P0: identity holds in", ok, "of 200 random cases (n=5, D=6)")

# ---------- P3 (ii),(iii),(iv): formal polynomials in alpha over F_2 (ints as bit sets of exponents)
def pmul(a, b):
    r = 0
    while b:
        l = b & -b
        r ^= a * l          # shift by the exponent of the lowest bit
        b ^= l
    return r
def pdet(Mx):                # determinant = permanent in characteristic 2
    k = len(Mx); tot = 0
    for sg in itertools.permutations(range(k)):
        p = 1
        for s in range(k):
            p = pmul(p, Mx[sg[s]][s])
        tot ^= p
    return tot
def low(p): return (p & -p).bit_length() - 1
def deg(p): return p.bit_length() - 1

def p3_formal(n, N, trials):
    B = n + 1
    tr = list(itertools.combinations(range(1, n + 1), 3))
    om = lambda t: B * B * t[0] + B * t[1] + t[2]
    assert len({om(t) for t in tr}) == len(tr)
    cnt = 0
    for _ in range(trials):
        Np = random.randint(1, N)
        # random subspace of Lambda^3, reduced to echelon form w.r.t. minimal omega
        basis = []
        while len(basis) < Np:
            w = frozenset(t for t in tr if random.random() < .4)
            for b in basis:
                if min(b, key=om) in w: w = w ^ b
            if w:
                lead = min(w, key=om)
                basis = [b ^ w if lead in b else b for b in basis] + [w]
        mus = [om(min(w, key=om)) for w in basis]
        assert len(set(mus)) == Np
        def coord(r, w):     # T_r-coordinate, T_r = (r, rB, rB^2)
            rho = (r, r * B, r * B * B); p = 0
            for t in w:
                for bt in itertools.permutations(t):
                    p ^= 1 << sum(x * y for x, y in zip(rho, bt))
            return p
        Mx = [[coord(r, w) for w in basis] for r in range(1, Np + 1)]
        for r in range(1, Np + 1):
            for s in range(Np):
                assert low(Mx[r - 1][s]) == r * mus[s], "lowest term of an entry"
        d = pdet(Mx)
        assert d != 0
        pred = min(sum((sg[s] + 1) * mus[s] for s in range(Np)) for sg in itertools.permutations(range(Np)))
        assert low(d) == pred, "lowest term of the determinant"
        assert deg(d) <= 3 * N * N * B * B * n
        # (iv): a subspace S of V
        k = random.randint(1, min(N, n)); sb = []
        while len(sb) < k:
            v = random.randrange(1, 1 << n)
            for b in sb:
                if v >> (low(b)) & 1: v ^= b
            if v:
                sb = [b ^ v if b >> low(v) & 1 else b for b in sb] + [v]
        Ms = [[sum(1 << (r * (a + 1)) for a in range(n) if v >> a & 1) for v in sb] for r in range(1, k + 1)]
        ds = pdet(Ms)
        assert ds != 0 and deg(ds) <= k * k * n
        assert low(ds) == min(sum((sg[s] + 1) * (low(sb[s]) + 1) for s in range(k)) for sg in itertools.permutations(range(k)))
        cnt += 1
    print("P3 formal: n=%d N=%d: %d random targets, lowest terms, nonvanishing and degree bounds all as claimed" % (n, N, cnt))
p3_formal(5, 3, 150)
p3_formal(6, 4, 60)
p3_formal(4, 4, 100)

# ---------- P3 over an actual field: n = 4, N = 2, q = 2048 > Delta = 1216
n, N = 4, 2; B = n + 1
Delta = 3 * N * N * B * B * n + N * N * n
s = 11; q = 1 << s
def irreducible(f, s):
    for g in range(2, 1 << (s // 2 + 1)):
        a, dg = f, g.bit_length() - 1
        while a.bit_length() - 1 >= dg:
            a ^= g << (a.bit_length() - 1 - dg)
        if a == 0: return False
    return True
mod = next(f for f in range(q, 2 * q) if irreducible(f, s))
def fmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> s: a ^= mod
    return r
def fpow(a, e):
    r = 1
    while e:
        if e & 1: r = fmul(r, a)
        a = fmul(a, a); e >>= 1
    return r
def finv(a): return fpow(a, q - 2)
def krank(rows):
    rows = [r[:] for r in rows]; rk = 0
    for c in range(len(rows[0])):
        pv = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if pv is None: continue
        rows[rk], rows[pv] = rows[pv], rows[rk]
        iv = finv(rows[rk][c])
        for i in range(rk + 1, len(rows)):
            if rows[i][c]:
                f = fmul(rows[i][c], iv)
                rows[i] = [x ^ fmul(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
R = sorted({r * B ** e for r in range(1, N + 1) for e in range(3)})
Rtr = list(itertools.combinations(range(len(R)), 3))
tr = list(itertools.combinations(range(n), 3))
print("field F_%d (modulus %s), Delta = %d, R = %s" % (q, bin(mod), Delta, R))
maxbad = 0; impl = 0
for trial in range(6):
    # target: W_3 of dimension 2 in Lambda^3 (4-dimensional), one S of dimension 2
    while True:
        w1, w2 = random.randrange(1, 16), random.randrange(1, 16)
        if w1 != w2: break
    while True:
        v1, v2 = random.randrange(1, 16), random.randrange(1, 16)
        if v1 != v2: break
    bad = 0; good_alphas = []
    for alpha in range(q):
        Mcol = [[fpow(alpha, rho * (a + 1)) for rho in R] for a in range(n)]   # M_alpha(z_a)
        def l3(w):
            out = [0] * len(Rtr)
            for k, (a, b, c) in enumerate(tr):
                if w >> k & 1:
                    for idx, (i, j, l) in enumerate(Rtr):
                        dt = 0
                        for (x, y, z) in itertools.permutations((a, b, c)):
                            dt ^= fmul(fmul(Mcol[x][i], Mcol[y][j]), Mcol[z][l])
                        out[idx] ^= dt
            return out
        vecS = lambda v: [__import__("functools").reduce(lambda p, a: p ^ Mcol[a][i], [a for a in range(n) if v >> a & 1], 0) for i in range(len(R))]
        g = krank([vecS(v1), vecS(v2)]) == 2 and krank([l3(w1), l3(w2)]) == 2
        if g: good_alphas.append(alpha)
        else: bad += 1
    maxbad = max(maxbad, bad)
    # step (i): K-good implies F_2-good, tested directly in Lambda^3 F_2^{|R| s} on 12 good alphas
    for alpha in random.sample(good_alphas, 12):
        img = []
        for a in range(n):
            x = 0
            for i, rho in enumerate(R):
                x |= fpow(alpha, rho * (a + 1)) << (i * s)
            img.append(x)
        for w in (w1, w2, w1 ^ w2):
            # find one nonzero coefficient of Lambda^3 pi_alpha (w) by P0-free expansion
            nz = False; Dm = len(R) * s
            for (i, j, l) in itertools.combinations(range(Dm), 3):
                c = 0
                for k, t in enumerate(tr):
                    if w >> k & 1:
                        for (x, y, z) in itertools.permutations(t):
                            c ^= (img[x] >> i) & (img[y] >> j) & (img[z] >> l) & 1
                if c: nz = True; break
            assert nz
            impl += 1
        for v in (v1, v2, v1 ^ v2):
            assert __import__("functools").reduce(lambda p, a: p ^ img[a], [a for a in range(n) if v >> a & 1], 0) != 0
print("P3 over F_2048, n=4, N=2: 6 random targets, all 2048 alpha each; max number of bad alpha =", maxbad,
      "(bound Delta = %d);" % Delta, "K-good => F_2-good confirmed for", impl, "pairs (alpha, w)")

# ---------- P4 (auditor's quantified version): halving above n* = 200 N (1 + log2 N)
import math
def stage(n, N):
    Delta = 3 * N * N * (n + 1) ** 2 * n + N * N * n
    return 3 * N * Delta.bit_length()          # |R| s <= 3 N s, 2^s > Delta
okc = 0
for N in list(range(1, 200)) + [24 * t * t for t in range(1, 60)]:
    nstar = math.ceil(200 * N * (1 + math.log2(N)))
    for n in [nstar, nstar + 1, 2 * nstar, 10 * nstar, nstar ** 2, 10 ** 12 + nstar, 2 ** 200 + nstar]:
        assert 2 * stage(n, N) <= n; okc += 1
    # full iteration from a huge n: number of stages and final dimension
    n = 2 ** 4000; k = 0
    while n > nstar:
        n = stage(n, N); k += 1
    assert k <= 6
print("P4: stage(n) <= n/2 whenever n >= 200 N (1 + log2 N): %d cases OK; from n = 2^4000 at most 6 stages reach n <= n*" % okc)
