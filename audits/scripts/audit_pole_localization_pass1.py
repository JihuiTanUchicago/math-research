#!/usr/bin/env python3
"""Audit pass 1 of proofs/HARDNESS_MAGNIFICATION_POLE_LOCALIZATION_POLYNOMIAL_DEBORDERING_CHATGPT.md
(ChatGPT round 69).  Independent end-to-end execution of Sections 2 and 3 over F2((lambda)):
planted arcs with GENUINE inter-pair cancellation (individual pole products non-integral, sum
integral), presented in a scrambled non-integral basis; the script recovers the saturated support
lattice, the alternating normal form (1), chooses evaluations, performs the integral extraction,
forms (3), (4), D_F, its saturation D_R, D, and checks (2), (5) and the quotient statement.
Exterior algebra over F2((lambda)): dict {bitmask monomial: truncated Laurent series}; a series is
a Python int, bit j <-> exponent j - OFF, truncated at exponent P.  Standard library only.
Usage: python3 audit_pole_localization_pass1.py [instances] [seed]"""
import sys, random
from itertools import combinations
OFF, P = 40, 80
MASK = (1 << (OFF + P)) - 1
ZT = 40      # entries of valuation >= ZT are precision junk and count as zero
CMP = 20     # identities are compared on exponents < CMP
ONE = 1 << OFF
def lam(e): return 1 << (OFF + e)
def mul(a, b):
    r = 0
    while a:
        low = a & -a
        r ^= b * low          # shift
        a ^= low
    return (r >> OFF) & MASK
def val(a):
    a &= (1 << (OFF + ZT)) - 1
    return (a & -a).bit_length() - 1 - OFF if a else None
def inv(a):
    v = val(a); assert v is not None
    u = a >> (OFF + v)        # unit, bit e <-> exponent e
    res, rem = 0, 1
    for e in range(P + OFF):
        if (rem >> e) & 1:
            res |= 1 << e; rem ^= u << e
    # res = u^{-1}; multiply by lambda^{-v}
    s = OFF - v
    return ((res << s) if s >= 0 else (res >> -s)) & MASK
def low(a): return a & ((1 << (OFF + CMP)) - 1)
def clean(d): return {m: c for m, c in d.items() if low(c)}
def add(x, y, c=ONE):
    r = dict(x)
    for m, a in y.items():
        t = r.get(m, 0) ^ mul(c, a)
        if t: r[m] = t
        else: r.pop(m, None)
    return r
def scal(c, x): return {m: mul(c, a) for m, a in x.items() if mul(c, a)}
def prod(x, y):
    r = {}
    for m1, a in x.items():
        for m2, b in y.items():
            if m1 & m2 == 0:
                t = r.get(m1 | m2, 0) ^ mul(a, b)
                if t: r[m1 | m2] = t
                else: r.pop(m1 | m2, None)
    return r
def contr(x, v):
    b = 1 << v
    return {m ^ b: a for m, a in x.items() if m & b}
def minval(x):
    vs = [val(a) for a in x.values() if val(a) is not None]
    return min(vs) if vs else None
def red(x):   # reduction mod lambda of an integral element -> set of monomials
    assert all(low(a) >> OFF << OFF == low(a) for a in x.values()), "not integral"
    return frozenset(m for m, a in x.items() if (a >> OFF) & 1)
def eq(x, y):
    return all(low(x.get(m, 0)) == low(y.get(m, 0)) for m in set(x) | set(y))
def echelon(rows):
    """R-basis of (F-span of rows) cap (integral lattice), reduced echelon on pivot columns."""
    rows = [dict(r) for r in rows]; piv = []; out = []
    while True:
        best = None
        for i, r in enumerate(rows):
            for m, a in r.items():
                v = val(a)
                if v is not None and (best is None or v < best[0]): best = (v, i, m)
        if best is None: break
        _, i, m = best
        r = rows.pop(i); r = scal(inv(r[m]), r)
        rows = [add(q, r, q[m]) if m in q and val(q[m]) is not None else q for q in rows]
        rows = [{k: a for k, a in q.items() if val(a) is not None} for q in rows]
        rows = [q for q in rows if q]
        out = [add(q, r, q[m]) if m in q else q for q in out]
        out.append(r); piv.append(m)
    return out, piv
def f2rank(vecs):
    cols = sorted(set().union(*vecs)) if vecs else []
    idx = {m: i for i, m in enumerate(cols)}
    basis = {}
    for s in vecs:
        x = sum(1 << idx[m] for m in s)
        while x:
            h = x.bit_length() - 1
            if h in basis: x ^= basis[h]
            else: basis[h] = x; break
    return len(basis)
