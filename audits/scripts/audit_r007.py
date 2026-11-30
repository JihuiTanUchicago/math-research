#!/usr/bin/env python3
"""Second AI audit of proofs/R007_LINEAR_HARDNESS.md (Python 3 stdlib only).

Exterior algebra over F2 = squarefree commutative algebra.
A polynomial is a set of monomials; a monomial is an int bitmask.

Tests:
 T1  Artin-Schreier tower to F_{2^16} as in section 1 (trace-1 choice,
     T^2+T+a), field axioms spot-checked, and irreducibility of every
     T^2+T+a used, checked exhaustively for the levels of degree <= 8.
 T2  Anchor: every nonzero element of B (2s = 4, l = 16) has rank 2l = 32.
 T3  Lemma 2 exhaustively for dim Z = 6, d = 1, 2 (with a pencil of
     nondegenerate forms), and the necessity of the rank hypothesis.
 T4  Section 2: for every 3-CNF with m <= 2 clauses on 3 variables (all
     literal choices), the affine space A has an all-rank<=1 point iff
     the formula is satisfiable (exhaustive over A).
 T5  Forward direction of Theorem 3 on the FULL construction for
     satisfiable formulas with m = 1 (s = 2, l = 16, dim X = 58): builds
     F_i, G_i from a satisfying point and checks Q_* + sum F_i G_i in
     I_4(U) by an exact membership test.
 T6  Step 4 of the reverse direction: for random F_i, G_i of the normal
     form of step 3 (random linear forms u, u', v, v' over all local
     variables other than y, z; random alpha, beta), the coefficient of
     each table monomial in the anchor-free part equals the claimed
     coordinate.
"""
import itertools, random, sys, time

random.seed(7)

def mul(P, Q):
    out = set()
    for a in P:
        for b in Q:
            if a & b == 0:
                out ^= {a | b}
    return out

def add(*Ps):
    out = set()
    for P in Ps:
        out ^= set(P)
    return out

def rank_bivector(P, n):
    """rank of the alternating matrix of a quadratic P (set of 2-bit masks)"""
    rows = [0] * n
    for m in P:
        i, j = [k for k in range(n) if m >> k & 1]
        rows[i] ^= 1 << j
        rows[j] ^= 1 << i
    r = 0
    piv = {}
    for row in rows:
        x = row
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                r += 1
                break
    return r

# ---------------- T1: field tower ----------------
class Tower:
    """F_{2^(2^k)} as nested pairs encoded in an int of 2^k bits."""
    def __init__(self, k):
        self.levels = []  # list of (d, a) : level of degree 2d built from degree d with T^2+T+a
        d = 1
        while d < 2 ** k:
            a = self.choose_trace_one(d)
            self.levels.append((d, a))
            d *= 2
        self.deg = d

    def mulf(self, x, y, d):
        if d == 1:
            return x & y
        h = d // 2
        a = dict(self.levels)[h]
        mask = (1 << h) - 1
        x0, x1 = x & mask, x >> h
        y0, y1 = y & mask, y >> h
        p00 = self.mulf(x0, y0, h)
        p11 = self.mulf(x1, y1, h)
        cross = self.mulf(x0 ^ x1, y0 ^ y1, h) ^ p00 ^ p11  # x0y1+x1y0
        c0 = p00 ^ self.mulf(p11, a, h)
        c1 = cross ^ p11
        return c0 | (c1 << h)

    def sq(self, x, d):
        return self.mulf(x, x, d)

    def trace(self, x, d):
        t, z = 0, x
        for _ in range(d):
            t ^= z
            z = self.sq(z, d)
        return t  # an element of the prime field: 0 or 1

    def choose_trace_one(self, d):
        for j in range(d):
            if self.trace(1 << j, d) == 1:
                return 1 << j
        raise RuntimeError("no basis element of trace 1")

