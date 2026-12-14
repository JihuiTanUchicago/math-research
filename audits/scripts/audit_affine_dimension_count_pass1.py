#!/usr/bin/env python3
"""Second AI audit, run 222: proofs/CLIQUE_AFFINE_DIMENSION_COUNT_CHATGPT.md (Sections 1, 2, parameters of 3, 4)
and papers/clique_negation_limited_draft.md (Lemma 2 case analysis, Lemma 6 series, Prop 4/5 arithmetic).
Standard library only. Run: python3 audits/scripts/audit_affine_dimension_count_pass1.py
"""
import itertools, random, math
from fractions import Fraction
random.seed(222)

# ---------- linear algebra over F_p ----------
def rref(rows, p):
    rows = [list(r) for r in rows]; piv = []; r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        s = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if s is None: continue
        rows[r], rows[s] = rows[s], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [(v * inv) % p for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        piv.append(c); r += 1
        if r == len(rows): break
    return [tuple(x) for x in rows[:r]], piv

def rank(rows, p): return len(rref(rows, p)[0])

def nullspace(rows, ncol, p):
    R, piv = rref(rows, p) if rows else ([], [])
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncol; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-R[i][f]) % p
        basis.append(tuple(v))
    return basis

def count_lines(points, p):
    """number of distinct 2-dim spans of pairs of (pairwise independent) vectors"""
    S = set()
    for a, b in itertools.combinations(points, 2):
        S.add(tuple(rref([a, b], p)[0]))
    return len(S)

# ---------- Test 1: Section 1 lemma (line count >= k d / 12 when d >= 4 log2 k + 4) ----------
def normalize(v, p):
    i = max(j for j in range(len(v)) if v[j] % p)
    inv = pow(v[i], p - 2, p)
    return tuple((x * inv) % p for x in v)

def test_lemma1():
    worst = None; trials = 0
    for p in (2, 3):
        for d in (24,):
            kmax = int(2 ** ((d - 4) / 4))
            for trial in range(4):
                k = random.randint(d, kmax)
                basis = [tuple(1 if i == j else 0 for i in range(d)) for j in range(d)]
                pts = set(basis)
                mode = trial % 4
                while len(pts) < k:
                    if mode == 0:   # extra points in a tiny subspace (few lines among themselves)
                        v = [random.randrange(p) for _ in range(3)] + [0] * (d - 3)
                    elif mode == 1: # extra points on one line through two basis points
                        v = [0] * d; v[0] = random.randrange(p); v[1] = random.randrange(p)
                        if len(pts) > d + p - 2: v[2] = random.randrange(p); v[3] = random.randrange(p); v[4]=random.randrange(p)
                    elif mode == 2: # extra points in top layer, small box
                        v = [random.randrange(p) for _ in range(4)] + [0] * (d - 5) + [1]
                    else:
                        v = [random.randrange(p) for _ in range(d)]
                    if any(v): pts.add(normalize(v, p))
                pts = sorted(pts)
                assert rank(pts, p) == d
                nl = count_lines(pts, p)
                ratio = nl / (k * d / 12)
                trials += 1
                if worst is None or ratio < worst[0]: worst = (ratio, p, d, k, mode, nl)
                assert nl >= k * d / 12, (p, d, k, mode, nl)
    print("T1 lemma 1: %d configurations, min lines/(kd/12) = %.2f at (p,d,k,mode,lines)=%s" % (trials, worst[0], worst[1:]))

# ---------- Test 1b: discrete Loomis-Whitney + AM-GM step ----------
def test_lw():
    cnt = 0
    for h in (2, 3, 4):
        for p in (2, 3):
            allp = list(itertools.product(range(p), repeat=h))
            for _ in range(300):
                S = random.sample(allp, random.randint(1, len(allp)))
                a = len(S)
                projs = [len({s[:j] + s[j+1:] for s in S}) for j in range(h)]
                prod = 1
                for x in projs: prod *= x
                assert prod >= a ** (h - 1)
                assert sum(projs) >= h * a ** (1 - 1 / h) - 1e-9
                if a <= 2 ** h: assert 2 * sum(projs) >= h * a
                cnt += 1
    print("T1b Loomis-Whitney, AM-GM and the halving step: %d random sets OK" % cnt)