def mat_inv(M):
    r = len(M); A = [row[:] + [ONE if i == j else 0 for j in range(r)] for i, row in enumerate(M)]
    for c in range(r):
        p = next(i for i in range(c, r) if val(A[i][c]) == 0)
        A[c], A[p] = A[p], A[c]
        iv = inv(A[c][c]); A[c] = [mul(iv, a) for a in A[c]]
        for i in range(r):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [a ^ mul(f, b) for a, b in zip(A[i], A[c])]
    return [row[r:] for row in A]

def run(rng, variant, n=16, mutate=0):
    V = list(range(n)); rng.shuffle(V)
    core = V[:6]
    # moving unimodular coordinate change on the core
    x = [{1 << v: ONE} for v in core]
    for _ in range(5):
        i, j = rng.sample(range(6), 2)
        x[i] = add(x[i], x[j], rng.choice([lam(1), ONE ^ lam(1), lam(2), ONE]))
    def rq(k=2):
        q = {}
        for _ in range(k):
            a, b = rng.sample(range(n), 2)
            q[(1 << a) | (1 << b)] = rng.choice([ONE, ONE ^ lam(1), ONE ^ lam(2)])
        return q
    if variant == 0:
        k = rng.choice([1, 2, 3]); ks = [k, k]
        L = [prod(x[0], x[1]), prod(x[2], x[3]), prod(x[0], x[2]), prod(x[1], x[3])]
    else:
        ks = [2, 1]
        L = [prod(x[0], x[1]), add(prod(x[0], x[4]), prod(x[2], x[3]), lam(1)),
             prod(x[0], x[2]), prod(x[1], x[3])]
    W = [add(L[j], rq(), lam(ks[j // 2])) for j in range(4)] + [rq(), rq(), rq(), rq()]
    ds = [-ks[0], -ks[1], 0, 1]
    r = 8
    if f2rank([red(w) for w in W]) < r: return None
    prods = [scal(lam(ds[i]), prod(W[2 * i], W[2 * i + 1])) for i in range(4)]
    nonint = [minval(prods[i]) is not None and minval(prods[i]) < 0 for i in range(2)]
    # scramble: W = H W', C' = H^T C H
    C = [[0] * r for _ in range(r)]
    for i in range(4): C[2 * i][2 * i + 1] = C[2 * i + 1][2 * i] = lam(ds[i])
    Wp = [dict(w) for w in W]
    for _ in range(8):
        i, j = rng.sample(range(r), 2); c = rng.choice([lam(-1), lam(1), ONE ^ lam(-2), ONE, lam(-2)])
        # W'_i += c W'_j  <=>  W_i = W'_i + c W_j ... update C by the inverse congruence
        Wp[i] = add(Wp[i], Wp[j], c)
        # T = sum C_ab W_a^W_b with W_i(old) = W_i(new) + c W_j : column/row j += c * column/row i
        for a in range(r): C[a][j] ^= mul(c, C[a][i])
        for a in range(r): C[j][a] ^= mul(c, C[i][a])
    for i in range(r):
        e = rng.choice([-1, 0, 0, 1]); Wp[i] = scal(lam(e), Wp[i])
        for a in range(r): C[a][i] = mul(lam(-e), C[a][i])
        for a in range(r): C[i][a] = mul(lam(-e), C[i][a])
    assert all(val(C[a][a]) is None for a in range(r))
    def Tev(p):   # contraction of T with the coordinate functional of the pair monomial p
        out = {}
        for a in range(r):
            for b in range(a + 1, r):
                if val(C[a][b]) is None: continue
                ca, cb = Wp[a].get(p, 0), Wp[b].get(p, 0)
                if ca: out = add(out, Wp[b], mul(C[a][b], ca))
                if cb: out = add(out, Wp[a], mul(C[a][b], cb))
        return out
    q = {}
    for a in range(r):
        for b in range(a + 1, r):
            if val(C[a][b]) is not None: q = add(q, prod(Wp[a], Wp[b]), C[a][b])
    q = clean(q)
    qtrue = {}
    for pr in prods: qtrue = add(qtrue, pr)
    assert eq(q, qtrue) and (minval(q) is None or minval(q) >= 0)
    Q = red(q)
    # ---- Section 2: saturated lattice and normal form (1), from (Wp, C) only
    U, piv = echelon(Wp); assert len(U) == r
    Cs = [[0] * r for _ in range(r)]
    for a in range(r):
        ta = Tev(piv[a])
        for b in range(r):
            if a != b: Cs[a][b] = ta.get(piv[b], 0)
    for a in range(r):
        for b in range(r): assert low(Cs[a][b]) == low(Cs[b][a])
    frame = []; dd = []; idx = list(range(r)); U = list(U)
    while idx:
        best = None
        for a in idx:
            for b in idx:
                if a < b and val(Cs[a][b]) is not None:
                    v = val(Cs[a][b])
                    if best is None or v < best[0]: best = (v, a, b)
        v, a, b = best; c12 = Cs[a][b]; ic = inv(c12); rest = [j for j in idx if j not in (a, b)]
        ua, ub = U[a], U[b]
        for j in rest:
            ua = add(ua, U[j], mul(Cs[b][j], ic)); ub = add(ub, U[j], mul(Cs[a][j], ic))
        ua = scal(mul(c12, lam(-v)), ua)          # absorb the unit
        new = {}
        for j in rest:
            for k2 in rest:
                if j != k2:
                    new[(j, k2)] = Cs[j][k2] ^ mul(ic, mul(Cs[b][j], Cs[a][k2]) ^ mul(Cs[b][k2], Cs[a][j]))
        for (j, k2), c in new.items(): Cs[j][k2] = c
        frame += [ua, ub]; dd.append(v); idx = rest
    assert sorted(dd) == sorted(ds), (dd, ds)
    assert all(minval(f) == 0 for f in frame) and f2rank([red(f) for f in frame]) == r
    # the frame reproduces T (as a contraction map), on all pair monomials occurring
    allp = set().union(*[set(w) for w in Wp])
    for p in allp:
        t2 = {}
        for i in range(4):
            A, B = frame[2 * i], frame[2 * i + 1]
            if A.get(p, 0): t2 = add(t2, B, mul(lam(dd[i]), A[p]))
            if B.get(p, 0): t2 = add(t2, A, mul(lam(dd[i]), B[p]))
        assert eq(t2, Tev(p))
    # ---- Section 3: evaluations with unit determinant
    cols = sorted(set().union(*[red(f) for f in frame])); rng.shuffle(cols)
    ev = []
    for c in cols:
        if f2rank([frozenset(m for m in red(f) if m in ev + [c]) for f in frame]) == len(ev) + 1: ev.append(c)
    assert len(ev) == r
    M = [[f.get(p, 0) for p in ev] for f in frame]
    Mi = mat_inv(M)
    if mutate == 2: Mi[0], Mi[1] = Mi[1], Mi[0]    # negative control: wrong extraction
    cov = sorted({v for p in ev for v in range(n) if p >> v & 1}); assert len(cov) <= 2 * r
    gens = [contr(f, v) for f in frame for v in cov]
    DR, dp = echelon(gens); m = len(DR)
    if mutate == 1: DR, dp = DR[:-1], dp[:-1]      # negative control: D too small
    assert m <= min(n, 2 * r * r)
    dpv = [x_.bit_length() - 1 for x_ in dp]
    lin = {}
    for v in range(n):
        lin[v] = {1 << v: ONE}
    for a, row in enumerate(DR):
        lin[dpv[a]] = dict(row)            # e_p = f_p + sum beta e_v (char 2); f_p is labelled by p
    def subst(xel):
        out = {}
        for mm, c in xel.items():
            t = {0: c}
            for v in range(n):
                if mm >> v & 1: t = prod(t, lin[v])
            out = add(out, t)
        return clean(out)
    dmask = sum(1 << v for v in dpv)
    def inDR(xel):
        s = subst(xel)
        return all(mm & ~dmask == 0 for mm in s) and (minval(s) is None or minval(s) >= 0)
    def ii(p):   # double contraction of q by the pair p
        vs = [v for v in range(n) if p >> v & 1]
        return contr(contr(q, vs[0]), vs[1])
    Ls, Ms = {}, {}
    for i in range(4):
        if dd[i] >= 0: continue
        for side in (0, 1):
            kt = 2 * i + side; ko = 2 * i + 1 - side
            c = [Mi[j][ko] for j in range(r)]       # sum_j M[k][j] c_j = delta(k, ko)
            ex = {}; Mq = {}; Rr = {}
            for j in range(r):
                tv = Tev(ev[j]); ex = add(ex, tv, c[j]); Mq = add(Mq, ii(ev[j]), c[j])
                # identity (3): T(ev) = i_y i_x q + R, R in Lambda^2 D_F
                xx, yy = [v for v in range(n) if ev[j] >> v & 1]
                Rxy = {}
                for i2 in range(4):
                    A, B = frame[2 * i2], frame[2 * i2 + 1]
                    Rxy = add(Rxy, add(prod(contr(A, xx), contr(B, yy)), prod(contr(A, yy), contr(B, xx))), lam(dd[i2]))
                assert eq(tv, add(ii(ev[j]), Rxy))
            assert eq(ex, scal(lam(dd[i]), frame[kt]))                   # integral extraction
            assert minval(Mq) is None or minval(Mq) >= 0
            Lq = clean(add(frame[kt], Mq, lam(-dd[i])))                  # (4)
            assert inDR(Lq) and red(Lq) == red(frame[kt])
            Ls[kt], Ms[kt] = Lq, clean(Mq)
    # (5) and S_D
    S = dict(q); Qreg = frozenset(); cross = frozenset(); h = 0
    for i in range(4):
        A, B = frame[2 * i], frame[2 * i + 1]
        if dd[i] >= 0:
            S = add(S, prod(A, B), lam(dd[i]))
            if dd[i] == 0: Qreg ^= red(clean(prod(A, B)))
        else:
            h += 1; k = -dd[i]
            La, Lb, Ma, Mb = Ls[2 * i], Ls[2 * i + 1], Ms[2 * i], Ms[2 * i + 1]
            S = add(S, prod(La, Mb)); S = add(S, prod(Lb, Ma)); S = add(S, prod(Ma, Mb), lam(k))
            cross ^= red(clean(prod(La, Mb))) ^ red(clean(prod(Lb, Ma)))
    S = clean(S); assert inDR(S)
    QD = red(S)
    assert Q == Qreg ^ cross ^ QD                                       # (2)
    # D = reduction of D_R; quotient statement: Q and Q_reg agree modulo the ideal of D
    Dbar = [red(row) for row in DR]
    def modD(Z):   # image in Lambda(V/D): substitute e_p -> sum of the non-pivot part
        out = {}
        linb = {v: {1 << v: ONE} for v in range(n)}
        for a, row in enumerate(Dbar):
            linb[dpv[a]] = {mm: ONE for mm in row if mm != 1 << dpv[a]}
        for mm in Z:
            t = {0: ONE}
            for v in range(n):
                if mm >> v & 1: t = prod(t, linb[v])
            out = add(out, t)
        return frozenset(out)
    assert modD(Q) == modD(Qreg) and not modD(QD) and not modD(cross)
    return dict(n=n, r=r, h=h, dimD=m, cov=len(cov), nonintegral_products=nonint, QD=len(QD),
                Q=len(Q), d=sorted(dd), QmodD=len(modD(Q)))

def bound_check():
    from math import comb
    for t in range(0, 40):
        for n in list(range(0, 60)) + [10 ** 6]:
            assert 2 * t + comb(min(n, 8 * t * t), 2) // 2 <= 16 * t ** 4 - 2 * t * t + 2 * t
        assert 2 * t + comb(8 * t * t, 2) // 2 == 16 * t ** 4 - 2 * t * t + 2 * t
    # every quartic on D (dim m) is a sum of <= floor(C(m,2)/2) products: m = 4 exhaustive is trivial
    # (one monomial); m = 5: every quartic is e-contraction dual to a vector, hence one product
    return True

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 69)
    done = 0; stats = []
    while done < N:
        res = run(rng, done % 2, n=16 if done % 4 < 2 else 28)
        if res is None: continue
        done += 1; stats.append(res)
    print("instances passed:", done)
    print("all with both individual pole products non-integral:", all(all(s["nonintegral_products"]) for s in stats))
    print("dim D range:", min(s["dimD"] for s in stats), max(s["dimD"] for s in stats), "; n in {16, 28}; bound 2r^2 =", 2 * 64)
    print("instances with Q_D != 0:", sum(1 for s in stats if s["QD"]))
    print("instances with dim D < n:", sum(1 for s in stats if s["dimD"] < s["n"]))
    print("exponent multisets seen:", sorted({tuple(s["d"]) for s in stats}))
    print("monomials of Q mod D (min, max):", min(s["QmodD"] for s in stats), max(s["QmodD"] for s in stats))
    print("monomials of Q mod D, n = 28 only (min, max):", min(s["QmodD"] for s in stats if s["n"] == 28),
          max(s["QmodD"] for s in stats if s["n"] == 28))
    print("dim D for n = 28 (min, max):", min(s["dimD"] for s in stats if s["n"] == 28), max(s["dimD"] for s in stats if s["n"] == 28))
    caught = [0, 0]
    for mode in (1, 2):
        for trial in range(10):
            try:
                if run(random.Random(1000 + trial), trial % 2, n=28, mutate=mode) is None: caught[mode - 1] += 0
            except AssertionError:
                caught[mode - 1] += 1
    print("negative controls caught (D minus one vector; wrong extraction), out of 10 attempts each:", caught)
    print("bound (6):", bound_check())