def T1():
    F = Tower(4)
    d = F.deg
    assert d == 16
    # trace values are 0/1
    for x in random.sample(range(1, 1 << d), 200):
        assert F.trace(x, d) in (0, 1)
    # field: no zero divisors on random pairs, inverse exists (x^(2^d-2))
    for _ in range(300):
        x = random.randrange(1, 1 << d)
        y = random.randrange(1, 1 << d)
        assert F.mulf(x, y, d) != 0
        z = random.randrange(1, 1 << d)
        assert F.mulf(F.mulf(x, y, d), z, d) == F.mulf(x, F.mulf(y, z, d), d)
        assert F.mulf(x, y ^ z, d) == F.mulf(x, y, d) ^ F.mulf(x, z, d)
        assert F.mulf(x, y, d) == F.mulf(y, x, d)
    # irreducibility of T^2+T+a at levels of degree <= 8: no root u with u^2+u=a
    for (h, a) in F.levels:
        if h <= 8:
            assert all(F.sq(u, h) ^ u != a for u in range(1 << h)), h
    # x^(2^d) = x on random elements (Frobenius of order d)
    for _ in range(50):
        x = random.randrange(1 << d)
        z = x
        for _ in range(d):
            z = F.sq(z, d)
        assert z == x
    print("T1 ok: tower", [(h, bin(a)) for h, a in F.levels], "degree", d)
    return F

# ---------------- variable layout ----------------
def layout(s, l):
    names = []
    def v(nm):
        names.append(nm)
        return len(names) - 1
    idx = {}
    for i in range(s):
        for nm in ["a", "b", "c", "d", "p", "q", "pp", "qq", "r", "s", "rr", "ss"]:
            idx[(nm, i)] = v(f"{nm}{i}")
    idx["y"] = v("y")
    idx["z"] = v("z")
    L = [v(f"l{j}") for j in range(l)]
    R = [v(f"r{j}") for j in range(l)]
    return idx, L, R, len(names)

def bit(k):
    return 1 << k

def anchor_forms(F, l, L, R, elems):
    """P_a = sum_ij (M_a)_ij l_i r_j, M_a = matrix of multiplication by a in the bit basis"""
    out = []
    for a in elems:
        P = set()
        for j in range(l):
            col = F.mulf(a, 1 << j, l)  # image of basis vector j
            for i in range(l):
                if col >> i & 1:
                    P ^= {bit(L[i]) | bit(R[j])}
        out.append(P)
    return out

def T2(F):
    s, l = 2, 16
    idx, L, R, n = layout(s, l)
    elems = [1 << j for j in range(2 * s)]
    forms = anchor_forms(F, l, L, R, elems)
    for c in range(1, 1 << (2 * s)):
        P = add(*[forms[j] for j in range(2 * s) if c >> j & 1])
        assert rank_bivector(P, n) == 2 * l
    print("T2 ok: all 15 nonzero elements of B have rank", 2 * l)
    return idx, L, R, n, forms

# ---------------- T3: Lemma 2 ----------------
def T3():
    n = 6
    # F_8 multiplication matrices give bipartite forms on 3+3 variables (rank 6)
    def f8mul(x, y):
        r = 0
        for i in range(3):
            if y >> i & 1:
                r ^= x << i
        for k in (4, 3):
            if r >> k & 1:
                r ^= 0b1011 << (k - 3)
        return r
    def P(a):
        S = set()
        for j in range(3):
            col = f8mul(a, 1 << j)
            for i in range(3):
                if col >> i & 1:
                    S ^= {bit(i) | bit(3 + j)}
        return S
    H1, H2 = P(1), P(2)
    for c in (1, 2, 3):
        assert rank_bivector(add(*[h for k, h in enumerate((H1, H2)) if c >> k & 1]), n) == 6
    lin = lambda w: {bit(k) for k in range(n) if w >> k & 1}
    for w in range(1, 64):  # d = 1
        assert mul(H1, lin(w))
    for w1 in range(64):  # d = 2
        for w2 in range(64):
            if (w1 or w2):
                assert add(mul(H1, lin(w1)), mul(H2, lin(w2))), (w1, w2)
    # necessity: rank exactly 2d fails
    assert not mul({bit(0) | bit(1)}, lin(1))
    print("T3 ok: Lemma 2 exhaustive for dim 6, d = 1, 2; hypothesis rank > 2d needed")