# ---------- Test 2: Section 2, exhaustive: W(y), line correspondence, counting bound ----------
def test_section2(p, xs):
    k = len(xs)
    triples = list(itertools.combinations(range(k), 3))
    def eqn(i, j, l):
        # (xj-xi)(yl-yi) - (xl-xi)(yj-yi) = 0
        e = [0] * k
        e[l] = (e[l] + xs[j] - xs[i]) % p
        e[i] = (e[i] - (xs[j] - xs[i])) % p
        e[j] = (e[j] - (xs[l] - xs[i])) % p
        e[i] = (e[i] + (xs[l] - xs[i])) % p
        return tuple(e)
    E = {t: eqn(*t) for t in triples}
    bydim = {}; Ws = {}
    for y in itertools.product(range(p), repeat=k):
        col = [t for t in triples if sum(E[t][s] * y[s] for s in range(k)) % p == 0]
        rows = [E[t] for t in col]
        W = nullspace(rows, k, p)           # basis of W, d x k
        d = len(W)
        assert d >= 2
        # y, constants, x in W
        for vec in (y, (1,) * k, tuple(xs)):
            assert rank(W + [tuple(vec)], p) == d
        # v_i = column i of the basis matrix (coordinates of evaluation functional in dual basis)
        v = [tuple(W[r][i] for r in range(d)) for i in range(k)]
        assert rank(v, p) == d
        for t in triples:
            dep = rank([v[t[0]], v[t[1]], v[t[2]]], p) <= 2
            assert dep == (t in set(col)), (y, t)
        # affine lines of the original points
        aff = set()
        for i, j in itertools.combinations(range(k), 2):
            a = ((y[j] - y[i]) * pow(xs[j] - xs[i], p - 2, p)) % p
            aff.add((a, (y[i] - a * xs[i]) % p))
        assert len(aff) == count_lines(v, p)
        key = tuple(rref(W, p)[0])
        Ws.setdefault(d, set()).add(key)
        bydim[d] = bydim.get(d, 0) + 1
    for d in sorted(bydim):
        assert len(Ws[d]) <= k ** (3 * (k - d))
        assert bydim[d] <= k ** (3 * (k - d)) * p ** d
    print("T2 p=%d xs=%s: all %d y OK (W contains 1, x, y; dependency <=> collinear; affine lines = projective lines);"
          " configurations by dim %s; number of W by dim %s" % (p, xs, p ** k, bydim, {d: len(Ws[d]) for d in Ws}))

