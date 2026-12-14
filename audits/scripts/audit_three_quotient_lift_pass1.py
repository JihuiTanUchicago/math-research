#!/usr/bin/env python3
"""Audit script (run 232) for
proofs/HARDNESS_MAGNIFICATION_THREE_QUOTIENT_GENERIC_LIFT_RECONSTRUCTION_CHATGPT.md
(ChatGPT round 66).  Python 3 standard library only.

Exterior algebra over F2 = squarefree commutative algebra.  A form is a set of
bitmask monomials; a vector of V = F2^n is an int (bit a = coordinate a); an
element of Lambda^2 V in 'pair' encoding is an int with bit a*n+b (a<b).

T1  Lemma A, Lemma B (containments) on random rank <= r inputs, small n.
T2  Lemma C on random subspaces; the two-space counterexample.
T3  Section 4: injectivity of Phi (r = 2, 4, 6); reference point r = 2 (n = 76)
    and r = 4 (n = 248): monomial count, local ranks, mu injective on Lambda^2 U.
T4  Theorem D with ONE FIXED CHART (all pivots chosen at Q0, never changed):
    r = 2, n = 76, stages 1 to 4 executed; planted lifts recovered; adaptive
    pivots used only as a comparison when the fixed chart fails.
    The same for r = 4, n = 248 (e = 30628), which the note did not test.
T5  Corollary E on quartics that are not known to be images (Q0 + one monomial).
Usage: python3 audit_three_quotient_lift_pass1.py [seed]
"""
import sys, random, itertools, time

def bits(v):
    while v:
        l = v & -v
        yield l.bit_length() - 1
        v ^= l

def mul(A, B):
    R = set()
    for m in A:
        for k in B:
            if not m & k:
                R ^= {m | k}
    return R

def xor_into(R, S):
    R ^= S

def echelon(vecs, allowed=None, greedy=True):
    """Fully reduced echelon basis {pivot: vec}; pivots restricted to `allowed`.
    greedy: skip vectors without admissible pivot; else return None."""
    basis, sel = {}, []
    for idx, v in enumerate(vecs):
        for p, b in basis.items():
            if v >> p & 1:
                v ^= b
        cand = v if allowed is None else v & allowed
        if cand == 0:
            if greedy:
                continue
            return None
        p = (cand & -cand).bit_length() - 1
        for q in basis:
            if basis[q] >> p & 1:
                basis[q] ^= v
        basis[p] = v
        sel.append(idx)
    return basis, sel

def rank(vecs):
    piv = {}
    for v in vecs:
        while v:
            p = v.bit_length() - 1
            if p in piv:
                v ^= piv[p]
            else:
                piv[p] = v
                break
    return len(piv)

def reduce_by(basis, v):
    for p, b in basis.items():
        if v >> p & 1:
            v ^= b
    return v

def kernel(cols, order):
    piv, kern, indep = {}, [], []
    for j in order:
        v, t = cols[j], 1 << j
        while v:
            p = v.bit_length() - 1
            if p in piv:
                bv, bt = piv[p]
                v ^= bv
                t ^= bt
            else:
                piv[p] = (v, t)
                indep.append(j)
                break
        else:
            kern.append(t)
    return kern, indep, sorted(piv)

class Ctx:
    def __init__(self, n):
        self.n = n
        self.pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        self.pidx = {ab: i for i, ab in enumerate(self.pairs)}

    def wedge(self, u, v):
        n, res = self.n, 0
        for a in bits(u):
            for b in bits(v):
                if a != b:
                    res ^= 1 << (min(a, b) * n + max(a, b))
        return res

def form_to_pairvec(n, A):
    res = 0
    for m in A:
        a, b = list(bits(m))
        res ^= 1 << (a * n + b)
    return res

def wedgeE(A, B):
    R = set()
    for m in A:
        for k in B:
            if m != k:
                R ^= {frozenset((m, k))}
    return R

def paired(factors):
    Q = set()
    for i in range(0, len(factors), 2):
        Q ^= mul(factors[i], factors[i + 1])
    return Q

def planted_T(factors):
    T = set()
    for i in range(0, len(factors), 2):
        T ^= wedgeE(factors[i], factors[i + 1])
    return T