# ---------------- T4: section 2 ----------------
def clause_matrices(clauses, nvars):
    """Affine space A as parametrization: free parameters are the SAT variables and
    one w per clause.  Entries of each matrix are affine functions of parameters,
    exactly as in section 2 (alpha, beta, gamma = literal-false indicators)."""
    npar = nvars + len(clauses)
    mats = []  # each matrix: 4 entries (row-major), each (linear mask, const)
    for ci, cl in enumerate(clauses):
        ind = []
        for (v, neg) in cl:  # literal is x_v (neg=False) or not x_v; false indicator
            ind.append((1 << v, 0 if neg else 1))
        al, be, ga = ind
        w = (1 << (nvars + ci), 0)
        one, zero = (0, 1), (0, 0)
        mats.append([one, al, be, w])
        mats.append([one, w, ga, zero])
    return npar, mats

def rank_le1(e):
    a, b, c, d = e
    return (a & d) ^ (b & c) == 0

def T4():
    lits = [(v, ng) for v in range(3) for ng in (False, True)]
    cls = list(itertools.combinations_with_replacement(lits, 3))
    cls = [c for c in cls]
    count = 0
    for m in (1, 2):
        for clauses in itertools.combinations_with_replacement(cls, m):
            npar, mats = clause_matrices(clauses, 3)
            sat = any(all(any(((x >> v) & 1) ^ ng for (v, ng) in c) for c in clauses) for x in range(8))
            # the affine space A: enumerate parameters; A is the image (dim D <= 4s)
            found = False
            for p in range(1 << npar):
                ok = True
                for M in mats:
                    e = [(bin(lm & p).count("1") + c0) & 1 for (lm, c0) in M]
                    if not rank_le1(e):
                        ok = False
                        break
                if ok:
                    found = True
                    break
            assert found == sat, clauses
            count += 1
    print("T4 ok: section 2 equivalence on", count, "formulas with m <= 2 over 3 variables")

# ---------------- T5: forward certificate on the full construction ----------------
def build(F, clauses, nvars, forms, idx, L, R, n):
    s = 2 * len(clauses)
    npar, mats = clause_matrices(clauses, nvars)
    def out_quad(i, e):  # matrix e (row-major rows a/b, cols c/d) -> quadratic in C_i
        a, b, c, d = (idx[(x, i)] for x in "abcd")
        mons = [bit(a) | bit(c), bit(a) | bit(d), bit(b) | bit(c), bit(b) | bit(d)]
        return {mons[k] for k in range(4) if e[k]}
    # C_0 : parameters zero
    C0 = add(*[out_quad(i, [c0 for (_, c0) in M]) for i, M in enumerate(mats)])
    # D : basis = images of unit parameters (linear parts)
    Dbasis = []
    for j in range(npar):
        Dbasis.append(add(*[out_quad(i, [(lm >> j) & 1 for (lm, _) in M]) for i, M in enumerate(mats)]))
    P = forms[0::2]
    Rf = forms[1::2]
    A = [{bit(idx[("p", i)]) | bit(idx[("q", i)]), bit(idx[("pp", i)]) | bit(idx[("qq", i)])} for i in range(s)]
    B = [{bit(idx[("r", i)]) | bit(idx[("s", i)]), bit(idx[("rr", i)]) | bit(idx[("ss", i)])} for i in range(s)]
    y, z = bit(idx["y"]), bit(idx["z"])
    Qs = add(*[mul(add(P[i], A[i]), add(Rf[i], B[i])) for i in range(s)], mul({y | z}, C0))
    return s, mats, npar, C0, Dbasis, P, Rf, A, B, Qs

def in_monomial_part(mono, idx, L, R, s):
    y, z = bit(idx["y"]), bit(idx["z"])
    Z = 0
    for k in L + R:
        Z |= bit(k)
    if mono & y and mono & Z:
        return True
    if mono & z and mono & Z:
        return True
    for i in range(s):
        pairs = [("p", "a"), ("p", "b"), ("r", "c"), ("r", "d")]
        for g, o in pairs:
            if mono & bit(idx[(g, i)]) and mono & bit(idx[(o, i)]):
                return True
        if mono & y and mono & bit(idx[("rr", i)]):
            return True
        if mono & z and mono & bit(idx[("pp", i)]):
            return True
    return False

