#!/usr/bin/env python3
"""Audit pass 1 (run 252) of proofs/MONOTONE_HYPERPLANE_BIDIRECTIONAL_ADAPTIVE_SPRINKLING_CHATGPT.md (round 29).
Standard library only. Exact rational arithmetic in T1; exhaustive or random deterministic checks elsewhere."""
import itertools, math, random
from fractions import Fraction as Fr
from math import comb
random.seed(29252)

def dot(u, v): return bin(u & v).count("1") & 1
def pc(x): return bin(x).count("1")
def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0: break
        s = (s - 1) & mask
def bits(mask): return [i for i in range(mask.bit_length()) if mask >> i & 1]

# ---------- polynomials in p with Fraction coefficients ----------
def pmul(a, b):
    c = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] += x * y
    return c
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def ppow(a, n):
    r = [Fr(1)]
    for _ in range(n): r = pmul(r, a)
    return r
def pint(a, lo, hi):
    return sum(c * (hi ** (i + 1) - lo ** (i + 1)) / (i + 1) for i, c in enumerate(a))

ODD = [v for v in range(16) if pc(v) % 2 == 1]   # k = 4, r = 8, every 3 columns independent
ALL3 = list(range(1, 8))                           # k = 3, r = 7, every 2 columns independent

def rand_monotone(r, nterms, width):
    ts = []
    for _ in range(nterms):
        t = 0
        for i in random.sample(range(r), random.randint(1, width)): t |= 1 << i
        ts.append(t)
    return lambda x: int(any((x & t) == t for t in ts))

# ---------------- T1: the four density shifts (1), exact ----------------
def T1():
    worst = Fr(0); n = 0
    for cols, k in ((ODD, 4), (ALL3, 3)):
        r = len(cols)
        for trial in range(12):
            g = rand_monotone(r, random.randint(1, 4), 3)
            for eta in (Fr(1, 50), Fr(1, 10), Fr(1, 4), Fr(3, 5)):
                tot = [Fr(0)] * 4   # X->Zplus, Y->Zminus, Y->Yplus, X->Xminus
                for e in range(r):
                    for u in range(1 << k):
                        if not dot(u, cols[e]): continue
                        wgt = Fr(1, r * 2 ** (k - 1))
                        H = sum(1 << i for i in range(r) if not dot(u, cols[i])); h = pc(H)
                        cnt = [[0] * (h + 1) for _ in range(2)]  # accepted sets by weight, e absent / present
                        for X in subsets(H):
                            cnt[0][pc(X)] += g(X); cnt[1][pc(X)] += g(X | 1 << e)
                        # thinning probability v as polynomial in p: base p, up p+(1-p)eta, down p(1-eta)
                        base = [Fr(0), Fr(1)]; up = [eta, 1 - eta]; down = [Fr(0), 1 - eta]
                        def acc(c, v):
                            one_minus = [1 - v[0], -v[1]]
                            s = [Fr(0)]
                            for j in range(h + 1):
                                if c[j]: s = padd(s, [c[j] * x for x in pmul(ppow(v, j), ppow(one_minus, h - j))])
                            return 4 * pint(s, Fr(1, 4), Fr(1, 2))
                        tot[0] += wgt * (acc(cnt[0], up) - acc(cnt[0], base))
                        tot[1] += wgt * (acc(cnt[1], base) - acc(cnt[1], down))
                        tot[2] += wgt * (acc(cnt[1], up) - acc(cnt[1], base))
                        tot[3] += wgt * (acc(cnt[0], base) - acc(cnt[0], down))
                for x in tot:
                    assert 0 <= x <= 4 * eta, (x, eta)
                    worst = max(worst, x / (4 * eta)); n += 1
    print("T1 the four shifts of (1) (from X up, from Y down, from Y up, from X down) are in [0, 4 eta], exact: %d cases OK, max ratio to 4 eta = %.3f" % (n, float(worst)))

# ---------------- strip probes in the round-24 sense ----------------
def make_probe(r, B, a, b):
    """zero if |x_B| < a, one if |x_B| > b, random monotone function of ALL bits inside the strip"""
    inner = rand_monotone(r, random.randint(1, 3), 3)
    def f(x):
        c = pc(x & B)
        if c < a: return 0
        if c > b: return 1
        return inner(x)
    return f

def make_outer(J, r):
    """monotone DNF in J probe bits and r raw bits; term = (probe index set, raw mask)"""
    terms = []
    for _ in range(random.randint(2, 4)):
        P = frozenset(random.sample(range(J), random.randint(1, min(3, J))))
        R = 0
        for i in random.sample(range(r), random.randint(0, 2)): R |= 1 << i
        terms.append((P, R))
    def G(x, v):
        return int(any((x & R) == R and all(v[j] for j in P) for P, R in terms))
    return G, terms