# ---------------------------------------------------------------- stages
def q31_columns(Q, Xm):
    cols = {}
    for m in Q:
        x = m & Xm
        if bin(x).count("1") == 3:
            cols[x] = cols.get(x, 0) ^ (m ^ x)
    return cols

def projector(n, Xm, Wb):
    """images of the basis vectors under V -> V/(X+W), written in the
    coordinates outside X and outside the pivots of the reduced basis Wb."""
    pr = []
    for a in range(n):
        if Xm >> a & 1:
            pr.append(0)
        elif a in Wb:
            pr.append(Wb[a] ^ (1 << a))
        else:
            pr.append(1 << a)
    return pr

def d_columns(ctx, Q, Xm, pr):
    cols = {}
    for m in Q:
        x = m & Xm
        if bin(x).count("1") == 2:
            y1, y2 = list(bits(m ^ x))
            cols[x] = cols.get(x, 0) ^ ctx.wedge(pr[y1], pr[y2])
    return cols

def reconstruct(ctx, Q, Xmasks, r, p, chart=None):
    """Returns (status, data).  chart=None: choose pivots here and return them
    (adaptive / reference mode).  chart given: use exactly those pivots."""
    n = ctx.n
    rec = {"s1": [], "s2": []}
    blocks = []
    for l, Xm in enumerate(Xmasks):
        cols = q31_columns(Q, Xm)
        if chart is None:
            keys = sorted(cols)
            out = echelon([cols[k] for k in keys])
            Wb, sel = out
            if len(Wb) != r * p:
                return "stage1 rank %d != %d (split %d)" % (len(Wb), r * p, l), None
            rec["s1"].append(([keys[i] for i in sel], sum(1 << q for q in Wb)))
        else:
            keys, rows = chart["s1"][l]
            out = echelon([cols.get(k, 0) for k in keys], allowed=rows, greedy=False)
            if out is None:
                return "stage1 fixed minor zero (split %d)" % l, None
            Wb = out[0]
        extra = any(reduce_by(Wb, v) for v in cols.values())
        pr = projector(n, Xm, Wb)
        dc = d_columns(ctx, Q, Xm, pr)
        if chart is None:
            keys = sorted(dc)
            Rb, sel = echelon([dc[k] for k in keys])
            if len(Rb) != r:
                return "stage2 rank %d != %d (split %d)" % (len(Rb), r, l), None
            rec["s2"].append(([keys[i] for i in sel], sum(1 << q for q in Rb)))
        else:
            keys, rows = chart["s2"][l]
            out = echelon([dc.get(k, 0) for k in keys], allowed=rows, greedy=False)
            if out is None:
                return "stage2 fixed minor zero (split %d)" % l, None
            Rb = out[0]
        extra = extra or any(reduce_by(Rb, v) for v in dc.values())
        blocks.append((pr, Rb, extra))
    # stage 3: stacked matrix on E
    sh = n * n
    cols = []
    for (a, b) in ctx.pairs:
        v = 0
        for l, (pr, Rb, _) in enumerate(blocks):
            v |= reduce_by(Rb, ctx.wedge(pr[a], pr[b])) << (l * sh)
        cols.append(v)
    e = len(cols)
    if chart is None:
        kern, indep, prow = kernel(cols, range(e))
        if len(kern) != r:
            return "stage3 nullity %d != %d" % (len(kern), r), None
        rowmask = sum(1 << q for q in prow)
        C = indep
        rec["s3"] = (rowmask, C)
    else:
        rowmask, C = chart["s3"]
    Cs = set(C)
    F = [j for j in range(e) if j not in Cs]
    kern, indep, _ = kernel([v & rowmask for v in cols], list(C) + F)
    if len(indep) != len(C) or len(kern) != r:
        return "stage3 fixed minor zero", None
    full_kernel = all(not _apply(cols, t) for t in kern)
    N = []
    for t in kern:
        N.append({(1 << ctx.pairs[j][0]) | (1 << ctx.pairs[j][1]) for j in bits(t)})
    # stage 4
    prods = [(i, j, mul(N[i], N[j])) for i in range(r) for j in range(i + 1, r)]
    if chart is None:
        pm, work = [], []
        for (_, _, P) in prods:
            s = set(P)
            for q, bs in work:
                if q in s:
                    s ^= bs
            if not s:
                return "stage4 products dependent", None
            q = min(s)
            pm.append(q)
            work.append((q, s))
        rec["s4"] = pm
    else:
        pm = chart["s4"]
    k = len(prods)
    # solve sum_c c_k [pm_j in P_k] = [pm_j in Q]
    rows = []
    for j, q in enumerate(pm):
        v = 0
        for c, (_, _, P) in enumerate(prods):
            if q in P:
                v |= 1 << c
        rows.append(v | ((1 if q in Q else 0) << k))
    sol = _solve(rows, k)
    if sol is None:
        return "stage4 fixed minor zero", None
    T, muT = set(), set()
    for c, (i, j, P) in enumerate(prods):
        if sol >> c & 1:
            T ^= wedgeE(N[i], N[j])
            muT ^= P
    data = {"N": N, "T": T, "ok": muT == Q, "kernel_is_full": full_kernel,
            "extra_columns": any(b[2] for b in blocks), "chart": rec}
    return "chart", data