def in_span(vec, basis):
    piv = {}
    for b in basis:
        x = b
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                break
    x = vec
    while x:
        h = x.bit_length() - 1
        if h not in piv:
            return False
        x ^= piv[h]
    return True

def T5(F, forms, idx, L, R, n, formulas=None, nvars=3, negative=True, label="all 1-clause formulas"):
    lits = [(v, ng) for v in range(3) for ng in (False, True)]
    tested = 0
    negs = 0
    t0 = time.time()
    if formulas is None:
        formulas = [[cl] for cl in itertools.combinations_with_replacement(lits, 3)]
    for clauses in formulas:
        s, mats, npar, C0, Dbasis, P, Rf, A, B, Qs = build(F, clauses, nvars, forms, idx, L, R, n)
        y, z = bit(idx["y"]), bit(idx["z"])
        # satisfying points of A with all ranks <= 1
        pts = []
        for p in range(1 << npar):
            es = [[(bin(lm & p).count("1") + c0) & 1 for (lm, c0) in M] for M in mats]
            if all(rank_le1(e) for e in es):
                pts.append(es)
        sat = any(all(any(((x >> v) & 1) ^ ng for (v, ng) in cl) for cl in clauses) for x in range(1 << nvars))
        assert bool(pts) == sat
        for es in pts:
            Fs, Gs = [], []
            for i, e in enumerate(es):
                # rank<=1 matrix e = v u^T, rows (a,b), cols (c,d)
                rows = [(e[0], e[1]), (e[2], e[3])]
                nz = [r for r in rows if any(r)]
                if nz:
                    urow = nz[0]
                    vcol = [1 if r == urow else 0 for r in rows]
                else:
                    urow, vcol = (0, 0), [0, 0]
                u = {bit(idx[(x, i)]) for x, cft in zip("cd", urow) if cft}
                v = {bit(idx[(x, i)]) for x, cft in zip("ab", vcol) if cft}
                assert mul(v, u) == {m for m in [bit(idx[("a", i)]) | bit(idx[("c", i)]), bit(idx[("a", i)]) | bit(idx[("d", i)]), bit(idx[("b", i)]) | bit(idx[("c", i)]), bit(idx[("b", i)]) | bit(idx[("d", i)])] if e[[bit(idx[("a", i)]) | bit(idx[("c", i)]), bit(idx[("a", i)]) | bit(idx[("d", i)]), bit(idx[("b", i)]) | bit(idx[("c", i)]), bit(idx[("b", i)]) | bit(idx[("d", i)])].index(m)]}
                Fs.append(add(P[i], A[i], mul({y}, u)))
                Gs.append(add(Rf[i], B[i], mul({z}, v)))
            Delta = add(Qs, *[mul(Fs[i], Gs[i]) for i in range(s)])
            if negative and tested % 7 == 0:
                # negative control: a forbidden output term (y a_0 in F_0) must break membership
                Fbad = add(Fs[0], {y | bit(idx[("a", 0)])})
                Dbad = add(Delta, mul(Fs[0], Gs[0]), mul(Fbad, Gs[0]))
                rb = {mm for mm in Dbad if not in_monomial_part(mm, idx, L, R, s)}
                assert any(not (mm & y and mm & z) for mm in rb)
                negs += 1
            rem = {mm for mm in Delta if not in_monomial_part(mm, idx, L, R, s)}
            # remainder must be yz * q with q an output quadratic in D
            q = set()
            for mm in rem:
                assert mm & y and mm & z, "remainder monomial without yz"
                q ^= {mm ^ y ^ z}
            # encode q and D basis as bit vectors over output-quadratic monomials
            allm = sorted(set().union(*Dbasis, q) if Dbasis else q)
            pos = {m: k for k, m in enumerate(allm)}
            enc = lambda S: sum(1 << pos[m] for m in S)
            assert in_span(enc(q), [enc(b) for b in Dbasis])
            # also: Delta is not identically zero mod the monomial part only when q != 0
            tested += 1
    print(f"T5 ok: forward certificate verified for {tested} satisfying points over {label} "
          f"(full construction, dim X = {n}, {negs} negative controls rejected, {time.time()-t0:.1f}s)")