def neg_certs(terms, J, r, x, v):
    """all minimal-ish negative certificates at (x, v): choose in each term one false literal"""
    opts = []
    for P, R in terms:
        o = [("p", j) for j in P if not v[j]] + [("r", i) for i in bits(R) if not x >> i & 1]
        if not o: return None
        opts.append(o)
    return opts

# ---------------- T2: Section 2 steps (b) and (c), deterministic part ----------------
def T2():
    r = 12; full = (1 << r) - 1
    nb = nc = ctl_b = ctl_c = 0
    for trial in range(4000):
        J = random.randint(1, 4); w = random.randint(1, 2)
        Bs, As, bs, probes = [], [], [], []
        for j in range(J):
            B = 0
            for i in random.sample(range(r), random.randint(6, 9)): B |= 1 << i
            a = random.randint(1, 4); b = a + random.randint(0, w - 1)
            Bs.append(B); As.append(a); bs.append(b); probes.append(make_probe(r, B, a, b))
        G, terms = make_outer(J, r)
        env = lambda x: G(x, [p(x) for p in probes])
        X = random.getrandbits(r); e = random.choice([i for i in range(r) if not X >> i & 1] or [0])
        if X >> e & 1: continue
        Y = X | 1 << e
        vY = [p(Y) for p in probes]; vX = [p(X) for p in probes]
        # UP: positive certificates at Y excluding e = true terms whose raw part avoids e
        for P, R in terms:
            if (Y & R) == R and all(vY[j] for j in P) and not R >> e & 1:
                for extra in (w + 1, w):
                    Z = X; ok = True
                    for j in P:
                        avail = [i for i in bits(Bs[j] & ~X & full) if i != e]
                        if len(avail) < extra: ok = False; break
                        for i in random.sample(avail, extra): Z |= 1 << i
                    if not ok: continue
                    if extra == w + 1:
                        assert env(Z) == 1 and all(probes[j](Z) for j in P); nb += 1
                    else:
                        # control: only w additions per probe, and nothing else added
                        if not all(pc(Z & Bs[j]) > bs[j] for j in P): ctl_b += 1
        # DOWN: negative certificates at X excluding e
        opts = neg_certs(terms, J, r, X, vX)
        if opts is not None and env(X) == 0:
            for _ in range(3):
                cert = [random.choice(o) for o in opts]
                if ("r", e) in cert: continue
                for extra in (w + 1, w):
                    Z = Y; ok = True
                    for kind, j in cert:
                        if kind != "p": continue
                        sel = bits(Bs[j] & X)
                        if len(sel) < extra: ok = False; break
                        for i in random.sample(sel, extra): Z &= ~(1 << i)
                    if not ok: continue
                    if extra == w + 1:
                        assert Z >> e & 1 and env(Z) == 0; nc += 1
                    else:
                        if not all(pc(Z & Bs[j]) < As[j] for kind, j in cert if kind == "p"): ctl_c += 1
    print("T2 Section 2 (b): w+1 additions in each certificate probe force the envelope to accept without e: %d certificates OK; (c): w+1 deletions force it to reject with e present: %d certificates OK" % (nb, nc))
    print("   controls with only w modifications per probe: saturation above b_j fails in %d cases, below a_j in %d cases (the +1 pays for e in B_j)" % (ctl_b, ctl_c))

# ---------------- T3: Section 3, crossed evaluations, exhaustive on r = 7 ----------------
def T3():
    r = 7; n_edges = n_up = n_down = n_rob = 0
    for trial in range(40):
        J = 3
        probes = []
        for j in range(J):
            B = 0
            for i in random.sample(range(r), 5): B |= 1 << i
            a = random.randint(1, 3); probes.append(make_probe(r, B, a, a + random.randint(0, 1)))
        G, terms = make_outer(J, r)
        val = [[p(x) for p in probes] for x in range(1 << r)]
        for X in range(1 << r):
            for e in range(r):
                if X >> e & 1: continue
                Y = X | 1 << e
                assert all(val[X][j] <= val[Y][j] for j in range(J))
                if G(X, val[X]) == 0 and G(Y, val[Y]) == 1:
                    n_edges += 1
                    Q = G(X, val[Y]); Rs = G(Y, val[X])
                    if Q:   # some true term at (X, vY): raw part inside X, hence without e; it is also true at (Y, vY)
                        t = [(P, R) for P, R in terms if (X & R) == R and all(val[Y][j] for j in P)]
                        assert t and all(not R >> e & 1 for P, R in t); n_up += 1
                    if not Rs:  # every term false at (Y, vX) through a literal other than e; same literals false at (X, vX)
                        for P, R in terms:
                            assert any(not val[X][j] for j in P) or any(not Y >> i & 1 for i in bits(R))
                        n_down += 1
                    if not Q and Rs:
                        n_rob += 1
                        free = [j for j in range(J) if val[X][j] < val[Y][j]]
                        for ch in itertools.product((0, 1), repeat=len(free)):
                            v = list(val[X])
                            for j, c in zip(free, ch): v[j] = c
                            assert G(X, v) == 0 and G(Y, v) == 1
    print("T3 Section 3 exhaustive on 40 mixed functions (r = 7): %d critical edges; Qstar = 1 on %d (certificate without e), Rstar = 0 on %d (certificate without e), robust raw pivots %d (G(X,v) = 0, G(Y,v) = 1 for every v between)" % (n_edges, n_up, n_down, n_rob))

