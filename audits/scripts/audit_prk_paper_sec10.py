#!/usr/bin/env python3
"""Audit run 184: papers/partition_rank_hardness.tex Section 10 (R128/R129, R130-R132, R133).
Standard library only.  python3 audits/scripts/audit_prk_paper_sec10.py
T1  R129 construction, built literally from the paper text: VC, part one, labelling hypotheses, entropies.
T2  R130 choice of m and n; counting inequality of (2); AR(<1>).
T3  R133 (a): exponent inequality, Gaussian binomial bound, exact expected bias in small cases.
"""
import itertools, math, random
from fractions import Fraction
random.seed(184)

def hitting(cells):
    """minimum number of vertices meeting every cell (cells: tuples of hashable vertices)"""
    best = [len(cells)]
    def rec(cs, k):
        if k >= best[0]: return
        if not cs: best[0] = k; return
        c = min(cs, key=len)
        for v in c:
            rec([d for d in cs if v not in d], k + 1)
    rec(list(cells), 0); return best[0]

def r129(n, E0, t, stars=True):
    """cells (part1, part2, part3) of the tensor in the proof of R128/R129; returns cells, part-one list, G edges"""
    Y = [('Y', j) for j in range(n - t - 1)]
    V0 = [('v', i) for i in range(n)]
    cells = []; part1 = list(V0); EG = []
    for (u, v) in E0:
        e = ('e', u, v); EG.append(e)
        x = ('x', e); y = ('y', e)               # u(A) x(B) y(C) v(A)
        cells.append((('v', u), x, ('p', e, 1)))     # A-B edge, private in C
        cells.append((('p', e, 2), x, y))            # B-C edge, private in A
        cells.append((('v', v), ('p', e, 3), y))     # C-A edge, private in B
        part1.append(('p', e, 2))
    for w in range(n):
        for yj in Y:
            e = ('j', w, yj); EG.append(e)
            x = ('x', e); y1 = ('y1', e)         # w(A) x(C) y'(A) y_j(B)
            cells.append((('v', w), ('p', e, 1), x))  # A-C, private in B
            cells.append((y1, ('p', e, 2), x))        # C-A, private in B
            cells.append((y1, yj, ('p', e, 3)))       # A-B, private in C
            part1.append(y1)
    k = len(part1)
    core = list(cells)
    if stars:
        for s in range(k):
            c = ('s', s); part1.append(c)
            for i in range(2 * k):
                cells.append((c, ('sb', s, i), ('sc', s, i)))
    return cells, core, part1, EG, k

def vc_graph(n, E):
    for r in range(n + 1):
        for S in itertools.combinations(range(n), r):
            if all(u in S or v in S for u, v in E): return r

def lab_hyp(cells):
    """hypotheses of Lemma 2.1 with M empty: every cell has a degree-one vertex, and no cell with a private
    vertex shares its other two vertices with another cell"""
    deg = {}
    for c in cells:
        for i, v in enumerate(c): deg[(i, v)] = deg.get((i, v), 0) + 1
    seen = set()
    for c in cells:
        priv = [i for i in range(3) if deg[(i, c[i])] == 1]
        if not priv: return False
    for i in range(3):
        proj = {}
        for c in cells:
            key = c[:i] + c[i+1:]
            proj[key] = proj.get(key, 0) + 1
        if any(m > 1 for m in proj.values()): return False   # stronger than needed: all three projections injective
    return True

def entropies(cells, part1):
    """distribution uniform on part one, each vertex's mass spread equally over its cells; None if a vertex has no cell"""
    by = {}
    for c in cells: by.setdefault(c[0], []).append(c)
    if any(v not in by for v in part1): return None
    P = {}
    for v in part1:
        for c in by[v]: P[c] = Fraction(1, len(part1) * len(by[v]))
    out = []
    for i in range(3):
        m = {}
        for c, p in P.items(): m[c[i]] = m.get(c[i], 0) + p
        out.append(-sum(float(p) * math.log2(float(p)) for p in m.values()))
    return out