def _apply(cols, t):
    v = 0
    for j in bits(t):
        v ^= cols[j]
    return v

def _solve(rows, k):
    rows = list(rows)
    sol_rows = []
    for c in range(k):
        piv = next((i for i, v in enumerate(rows) if v >> c & 1), None)
        if piv is None:
            return None
        pv = rows.pop(piv)
        rows = [v ^ pv if v >> c & 1 else v for v in rows]
        sol_rows = [v ^ pv if v >> c & 1 else v for v in sol_rows]
        sol_rows.append(pv)
    sol = 0
    for c, v in enumerate(sol_rows):
        if v >> k & 1:
            sol |= 1 << c
    return sol

# ---------------------------------------------------------------- reference point
def reference(r):
    p = 4 * r
    n = 3 * p + 3 * r * p + 2 * r
    X = [list(range(l * p, (l + 1) * p)) for l in range(3)]
    base = 3 * p
    W = [[[base + l * r * p + i * p + j for j in range(p)] for i in range(r)] for l in range(3)]
    H = [(base + 3 * r * p + 2 * i, base + 3 * r * p + 2 * i + 1) for i in range(r)]
    factors = []
    for i in range(r):
        A = set()
        for l in range(3):
            x = X[l][4 * i:4 * i + 4]
            A ^= {(1 << x[0]) | (1 << x[1]), (1 << x[2]) | (1 << x[3])}
            for j in range(p):
                A ^= {(1 << X[l][j]) | (1 << W[l][i][j])}
        A ^= {(1 << H[i][0]) | (1 << H[i][1])}
        factors.append(A)
    Xmasks = [sum(1 << a for a in X[l]) for l in range(3)]
    return n, p, factors, Xmasks

def same_span(n, N, factors):
    a = [form_to_pairvec(n, A) for A in factors]
    b = [form_to_pairvec(n, A) for A in N]
    return rank(a) == len(factors) == rank(b) == rank(a + b)

# ---------------------------------------------------------------- tests
def T1(rng):
    cnt = full = 0
    for trial in range(300):
        n = rng.choice([11, 12, 13, 14])
        p = rng.choice([3, 4])
        r = rng.choice([2, 4])
        rr = rng.choice([r, r, r - 2])            # also lower rank, zero padded
        ctx = Ctx(n)
        Xm = (1 << p) - 1
        dens = rng.choice([0.15, 0.3, 0.5])
        factors = []
        for i in range(r):
            A = set()
            if i < rr:
                for (a, b) in ctx.pairs:
                    if rng.random() < dens:
                        A.add((1 << a) | (1 << b))
            factors.append(A)
        Q = paired(factors)
        # true mixed support W of U
        ys = []
        for A in factors:
            for m in A:
                if bin(m & Xm).count("1") == 1:
                    pass
        mixed = {}
        for i, A in enumerate(factors):
            for m in A:
                x = m & Xm
                if bin(x).count("1") == 1:
                    mixed[(i, x)] = mixed.get((i, x), 0) ^ (m ^ x)
        Wb, _ = echelon(list(mixed.values()))
        cols = q31_columns(Q, Xm)
        assert all(reduce_by(Wb, v) == 0 for v in cols.values()), "Lemma A containment"
        if rank(list(cols.values())) == len(Wb):
            full += 1
        pr = projector(n, Xm, Wb)
        dc = d_columns(ctx, Q, Xm, pr)
        # pi_2(U)
        pu = []
        for A in factors:
            v = 0
            for m in A:
                a, b = list(bits(m))
                v ^= ctx.wedge(pr[a], pr[b])
            pu.append(v)
        Ub, _ = echelon(pu)
        assert all(reduce_by(Ub, v) == 0 for v in dc.values()), "Lemma B containment"
        cnt += 1
    print("T1 Lemma A and Lemma B containments: %d random inputs (n = 11..14, p = 3, 4, r = 2, 4, "
          "including zero-padded lower rank), 0 failures; Q31 rank equal to dim W in %d" % (cnt, full))