# ---------------- T6: coefficients of step 4 ----------------
def T6(idx, L, R, n):
    s = 2
    y, z = bit(idx["y"]), bit(idx["z"])
    local = [idx[(nm, i)] for i in range(s) for nm in ["a", "b", "c", "d", "p", "q", "pp", "qq", "r", "s", "rr", "ss"]]
    outputs = [idx[(nm, i)] for i in range(s) for nm in "abcd"]
    A = [{bit(idx[("p", i)]) | bit(idx[("q", i)]), bit(idx[("pp", i)]) | bit(idx[("qq", i)])} for i in range(s)]
    B = [{bit(idx[("r", i)]) | bit(idx[("s", i)]), bit(idx[("rr", i)]) | bit(idx[("ss", i)])} for i in range(s)]
    for trial in range(200):
        rl = lambda: {bit(k) for k in local if random.random() < 0.5}
        u, up, v, vp = [[rl() for _ in range(s)] for _ in range(4)]
        al = [random.randrange(2) for _ in range(s)]
        be = [random.randrange(2) for _ in range(s)]
        C0 = {bit(random.choice(outputs)) | bit(random.choice(outputs))} - {0}
        C0 = {m for m in C0 if bin(m).count("1") == 2}
        Fs = [add(A[i], mul({y}, u[i]), mul({z}, up[i]), {y | z} if al[i] else set()) for i in range(s)]
        Gs = [add(B[i], mul({y}, v[i]), mul({z}, vp[i]), {y | z} if be[i] else set()) for i in range(s)]
        Delta = add(*[mul(A[i], B[i]) for i in range(s)], mul({y | z}, C0), *[mul(Fs[i], Gs[i]) for i in range(s)])
        for i in range(s):
            for xo in outputs:
                x = bit(xo)
                chk = [
                    (y | bit(idx[("pp", i)]) | bit(idx[("qq", i)]) | x, x in v[i]),
                    (y | bit(idx[("r", i)]) | bit(idx[("s", i)]) | x, x in u[i]),
                    (z | bit(idx[("rr", i)]) | bit(idx[("ss", i)]) | x, x in up[i]),
                    (z | bit(idx[("p", i)]) | bit(idx[("q", i)]) | x, x in vp[i]),
                ]
                for mono, expect in chk:
                    assert (mono in Delta) == expect
    print("T6 ok: the four table coefficients of step 4 equal the claimed coordinates (200 random trials)")

if __name__ == "__main__":
    t = time.time()
    F = T1()
    idx, L, R, n, forms = T2(F)
    T3()
    T4()
    T5(F, forms, idx, L, R, n)
    T6(idx, L, R, n)
    # T7: two clauses sharing variables (s = 4, l = 32, dim X = 114): tests the
    # cross-block affine equalities of D
    F32 = Tower(5)
    s4, l32 = 4, 32
    idx4, L4, R4, n4 = layout(s4, l32)
    forms4 = anchor_forms(F32, l32, L4, R4, [1 << j for j in range(2 * s4)])
    for c in random.sample(range(1, 1 << (2 * s4)), 12):
        assert rank_bivector(add(*[forms4[j] for j in range(2 * s4) if c >> j & 1]), n4) == 2 * l32
    fml = [[[(0, False), (1, True), (2, False)], [(0, True), (1, False), (3, False)]],
           [[(0, False), (0, False), (1, False)], [(0, True), (0, True), (1, True)]]]
    T5(F32, forms4, idx4, L4, R4, n4, formulas=fml, nvars=4, label="two 2-clause formulas with shared variables")
    print(f"all tests passed in {time.time()-t:.1f}s")
