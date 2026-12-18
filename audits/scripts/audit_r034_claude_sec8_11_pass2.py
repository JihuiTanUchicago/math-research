#!/usr/bin/env python3
"""Audit pass 2 of proofs/R034_GENERALIZATION_CLAUDE_01.md, sections 9 to 11.
Written from the text; own implementation (bitmask monomials, elements = sets).
Variables: y_i -> bit i, z_i -> bit p+i, w_i -> bit 2p+i, x_a -> bit 3p+a.
 1. Section 11 (R041): EXHAUSTIVE over all hubs gamma and all sets V, T of spoke
    parameters at small p: the identity holds iff the 2+3m rows are pairwise
    distinct (hypothesis is sufficient; when it fails the identity fails).
 2. Section 10: full expansion, and the x-degree-two remainder is checked to be
    of the form sum x_a x_a' N with N invariant in Lambda^2 W.
 3. Section 9: the enumeration claim "solutions exactly for c = e = -3b/2" for
    the shape P1 = y0 w0, P1' = y0 z_g, P2 = y_b w0 + z_c w_e, P2' = z_c w0,
    by the criterion (linear algebra on orbit classes), full ranges of g,b,c,e.
"""
import sys, itertools
from fractions import Fraction

class Code:
    def __init__(s, p, lam):
        s.p, s.lam = p, lam % p
    def y(s, i): return 1 << (i % s.p)
    def z(s, i): return 1 << (s.p + i % s.p)
    def w(s, i): return 1 << (2*s.p + i % s.p)
    def x(s, a): return 1 << (3*s.p + a % s.p)
    def inv(s, a): return pow(a % s.p, s.p - 2, s.p)
    def g(s, m, j=1):
        p = s.p; out = m >> (3*p) << (3*p)
        for grp, sh in ((0, 1), (1, 1), (2, s.lam)):
            for i in range(p):
                if m >> (grp*p + i) & 1:
                    out |= 1 << (grp*p + (i + j*sh) % p)
        return out
    def xdeg(s, m): return bin(m >> (3*s.p)).count('1')
    def row(s, a):
        return {s.x(a) | s.y(b) | s.z(a + b) | s.w(a + s.lam*b) for b in range(s.p)}

def mul(A, B):
    out = set()
    for a in A:
        for b in B:
            if a & b == 0: out ^= {a | b}
    return out
def el(*monos):
    out = set()
    for m in monos: out ^= {m}
    return out
def orbit_sum(C, prods):
    base = set()
    for A, B in prods: base ^= mul(A, B)
    tot = set()
    for j in range(C.p): tot ^= {C.g(m, j) for m in base}   # g is a bijection on monomials
    return tot
def check(C, prods, rows):
    """rows: list (multiset). Returns (ok, deg2part)."""
    tot = orbit_sum(C, prods)
    target = set()
    for a in rows: target ^= C.row(a)
    low = {m for m in tot if C.xdeg(m) <= 1}
    hi = tot - low
    ok = (low == target) and all(C.xdeg(m) == 2 for m in hi)
    return ok, hi

def gadget10(C, gam):
    p, lam = C.p, C.lam; il = C.inv(lam)
    c = lam - 1; beta = -(lam + 1)*il; c1 = (lam*lam - 1)*il; c2 = (lam - 1)**2*il
    x, y, z, w = C.x, C.y, C.z, C.w
    A1 = el(x(0)|z(0), x(c)|y(beta), y(0)|z(gam)); B1 = el(x(gam)|w(gam), y(0)|w(0))
    A2 = el(x(c)|y(0), x(lam+1)|z(c1), z(c)|w(0))
    B2 = el(x(lam)|y(-1), x(lam+1)|z(c2), y(beta)|w(0), z(c)|w(c))
    return [(A1, B1), (A2, B2)], [0, gam, lam-1, lam, lam+1]

def hub_spokes(C, gam, V, T):
    p, lam = C.p, C.lam; il = C.inv(lam)
    x, y, z, w = C.x, C.y, C.z, C.w
    A0 = el(x(0)|z(0), y(0)|z(gam)); B0 = el(x(gam)|w(gam), y(0)|w(0))
    prods = []; rows = [0, gam]
    for v in V:
        A = el(x(-lam*v)|w(0), x(lam*v)|w(lam*v), y(0)|z((1-lam)*v))
        B = el(x((1-lam)*v)|w((1-lam)*v), y(0)|z(lam*v), y(v)|z((1-lam)*v))
        A0 = A0 ^ el(x(-lam*v)|z(lam*v), x(lam*v)|z(-lam*v))
        prods.append((A, B)); rows += [lam*v % p, (1-lam)*v % p, -lam*v % p]
    c = lam - 1; beta = -(lam + 1)*il; c1 = (lam*lam - 1)*il; c2 = (lam - 1)**2*il
    for t in T:
        A = el(x(c*t)|y(0), x((lam+1)*t)|z(c1*t), z(c*t)|w(0))
        B = el(x(lam*t)|y(-t), x((lam+1)*t)|z(c2*t), y(beta*t)|w(0), z(c*t)|w(c*t))
        A0 = A0 ^ el(x(c*t)|y(beta*t))
        prods.append((A, B)); rows += [(lam-1)*t % p, lam*t % p, (lam+1)*t % p]
    return [(A0, B0)] + prods, rows

def invariant_remainder(C, hi):
    """hi: x-degree-two part. For each pair x_a x_a', the W-part must be g-invariant."""
    p = C.p; byx = {}
    for m in hi:
        byx.setdefault(m >> (3*p), set()).add(m & ((1 << (3*p)) - 1))
    return all({C.g(m) for m in N} == N for N in byx.values()), len(byx)