# ---------- Test 3: parameter arithmetic of Sections 3 and 4 ----------
def test_params():
    for eta in (Fraction(1, 100), Fraction(1, 20), Fraction(99, 1000)):
        delta = eta / (8 * (2 + 3 * eta))
        assert (2 + 3 * eta) * (1 - 2 * delta) == 2 + 3 * eta - eta / 4 > 2 + 2 * eta
    # Section 3 union bound exponent, evaluated with real numbers for large L (asymptotic statement)
    rows = []
    for L in (2 ** 10, 2 ** 20, 2 ** 40):
        eta = 0.05
        alpha = math.ceil(L ** (1 + eta)); k = 16 * alpha; R = math.ceil(L ** (2 + 3 * eta))
        lR, lk = math.log2(R), math.log2(k)
        worst = -1e300
        for d in set([2, int(4 * lk + 3), int(4 * lk + 4) + 1, k // 2, k]):
            J = k * d / 12 if d >= 4 * lk + 4 else 0
            ex = k * lR + 3 * k * lk + d * L - J - k * (k - 1) / (alpha - 1) * lR
            worst = max(worst, ex / (k * lR))
        rows.append((L, round(worst, 2)))
        assert worst < -8
    print("T3 Section 3 exponent / (k log R), worst d, for L = 2^10, 2^20, 2^40:", rows, "(claimed negative, order -12)")
    # Section 4: with B = max(8, 300/lam), k >= 24 L/lam: exponent <= -7 k log k for d >= B log k
    for lam in (1.0, 5.0, 20.0):
        B = max(8, 300 / lam)
        for L in (100.0, 1e4, 1e6):
            k = math.ceil(24 * L / lam) + 50
            lk = math.log2(k); lR = math.log2(2 * k + 1)
            for d in (B * lk, 2 * B * lk, k):
                if d > k or d < B * lk: continue   # only the high-dimension range d >= B log k
                assert d >= 4 * lk + 4
                ex = k * lR + 3 * k * lk + d * L - lam * k * d / 12
                assert ex <= -7 * k * lk, (lam, L, d, ex / (k * lk))
    print("T3 Section 4 high-dimension exponent <= -7 k log k: OK on samples")

# ---------- Test 4 (draft): Lemma 2 case analysis, exhaustive over monotone B on 4 variables ----------
def test_lemma2():
    n = 4; pts = list(itertools.product((0, 1), repeat=n))
    g = lambda a, b: a & b                      # g = AND on 2 variables, copies I = (x0,x1), J = (x2,x3)
    F = {x: g(x[0], x[1]) | g(x[2], x[3]) for x in pts}
    le = lambda a, b: all(u <= v for u, v in zip(a, b))
    mono = []
    for bits in range(1 << 16):
        B = {x: (bits >> i) & 1 for i, x in enumerate(pts)}
        if all(B[a] <= B[b] for a in pts for b in pts if le(a, b)): mono.append(B)
    c1 = c2 = 0
    for B in mono:
        # C_b(x) is forced only where b = not B(x); elsewhere adversarial (both values tried implicitly:
        # the conclusions below must use only forced values)
        forced0 = {x for x in pts if B[x] == 1}   # C_0(x) = F(x) there
        forced1 = {x for x in pts if B[x] == 0}   # C_1(x) = F(x) there
        hs = [h for h in itertools.product((0, 1), repeat=2) if g(*h) == 0 and B[h + (0, 0)] == 1]
        if hs:
            h = hs[0]; c1 += 1
            for y in itertools.product((0, 1), repeat=2):
                assert (h + y) in forced0 and F[h + y] == g(*y)
        else:
            c2 += 1
            for xI in itertools.product((0, 1), repeat=2):
                x = xI + (0, 0)
                if B[x] == 1: assert g(*xI) == 1          # B alone already correct
                else: assert x in forced1 and F[x] == g(*xI)
                if g(*xI) == 0: assert B[x] == 0
    print("T4 draft Lemma 2: %d monotone B on 4 variables; case 1: %d, case 2: %d; all OK" % (len(mono), c1, c2))

# ---------- Test 5 (draft): Lemma 6 series and Proposition 4/5 arithmetic ----------
def test_draft_arith():
    for m in (2 ** 40, 2 ** 80, 2 ** 200):
        L = math.log2(m)
        for R, k in ((math.ceil(L ** 2.5), math.ceil(L ** 1.06)),):
            a = math.ceil(4 * L / math.log2(R))
            N0 = m * m // (2 * R ** 4)
            tot = 0.0
            for s in range(2, a):
                lw = math.log2(N0) + s * (math.log2(R) - L)
                lt = math.log2(math.comb(k - 2, s - 2)) + lw + math.comb(s, 2) * math.log2(R) / 4
                tot += 2 ** lt
            assert tot <= R ** (-7 / 4) <= 1
            assert k >= 1 + 16 * L / math.log2(R)
    # Proposition 4: sum of the two expectations <= 3 N0 / 8 and 5 N0 / 8 >= m^{3/2} / (4 R^3)
    for R in (3, 5, 10):
        for m in (16 * R * R, 20 * R * R + 7, 100 * R * R):
            N0 = math.floor(m ** 1.5 / (2 * R ** 3))
            e1 = math.comb(N0, 2) * Fraction(math.comb(R, 2) ** 2, math.comb(m, 2))
            e2 = N0 ** 3 * R ** 6 / m ** 3
            assert e1 + e2 <= 3 * N0 / 8 and 5 * N0 / 8 >= m ** 1.5 / (4 * R ** 3)
    print("T5 draft: Lemma 6 series <= R^(-7/4) at m = 2^40, 2^80, 2^200; Proposition 4 arithmetic OK")

if __name__ == "__main__":
    test_lemma1(); test_lw()
    test_section2(5, [0, 1, 2, 3, 4]); test_section2(5, [0, 1, 2, 4]); test_section2(3, [0,1,2])
    test_params(); test_lemma2(); test_draft_arith()