def subspace_intersection(dim, spans):
    """dimension and basis of the intersection of subspaces of F2^dim given by
    spanning lists (via orthogonal complements)."""
    def perp(vs):
        # kernel of the matrix whose rows are vs: columns = coordinates
        cols = [0] * dim
        for i, v in enumerate(vs):
            for c in bits(v):
                cols[c] |= 1 << i
        kern, _, _ = kernel(cols, range(dim))
        return kern
    allp = []
    for vs in spans:
        allp += perp(vs)
    return perp(allp)

def T2(rng):
    ok = two = 0
    for trial in range(200):
        n = rng.choice([7, 8, 9])
        ctx = Ctx(n)
        e = len(ctx.pairs)
        # random basis of V, blocks Z1, Z2, Z3 with direct sum
        while True:
            g = [rng.getrandbits(n) for _ in range(n)]
            if rank(g) == n:
                break
        d = [rng.choice([1, 2]) for _ in range(3)]
        if sum(d) > n - 3:
            d = [1, 1, 1]
        Zs, pos = [], 0
        for k in d:
            Zs.append(g[pos:pos + k]); pos += k
        rest = g[pos:]
        r = rng.choice([2, 3])
        # U: random r-dim subspace on which the quotient by Z1+Z2+Z3 is injective:
        # take independent elements of Lambda^2(rest) plus arbitrary kernel parts.
        l2rest = [ctx.wedge(u, v) for u, v in itertools.combinations(rest, 2)]
        if len(l2rest) < r:
            continue
        def pv(x):   # pair encoding -> compact e-bit vector
            return sum(1 << ctx.pidx[(q // n, q % n)] for q in bits(x))
        zw = lambda Z: [ctx.wedge(z, v) for z in Z for v in g]
        allker = [w for Z in Zs for w in zw(Z)]
        U = []
        for q in rng.sample(l2rest, r):
            u = q
            for w in allker:
                if rng.random() < 0.3:
                    u ^= w
            U.append(u)
        spans = [[pv(x) for x in U + zw(Z)] for Z in Zs]
        inter = subspace_intersection(e, spans)
        assert rank(inter) == r and rank(inter + [pv(x) for x in U]) == r, "Lemma C"
        ok += 1
        inter2 = subspace_intersection(e, spans[:2])
        expect = r + d[0] * d[1]
        assert rank(inter2) == expect, "two spaces"
        two += 1
    print("T2 Lemma C: %d random configurations (n = 7..9, dim Z_i in {1,2}, dim U = 2, 3), "
          "triple intersection = U in all; with two spaces only the intersection has dimension "
          "dim U + dim Z_1 dim Z_2 in all %d (Z_1 ^ Z_2 survives)" % (ok, two))

def T3():
    for r in (2, 4, 6):
        p = 4 * r
        a = [(1 << (4 * i)) | (1 << (4 * i + 1)) for i in range(r)]
        vecs = []
        idx = {}
        for i in range(r):
            A = {(1 << (4 * i)) | (1 << (4 * i + 1)), (1 << (4 * i + 2)) | (1 << (4 * i + 3))}
            for j in range(p):
                P = mul(A, {1 << j})
                v = 0
                for m in P:
                    v |= 1 << idx.setdefault(m, len(idx))
                vecs.append(v)
        assert rank(vecs) == r * p
    print("T3a Phi injective at the reference a_i: rank = rp for r = 2, 4, 6 (p = 4r)")
    for r in (2, 4):
        n, p, factors, Xmasks = reference(r)
        assert n == 12 * r * r + 14 * r
        ctx = Ctx(n)
        Q0 = paired(factors)
        loc = []
        for Xm in Xmasks:
            cols = q31_columns(Q0, Xm)
            Wb, _ = echelon(list(cols.values()))
            pr = projector(n, Xm, Wb)
            dc = d_columns(ctx, Q0, Xm, pr)
            loc.append((len(Wb), rank(list(dc.values()))))
        prods = [mul(factors[i], factors[j]) for i in range(r) for j in range(i + 1, r)]
        idx = {}
        pv = [sum(1 << idx.setdefault(m, len(idx)) for m in P) for P in prods]
        assert rank(pv) == r * (r - 1) // 2
        assert all(x == (r * p, r) for x in loc)
        print("T3b reference point r = %d, n = %d: %d monomials per factor, %d quartic monomials; "
              "(mixed rank, quotient rank) per split = %s; mu injective on Lambda^2 U (rank %d)"
              % (r, n, len(factors[0]), len(Q0), loc, len(pv)))

def T4(rng, seed, r=2, plan=((1, 6), (2, 6), (4, 6), (7, 6), (20, 3))):
    n, p, factors, Xmasks = reference(r)
    ctx = Ctx(n)
    e = len(ctx.pairs)
    Q0 = paired(factors)
    t0 = time.time()
    st, d = reconstruct(ctx, Q0, Xmasks, r, p)
    assert st == "chart" and d["ok"] and d["kernel_is_full"] and not d["extra_columns"]
    assert d["T"] == planted_T(factors) and same_span(n, d["N"], factors)
    chart = d["chart"]
    print("T4 reference point (r = %d, n = %d, e = %d): chart fixed (stage 3 minor of size %d); "
          "lift recovered, mu(T) = Q0  [%.1f s]" % (r, n, e, len(chart["s3"][1]), time.time() - t0))
    st, d = reconstruct(ctx, Q0, Xmasks, r, p, chart)
    assert st == "chart" and d["T"] == planted_T(factors)
    stats = {}
    for k, trials in plan:
        inf = ina = rec = 0
        reasons = []
        for _ in range(trials):
            fs = [set(A) for A in factors]
            for A in fs:
                for _ in range(k):
                    a, b = rng.sample(range(n), 2)
                    A ^= {(1 << a) | (1 << b)}
            Q = paired(fs)
            st, d = reconstruct(ctx, Q, Xmasks, r, p, chart)
            if st == "chart":
                inf += 1
                assert d["ok"] and d["kernel_is_full"] and not d["extra_columns"]
                assert d["T"] == planted_T(fs) and same_span(n, d["N"], fs), "fixed chart recovery"
                rec += 1
            else:
                reasons.append(st)
                st2, d2 = reconstruct(ctx, Q, Xmasks, r, p)
                if st2 == "chart":
                    ina += 1
                    assert d2["ok"] and d2["T"] == planted_T(fs) and same_span(n, d2["N"], fs)
                else:
                    reasons[-1] += " / adaptive: " + st2
        print("T4 %2d toggles per factor, %d instances: in the FIXED chart %d (planted lift recovered "
              "in all %d); outside it but recovered with adaptive pivots %d; neither %d"
              % (k, trials, inf, rec, ina, trials - inf - ina))
        for s in sorted(set(reasons)):
            print("      reason: %s (x%d)" % (s, reasons.count(s)))
    return ctx, Q0, Xmasks, chart, factors

def T5(rng, ctx, Q0, Xmasks, chart):
    n = ctx.n
    on = yes = 0
    trials = 12
    for _ in range(trials):
        m = sum(1 << a for a in rng.sample(range(n), 4))
        Q = set(Q0) ^ {m}
        st, d = reconstruct(ctx, Q, Xmasks, 2, 8, chart)
        if st == "chart":
            on += 1
            yes += d["ok"]
    print("T5 Q0 + one random quartic monomial, %d inputs: on the fixed chart %d; of these the "
          "formula output satisfies mu(T) = Q in %d (answer YES with certificate), NO in %d "
          "(NO rests on the proof of Corollary E, not on an independent search)"
          % (trials, on, yes, on - yes))

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 66
    rng = random.Random(seed)
    t = time.time()
    T1(rng)
    T2(rng)
    T3()
    ctx, Q0, Xmasks, chart, factors = T4(rng, seed)
    T5(rng, ctx, Q0, Xmasks, chart)
    T4(rng, seed, r=4, plan=((1, 3), (3, 3), (6, 3), (15, 3)))
    print("ALL PASS (seed %d, %.0f s)" % (seed, time.time() - t))