# ---- 1. R041 exhaustive
print("1. R041, exhaustive over gamma and all subsets V, T of nonzero parameters")
for (lam, p, maxm) in ((2, 5, 8), (3, 5, 8), (2, 7, 12), (3, 7, 12), (4, 7, 12), (5, 7, 12), (3, 11, 3), (2, 11, 3), (4, 11, 3), (4, 13, 2)):
    if (lam*(lam*lam-1)) % p == 0: print("   skip", lam, p); continue
    C = Code(p, lam); nz = list(range(1, p))
    hyp_ok = hyp_ok_pass = hyp_bad = hyp_bad_pass = 0; best = 0
    for gam in range(p):
        for nv in range(0, maxm+1):
            for V in itertools.combinations(nz, nv):
                for nt in range(0, maxm+1-nv):
                    for T in itertools.combinations(nz, nt):
                        prods, rows = hub_spokes(C, gam, V, T)
                        distinct = len(set(rows)) == len(rows)
                        ok, hi = check(C, prods, rows if distinct else sorted(set(rows)))
                        if distinct:
                            hyp_ok += 1; hyp_ok_pass += ok; best = max(best, len(rows))
                            if not ok: print("   FAILURE under the hypothesis", lam, p, gam, V, T)
                        else:
                            hyp_bad += 1; hyp_bad_pass += ok
    print("   lambda %d p %2d (at most %2d spokes): rows distinct: %6d configurations, identity holds in %6d; rows not distinct: %7d, identity (with R as a set) holds in %d; most rows covered %d"
          % (lam, p, maxm, hyp_ok, hyp_ok_pass, hyp_bad, hyp_bad_pass, best))

# ---- 2. section 10, full expansion and invariance of the remainder
print("2. section 10: full expansion, remainder of x-degree two with invariant coefficients")
cnt = fail = 0; npairs = set()
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
    for lam in range(2, 12):
        if (lam*(lam*lam-1)) % p == 0: continue
        C = Code(p, lam)
        for gam in range(p):
            if gam in (0, (lam-1) % p, lam % p, (lam+1) % p): continue
            if p > 23 and gam not in (1, 4, p-1): continue
            prods, rows = gadget10(C, gam)
            ok, hi = check(C, prods, rows)
            inv, k = invariant_remainder(C, hi)
            cnt += 1; npairs.add(k)
            if not (ok and inv): fail += 1; print("   FAILURE", lam, p, gam)
print("   triples (lambda, p, gamma):", cnt, "failures:", fail, "; number of pairs x_a x_a' in the remainder (set of values):", sorted(npairs))
# controls: gamma equal to a forbidden row must fail (a row would be counted twice)
C = Code(13, 3); bad = 0
for gam in (0, 2, 3, 4):
    prods, rows = gadget10(C, gam); ok, _ = check(C, prods, sorted(set(rows))); bad += ok
print("   controls (gamma in {0, lambda-1, lambda, lambda+1}, p = 13, lambda = 3) accepted:", bad)

# ---- 3. section 9: enumeration of the shape, by the criterion
print("3. section 9: shape P1 = y0 w0, P1' = y0 z_g, P2 = y_b w0 + z_c w_e, P2' = z_c w0; criterion")
def criterion_rows(C, pures):
    """pures: list of elements of Lambda^2 W (pure quadrics P_i, P_i'). Rows a with
    T_a in sum Tr(W P). Tr of a cubic W-monomial = its orbit class (orbits have size p)."""
    p = C.p; cls = {}
    def cid(m):
        r = min(C.g(m, j) for j in range(p))
        return cls.setdefault(r, len(cls))
    gens = []
    for P in pures:
        for v in range(3*p):
            vec = 0
            for m in P:
                if not (m >> v) & 1: vec ^= 1 << cid(m | (1 << v))
            if vec: gens.append(vec)
    basis = {}
    def red(v):
        while v:
            h = v.bit_length() - 1
            if h not in basis: return v
            v ^= basis[h]
        return 0
    for v in gens:
        r = red(v)
        if r: basis[r.bit_length() - 1] = r
    return [a for a in range(p) if red(1 << cid(C.y(0) | C.z(a) | C.w(a))) == 0]
for p in (7, 11, 13):
    C = Code(p, 3); hist = {}; sols = []
    i2 = C.inv(2)
    for g_ in range(p):
        for b in range(p):
            for c in range(p):
                for e in range(p):
                    P1 = el(C.y(0)|C.w(0)); P1p = el(C.y(0)|C.z(g_))
                    P2 = el(C.y(b)|C.w(0), C.z(c)|C.w(e)); P2p = el(C.z(c)|C.w(0))
                    r = criterion_rows(C, [P1, P1p, P2, P2p])
                    hist[len(r)] = hist.get(len(r), 0) + 1
                    if len(r) >= 5: sols.append((g_, b, c, e, tuple(r)))
    onfam = [s for s in sols if s[2] == s[3] == (-3*s[1]*i2) % p]
    gs = sorted({s[0] for s in sols}); bs = sorted({s[1] for s in sols})
    print("   p = %d: histogram of covered rows %s; tuples with >= 5 rows: %d, of which c = e = -3b/2: %d; values of b: %s; g per b: %s; max rows %d"
          % (p, dict(sorted(hist.items())), len(sols), len(onfam), bs,
             sorted({(s[1], sum(1 for t in sols if t[1] == s[1])) for s in sols}), max(hist)))
    s = [t for t in sols if t[1] == (-4*C.inv(3)) % p and t[0] == 1]
    print("      the gadget of section 9 (b = -4/3, c = e = 2, g = 1):", s)