# ---------------- T4: Section 4, guards and the signed inequalities ----------------
def T4():
    r = 9; full = (1 << r) - 1; n = sat_up = sat_dn = ctl = 0
    for trial in range(60):
        J = 3; w = random.randint(1, 2)
        Bs, As, bs, probes = [], [], [], []
        for j in range(J):
            B = 0
            for i in random.sample(range(r), 6): B |= 1 << i
            a = random.randint(1, 3); b = a + w - 1
            Bs.append(B); As.append(a); bs.append(b); probes.append(make_probe(r, B, a, b))
        G, terms = make_outer(J, r)
        Lg = lambda x: [int(pc(x & Bs[j]) >= As[j]) for j in range(J)]
        Ug = lambda x: [int(pc(x & Bs[j]) > bs[j]) for j in range(J)]
        g = lambda x: G(x, [p(x) for p in probes])
        glo = lambda x: G(x, Ug(x)); ghi = lambda x: G(x, Lg(x))
        for X in range(1 << r):
            assert glo(X) <= g(X) <= ghi(X)
            for e in range(r):
                if X >> e & 1: continue
                Y = X | 1 << e
                d = g(Y) - g(X)
                assert d - (ghi(Y) - ghi(X)) <= ghi(X) - glo(X)
                assert d - (glo(Y) - glo(X)) <= ghi(Y) - glo(Y)
                n += 1
            if ghi(X) == 1 and glo(X) == 0 and trial < 20:
                LX = Lg(X); UX = Ug(X)
                for P, R in terms:   # positive certificate at (X, L(X))
                    if (X & R) == R and all(LX[j] for j in P):
                        for extra in (w, w - 1):
                            Z = X; ok = True
                            for j in P:
                                avail = bits(Bs[j] & ~X & full)
                                if len(avail) < extra: ok = False; break
                                for i in random.sample(avail, extra): Z |= 1 << i
                            if not ok: continue
                            if extra == w: assert glo(Z) == 1; sat_up += 1
                            elif not all(pc(Z & Bs[j]) > bs[j] for j in P): ctl += 1
                opts = neg_certs(terms, J, r, X, UX)   # negative certificate at (X, U(X))
                cert = [random.choice(o) for o in opts]
                Z = X; ok = True
                for kind, j in cert:
                    if kind != "p": continue
                    sel = bits(Bs[j] & X)
                    if len(sel) < w: ok = False; break
                    for i in random.sample(sel, w): Z &= ~(1 << i)
                if ok: assert ghi(Z) == 0; sat_dn += 1
    print("T4 Section 4: g_low <= g <= g_high and both signed pointwise inequalities on %d edges of 60 mixed circuits; gap states: w additions force g_low = 1 (%d certificates), w deletions force g_high = 0 (%d certificates); control with w-1 additions fails to saturate in %d cases" % (n, sat_up, sat_dn, ctl))

# ---------------- T5: Section 6, the pointwise example ----------------
def G_groups(q, l, true_of):
    """true_of(A) for A a frozenset of q/2 group indices; G = OR_{|E|<=l} AND_{A disjoint from E} v_A"""
    half = q // 2
    As = [frozenset(c) for c in itertools.combinations(range(q), half)]
    val = {A: true_of(A) for A in As}
    for s in range(l + 1):
        for E in itertools.combinations(range(q), s):
            Es = set(E)
            if all(val[A] for A in As if not (A & Es)): return 1
    return 0