def t1():
    ok = bad = deg = 0; cnt = 0; example = None
    for n in (2, 3, 4):
        allE = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(allE)):
            E0 = [e for i, e in enumerate(allE) if mask >> i & 1]
            for t in range(0, n):
                if n == 4 and random.random() > 0.35: continue
                cells, core, part1, EG, k = r129(n, E0, t)
                cnt += 1
                vc0 = vc_graph(n, E0)
                vcG = min(n, (n - t - 1) + vc0) if n - t - 1 > 0 else vc0
                h = hitting(core) if len(core) <= 21 else None
                if h is not None:
                    assert h == vcG + len(EG), (n, E0, t, h, vcG, len(EG))
                assert k == n + len(EG) and len(part1) == 2 * k
                assert lab_hyp(cells)
                sr = vcG + len(EG) + k        # VC of the whole support: stars are components with VC 1
                H = entropies(cells, part1)
                pred = (vc0 > t)
                if H is None:
                    deg += 1
                    # part one has vertices in no cell: true first dimension is smaller
                    used = len({c[0] for c in cells})
                    if example is None: example = (n, E0, t, sr, used, 2 * k)
                    assert t == n - 1
                    continue
                assert min(H) >= math.log2(2 * k) - 1e-9, (H, k)
                assert (sr == 2 * k) == pred
                ok += 1
    print("T1 instances", cnt, ": equivalence sr = 2k = Q~ iff VC(G0) > t holds on", ok,
          "; degenerate (a part-one vertex in no cell, all with t = n - 1):", deg)
    n, E0, t, sr, used, twok = example
    print("   degenerate example: n =", n, "E0 =", E0, "t =", t, ": sr =", sr, ", first dimension actually used =", used,
          ", 2k of the paper =", twok, "(VC(G0) > t is false, yet sr equals the true Q~ =", used, ")" if sr == used else ")")

def t2():
    c = 0
    for eps in (Fraction(1, 2), Fraction(1, 3), Fraction(1, 10), Fraction(9, 10), Fraction(2, 7)):
        for n0 in range(1, 40):
            for t in range(0, n0):
                m = 0
                while m + t + 1 < math.ceil((1 - eps) * (n0 + m)): m += 1
                n = n0 + m
                while math.ceil((1 - eps) * n) < m + t + 1: n += 1
                assert math.ceil((1 - eps) * n) == m + t + 1 and n >= n0 + m
                assert m <= n0 / eps + 1 and n <= (m + t + 1) / (1 - eps) + 1
                c += 1
    for D in range(3, 9):
        for n in range(2, 12):
            assert all(n**a + n**(D - a) <= n**(D - 1) + n for a in range(1, D))
    for q in (2, 3, 5, 7):
        z = sum(1 for x in range(q) for y in range(q) if x * y % q == 0)
        assert z == 2 * q - 1
    print("T2 choice of (m, n) verified on", c, "triples (eps, n0, t); n^a + n^(D-a) <= n^(D-1) + n; |{xy = 0}| = 2q - 1")

def gauss(j, a, q):
    num = den = 1
    for i in range(a):
        num *= q**(j - i) - 1; den *= q**(i + 1) - 1
    return num // den

def gf(q_bits):
    """GF(2^j) multiplication, j = 2 or 3"""
    poly = {2: 0b111, 3: 0b1011}[q_bits]
    def mul(a, b):
        r = 0
        for i in range(q_bits):
            if b >> i & 1: r ^= a << i
        for i in range(2 * q_bits - 2, q_bits - 1, -1):
            if r >> i & 1: r ^= poly << (i - q_bits)
        return r
    return mul

def rank2(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)

def t3():
    for j in range(1, 14):
        for n in range(j, j + 8):
            for a in range(1, j + 1):
                for b in range(1, j + 1):
                    lhs = a * (j - a) + b * (j - b) + (a + b) * n - n * min(j, a + b - 1)
                    assert lhs <= j * n, (j, n, a, b)
    for q in (2, 3, 4, 5, 7):
        for j in range(1, 13):
            for a in range(0, j + 1):
                assert gauss(j, a, q) <= 4 * q**(a * (j - a))
    res = []
    for j, n in ((2, 2), (2, 3), (2, 4), (3, 3)):
        mul = gf(j); Q = 2**j
        vecs = list(itertools.product(range(Q), repeat=n))
        tot = Fraction(0)
        # group x by its tuple (cheap enough): dim XY for each pair
        for x in vecs:
            for y in vecs:
                d = rank2([mul(a, b) for a in x for b in y])
                dx = rank2(list(x)); dy = rank2(list(y))
                assert (dx == 0 or dy == 0) or d >= min(j, dx + dy - 1)
                tot += Fraction(1, 2**(n * d))
        e = tot / Q**(2 * n)
        bound = Fraction(2 + 16 * j * j, Q**n)
        assert e <= bound
        res.append((j, n, float(e * Q**n)))
    print("T3 exponent inequality for j <= 13, n in [j, j+7]; Gaussian binomials <= 4 q^(a(j-a));")
    print("   exact E[bias over F_(2^j)] * Q^n for (j, n):", [(j, n, round(v, 4)) for j, n, v in res], "(bound 2 + 16 j^2)")

t1(); t2(); t3()