def T5():
    out = []
    # group level: forward = set D of groups receiving an addition (probe A true iff A meets D);
    # backward = set D of groups with a deletion, e0 kept (probe A true iff A misses D)
    for q in (4, 8, 12):
        l = q // 4
        fmin = bmin = None
        for s in range(q + 1):
            D = set(range(s))   # by symmetry only |D| matters; checked below for all D when q <= 8
            f = G_groups(q, l, lambda A: bool(A & D)); b = G_groups(q, l, lambda A: not (A & D))
            if q <= 8:
                for Dc in itertools.combinations(range(q), s):
                    Dc = set(Dc)
                    assert G_groups(q, l, lambda A: bool(A & Dc)) == f and G_groups(q, l, lambda A: not (A & Dc)) == b
            if s <= l: assert f == 0 and b == 1
            if f and fmin is None: fmin = s
            if not b and bmin is None: bmin = s
        assert fmin == q // 2 - l + 1 and bmin == l + 1
        nterms = sum(comb(q, s) for s in range(l + 1))
        assert comb(q, q // 2) <= 2 ** q and nterms <= 2 ** q
        out.append((q, l, comb(q, q // 2), nterms, fmin, bmin))
    print("T5 Section 6, group level: (q, l, J, terms, least number of groups to add to for g = 1, least number of groups to delete from for g = 0) =", out)
    # coordinate level, q = 4, l = 1: per group a = 2 selected, 2 available inside, 1 outside; e0 extra
    q, l, a = 4, 1, 2
    groups = []; idx = 0; Xm = 0
    for j in range(q):
        m = 0
        for t in range(5):
            m |= 1 << idx
            if t < a: Xm |= 1 << idx
            idx += 1
        groups.append(m)
    e0 = idx; r = idx + 1; b = (q // 2) * a
    As = [frozenset(c) for c in itertools.combinations(range(q), q // 2)]
    BA = {A: sum(groups[j] for j in A) for A in As}
    def g(z):
        return G_groups(q, l, lambda A: pc(z & BA[A]) >= b + 1 or (pc(z & BA[A]) >= b and z >> e0 & 1))
    Ym = Xm | 1 << e0
    assert g(Xm) == 0 and g(Ym) == 1
    # monotone and strip probe of width one on B_A
    for A in As:
        for _ in range(300):
            z = random.getrandbits(r); c = pc(z & BA[A])
            hv = int(c >= b + 1 or (c >= b and z >> e0 & 1))
            assert (c < b and hv == 0) or (c > b and hv == 1) or c == b
    others = [i for i in range(r) if i != e0 and not Xm >> i & 1]
    fmin = None
    for s in range(0, 4):
        for add in itertools.combinations(others, s):
            if g(Xm | sum(1 << i for i in add)):
                fmin = s; break
        if fmin is not None: break
    sel = bits(Xm); bmin = None
    for s in range(0, 4):
        for rem in itertools.combinations(sel, s):
            if not g(Ym & ~sum(1 << i for i in rem)):
                bmin = s; break
        if bmin is not None: break
    assert fmin == q // 2 - l + 1 and bmin == l + 1 and fmin > l and bmin > l
    # exact certificate sizes
    c1 = min(pc(S) for S in subsets(Ym) if g(S))
    zeros = ((1 << r) - 1) & ~Xm
    c0 = min(pc(S) for S in subsets(zeros) if not g(((1 << r) - 1) & ~S))
    minB = min(pc(m) for m in BA.values())
    assert c1 >= b and c0 >= minB - b
    print("   coordinate level (q = 4, l = 1, a = 2, r = %d): g(X) = 0, g(Y) = 1; least number of added coordinates other than e0 (inside or outside) making g(X+) = 1: %d; least number of deleted selected coordinates making g(Y-) = 0: %d; c1(Y) = %d >= b = %d; c0(X) = %d >= min|B_A| - b = %d" % (r, fmin, bmin, c1, b, c0, minB - b))

# ---------------- T6: the Chernoff step with an explicit K ----------------
def T6():
    K = 16; worst = 0.0; n = 0
    for N in (200, 1000, 5000, 20000):
        for w in (0, 1, 2, 5, 10, 30):
            for C in (1, 2, 10, 100, 10 ** 4, 10 ** 6):
                eta = K * (w + math.log(C + 1)) / N
                if eta >= 1: continue
                # P[Bin(N, eta) <= w] exactly in floating point (log space)
                tail = 0.0
                for j in range(w + 1):
                    lg = math.lgamma(N + 1) - math.lgamma(j + 1) - math.lgamma(N - j + 1) + j * math.log(eta) + (N - j) * math.log(1 - eta)
                    tail += math.exp(lg)
                assert tail <= 1 / (2 * C), (N, w, C, tail)
                worst = max(worst, tail * 2 * C); n += 1
    print("T6 Chernoff step with K = 16: P[Bin(alpha r, eta) <= w] <= 1/(2C) in %d parameter triples (alpha r from 200 to 20000, w <= 30, C <= 10^6); max of 2C * tail = %.2e" % (n, worst))

T1(); T2(); T3(); T4(); T5(); T6()
print("ALL TESTS PASSED")
