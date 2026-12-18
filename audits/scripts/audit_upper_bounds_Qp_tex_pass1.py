#!/usr/bin/env python3
"""Audit of papers/upper_bounds_Qp.tex (checklist item 29), pass 1.

Independent of the author's scripts and of the earlier audit scripts.
Python 3 standard library only.

    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py A      Theorem A (LB34 and the saving), literal construction
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py B      five-row gadget, Theorem B, totals
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py C      arithmetic of Theorem C (N = 68)
    python3 audits/scripts/audit_upper_bounds_Qp_tex_pass1.py S      Section 5: example of Theorem D, proof step of thm:mono,
                                                                     thm:mixed (all configurations), thm:mixed2 (L meeting {x, y})

Exterior algebra over F_2 = squarefree commutative algebra; an element is a
set of monomials, a monomial is a bitmask (parts A, B) or a sorted tuple of
variables (part S).
"""
import sys
from itertools import combinations


# ---------------------------------------------------------------- parts A, B
class Alg:
    def __init__(self, p, lam):
        self.p, self.lam = p, lam

    def x(self, a): return frozenset([1 << (a % self.p)])
    def y(self, a): return frozenset([1 << (self.p + a % self.p)])
    def z(self, a): return frozenset([1 << (2 * self.p + a % self.p)])
    def w(self, a): return frozenset([1 << (3 * self.p + a % self.p)])

    @staticmethod
    def mul(f, g):
        out = set()
        for m in f:
            for n in g:
                if m & n == 0:
                    out ^= {m | n}
        return frozenset(out)

    @staticmethod
    def add(*fs):
        out = set()
        for f in fs:
            out ^= set(f)
        return frozenset(out)

    def Q(self):
        p, lam = self.p, self.lam
        out = set()
        for a in range(p):
            for b in range(p):
                out ^= {(1 << a) | (1 << (p + b)) | (1 << (2 * p + (a + b) % p)) | (1 << (3 * p + (a + lam * b) % p))}
        return frozenset(out)

    def residual(self, S):
        """S + Q must have x-degree exactly two in every monomial; return
        dict {(a, a'): frozenset of pure quadric monomials} or None."""
        p = self.p
        R = self.add(S, self.Q())
        xm = (1 << p) - 1
        N = {}
        for m in R:
            xs = m & xm
            if bin(xs).count('1') != 2 or bin(m).count('1') != 4:
                return None
            N.setdefault(xs, set()).add(m & ~xm)
        return {k: frozenset(v) for k, v in N.items()}


def f2rank(vectors):
    """rank over F_2 of a list of sets (as vectors)"""
    idx = {}
    rows = []
    for v in vectors:
        r = 0
        for m in v:
            r |= 1 << idx.setdefault(m, len(idx))
        rows.append(r)
    piv = {}
    rk = 0
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                rk += 1
                break
    return rk


def lb34(p, saving):
    """Section 2 of the manuscript, literally. Returns (number of orbit
    products, residual dict) for lambda = 2."""
    al = Alg(p, 2)
    x, y, z, w, mul, add = al.x, al.y, al.z, al.w, al.mul, al.add
    k = p // 3
    S = set()
    norb = 0

    def A(r, b, third=True):
        t = [mul(x(r), y(b)), mul(x(r), y(b + 1)), mul(y(b), z(r + 1 + b))]
        if third:
            t.append(mul(x(r + 2), w(r + 2 * b + 2)))
        return add(*t)

    def B(r, b):
        return add(mul(x(r), y(b)), mul(x(r), y(b - 1)), mul(x(r), w(r + 2 * b + 2)),
                   mul(x(r + 1), w(r + 2 * b + 1)), mul(y(b), z(r + 2 + b)), mul(z(r + 1 + b), w(r + 2 * b + 2)))

    for j in range(k):
        r = 3 * j
        norb += 1
        for b in range(p):
            a_, b_ = A(r, b), B(r, b)
            if saving and p % 3 == 1 and r == 0:
                a_ = add(a_, mul(x(0), y(b)))
                b_ = add(b_, mul(x(0), w(2 * b + 2)))
            if saving and p % 3 == 2 and r == 0:
                a_ = add(a_, mul(x(0), y(b)), mul(x(0), y(b + 1)))
                b_ = add(b_, mul(x(0), y(b - 1)), mul(x(0), w(2 * b + 2)))
            if saving and p % 3 == 2 and r == 3:
                a_ = add(a_, mul(x(3), y(b)))
                b_ = add(b_, mul(x(3), w(2 * b + 5)))
            S ^= set(mul(a_, b_))
    r = 3 * k
    if p % 3 == 2:
        norb += 1
        for b in range(p):
            a_, b_ = A(r, b, third=False), B(r, b)
            if saving:
                a_ = add(a_, mul(x(0), w(2 * b)))
                b_ = add(b_, mul(x(r), y(b)))
            S ^= set(mul(a_, b_))
    if p % 3 == 1:
        norb += 1
        for b in range(p):
            a_, b_ = mul(x(r), y(b)), mul(z(r + b), w(r + 2 * b))
            if saving:
                a_ = add(a_, mul(x(0), w(r + 2 * b)))
                b_ = add(b_, mul(x(1), y(b)))
            S ^= set(mul(a_, b_))
    return norb, al.residual(frozenset(S))


def partA():
    print("Theorem A, literal construction of Section 2 (lambda = 2)")
    print("  p  k  | LB34: distinct N, flattening rank, total | with the saving: distinct N, rank, total | (k+1)(p+1)")
    ok = True
    for p in [7, 11, 13, 17, 19, 23, 29, 31]:
        k = p // 3
        o0, R0 = lb34(p, False)
        o1, R1 = lb34(p, True)
        if R0 is None or R1 is None:
            print("  p = %d: residual is NOT of x-degree two (LB34 %s, saving %s)" % (p, R0 is not None, R1 is not None))
            ok = False
            continue
        d0, d1 = len(set(R0.values())), len(set(R1.values()))
        r0, r1 = f2rank(list(R0.values())), f2rank(list(R1.values()))
        print("  %2d %2d | %d %d %d | %d %d %d | %d" % (p, k, d0, r0, o0 * p + d0, d1, r1, o1 * p + d1, (k + 1) * (p + 1)))
        ok &= (d0 == k + 2 and d1 == k + 1 and o1 * p + d1 == (k + 1) * (p + 1))
    print("  all as stated:", ok)
    # the change Delta of the proof: residual(saving) + residual(LB34)
    okd = True
    for p in [7, 11, 13, 17, 19, 23, 29, 31]:
        al = Alg(p, 2)
        x, y, w, mul, add = al.x, al.y, al.w, al.mul, al.add
        T = lambda c: add(*[mul(y(b), w(2 * b + c)) for b in range(p)])
        R12 = add(*[mul(w(t), w(t + 1)) for t in range(p)])
        R01 = add(T(1), T(-1))
        if p % 3 == 1:
            D = mul(mul(x(0), x(1)), R01)
        else:
            D = add(mul(mul(x(0), x(1)), R01), mul(add(mul(x(0), x(2)), mul(x(3), x(4))), T(4)),
                    mul(mul(x(0), x(p - 2)), T(2)), mul(mul(x(0), x(p - 1)), R12))
        _, R0 = lb34(p, False)
        _, R1 = lb34(p, True)
        xm = (1 << p) - 1
        diff = set()
        for R in (R0, R1):
            for xs, N in R.items():
                diff ^= {xs | m for m in N}
        okd &= (frozenset(diff) == D)
    print("  change of the orbit sums equals the Delta of the proof (both cases), p <= 31:", okd)


def gadget_total(p, lam, gam, verbose=False):
    al = Alg(p, lam)
    mul, add = al.mul, al.add
    inv = lambda u: pow(u, p - 2, p)
    c = lam - 1
    beta = (-(lam + 1) * inv(lam)) % p
    c1 = ((lam * lam - 1) * inv(lam)) % p
    c2 = ((lam - 1) ** 2 * inv(lam)) % p
    S = set()
    covered = set()
    J = p // 5
    norb = 0
    for t in range(J):
        s = 5 * t
        x = lambda a: al.x(a + s)
        y = al.y
        z = lambda a: al.z(a + s)
        w = lambda a: al.w(a + s)
        A1 = add(mul(x(0), z(0)), mul(x(c), y(beta)), mul(y(0), z(gam)))
        B1 = add(mul(x(gam), w(gam)), mul(y(0), w(0)))
        A2 = add(mul(x(c), y(0)), mul(x(lam + 1), z(c1)), mul(z(c), w(0)))
        B2 = add(mul(x(lam), y(-1)), mul(x(lam + 1), z(c2)), mul(y(beta), w(0)), mul(z(c), w(c)))
        norb += 2
        for j in range(p):
            def g(f):
                out = set()
                for m in f:
                    n = 0
                    for i in range(4 * p):
                        if m >> i & 1:
                            grp, a = divmod(i, p)
                            a2 = a if grp == 0 else (a + j) % p if grp in (1, 2) else (a + lam * j) % p
                            n |= 1 << (grp * p + a2)
                    out.add(n)
                return frozenset(out)
            S ^= set(mul(g(A1), g(B1)))
            S ^= set(mul(g(A2), g(B2)))
        covered |= {(r + s) % p for r in (0, gam, lam - 1, lam, lam + 1)}
    for a in range(p):
        if a not in covered:
            norb += 1
            for b in range(p):
                S ^= set(mul(mul(al.x(a), al.y(b)), mul(al.z(a + b), al.w(a + lam * b))))
    R = al.residual(frozenset(S))
    if R is None:
        return None
    d = len(set(R.values()))
    return norb, d, f2rank(list(R.values())), norb * p + d, len(covered)


def partB():
    print("Proposition (five-row gadget), one copy, several (p, lambda, gamma): residual of x-degree two?")
    for p in [7, 11, 13]:
        bad = 0
        n = 0
        for lam in range(2, p - 1):
            if (lam * (lam * lam - 1)) % p == 0:
                continue
            for gam in range(p):
                if gam in (0, (lam - 1) % p, lam % p, (lam + 1) % p):
                    continue
                al = Alg(p, lam)
                # one copy only: emulate with J = 1 by calling the builder on a restricted loop
                res = gadget_one(p, lam, gam)
                n += 1
                bad += (res is None)
        print("  p = %d: %d pairs (lambda, gamma), failures %d" % (p, n, bad))
    print("Theorem B (lambda = 3, gamma = 1, floor(p/5) translated copies, other rows monomial)")
    print("  p | orbit products, distinct N, flattening rank, total | formula | manuscript 'computed totals'")
    quoted = {7: 32, 11: 63, 13: 100, 17: 149, 23: 268, 43: 850}
    for p in [7, 11, 13, 17, 19, 23, 29, 31, 43]:
        res = gadget_total(p, 3, 1)
        form = (2 * (p // 5) + p % 5) * p + 4 * (p // 5) + 1
        if res is None:
            print("  %2d | residual NOT of x-degree two" % p)
            continue
        print("  %2d | %d %d %d %d | %d | %s" % (p, res[0], res[1], res[2], res[3], form, quoted.get(p, '-')))


def gadget_one(p, lam, gam):
    """one gadget, other rows monomial; None if the residual is not of x-degree two"""
    al = Alg(p, lam)
    mul, add = al.mul, al.add
    x, y, z, w = al.x, al.y, al.z, al.w
    inv = lambda u: pow(u, p - 2, p)
    c = lam - 1
    beta = (-(lam + 1) * inv(lam)) % p
    c1 = ((lam * lam - 1) * inv(lam)) % p
    c2 = ((lam - 1) ** 2 * inv(lam)) % p
    S = set()
    for j in range(p):
        yj = lambda a: y(a + j)
        zj = lambda a: z(a + j)
        wj = lambda a: w(a + lam * j)
        A1 = add(mul(x(0), zj(0)), mul(x(c), yj(beta)), mul(yj(0), zj(gam)))
        B1 = add(mul(x(gam), wj(gam)), mul(yj(0), wj(0)))
        A2 = add(mul(x(c), yj(0)), mul(x(lam + 1), zj(c1)), mul(zj(c), wj(0)))
        B2 = add(mul(x(lam), yj(-1)), mul(x(lam + 1), zj(c2)), mul(yj(beta), wj(0)), mul(zj(c), wj(c)))
        S ^= set(mul(A1, B1))
        S ^= set(mul(A2, B2))
    rows = {0, gam % p, (lam - 1) % p, lam % p, (lam + 1) % p}
    for a in range(p):
        if a not in rows:
            for b in range(p):
                S ^= set(mul(mul(x(a), y(b)), mul(z(a + b), w(a + lam * b))))
    return al.residual(frozenset(S))


def partC():
    print("Theorem C, N = 68, m_Z = 17, m_S = 5, w = 228: formula against (23/68) p^2 + 320 p + 39")
    N, mZ, mS, wd = 68, 17, 5, 228
    m = mZ + mS
    assert N == 2 + 3 * m
    worst = None
    q = 229
    cnt = 0
    while q < 200000:
        if all(q % d for d in range(2, int(q ** 0.5) + 1)):
            J = (q - 1 - wd) // N + 1
            assert wd + N * (J - 1) <= q - 1 and N * J <= q
            val = (1 + m) * q * J + (q - N * J) * q + (1 + 2 * mZ + 3 * mS) * J + 2 * mZ + mS
            bound = 23 * q * q / 68 + 320 * q + 39
            slack = bound - val
            cnt += 1
            if worst is None or slack < worst[0]:
                worst = (slack, q, val)
            assert val <= bound
            assert val <= 23 * q * q / 68 + 152 * q, q
        q += 2
    print("  %d primes in (228, 200000): formula <= stated bound in all; least slack %.1f at p = %d (value %d)" % (cnt, worst[0], worst[1], worst[2]))
    print("  the sharper form (23/68) p^2 + 152 p also holds for all of them")


# ---------------------------------------------------------------- part S
class Cls:
    """g-orbit classes of cubic monomials in y, z, w; variables (group, index), groups 0, 1, 2 = y, z, w"""

    def __init__(self, p, lam):
        self.p, self.lam = p, lam
        self.sh = (1, 1, lam % p)
        self.ids = {}
        self.names = []

    def tr(self, v, j):
        return (v[0], (v[1] + j * self.sh[v[0]]) % self.p)

    def cid(self, mono):
        """class id of a cubic monomial (iterable of 3 distinct variables)"""
        best = min(tuple(sorted(self.tr(v, j) for v in mono)) for j in range(self.p))
        if best not in self.ids:
            self.ids[best] = len(self.names)
            self.names.append(best)
        return self.ids[best]

    def E(self, t, quad):
        """class vector (int bitmask) of Tr(t * quad), quad = list of 2-sets of variables"""
        v = 0
        for m in quad:
            if t not in m:
                v ^= 1 << self.cid((t,) + tuple(m))
        return v

    def allvars(self):
        return [(g, i) for g in range(3) for i in range(self.p)]

    def is_yzw(self, c):
        return sorted(v[0] for v in self.names[c]) == [0, 1, 2]

    def row(self, a):
        return self.cid(((0, 0), (1, a % self.p), (2, a % self.p)))


class Span:
    def __init__(self, gens):
        self.piv = {}
        for g in gens:
            g = self.red(g)
            if g:
                self.piv[g.bit_length() - 1] = g

    def red(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv:
                v ^= self.piv[h]
            else:
                return v
        return 0

    def has(self, v):
        return self.red(v) == 0


def analyse(C, Pp, P):
    """returns (set of covered rows, set of yzw unit classes in the span)"""
    gens = []
    for t in C.allvars():
        gens.append(C.E(t, Pp))
        gens.append(C.E(t, P))
    sp = Span(gens)
    supp = 0
    for g in gens:
        supp |= g
    units = set()
    c = 0
    while supp:
        if supp & 1 and C.is_yzw(c) and sp.has(1 << c):
            units.add(c)
        supp >>= 1
        c += 1
    rows = {a for a in range(C.p) if C.row(a) in units}
    return rows, units, sp


def partS():
    # (1) example of Theorem D
    for p in (5, 7, 11, 13):
        C = Cls(p, 2)
        rows, _, _ = analyse(C, [((0, 0), (1, 0))], [((0, 1), (1, 0)), ((0, 0), (2, 1))])
        print("Theorem D example, lambda = 2, p = %d: covered rows %s (claimed 0, 1, -1)" % (p, sorted(rows)))

    # (2) proof of thm:mono, paragraph 'Groups U, V': E_t, t in U minus u0, claimed useless when Gamma_W is nonempty
    print("thm:mono, 'Groups U, V': P = u0 (sum of all w) + v0 w1, m0 = u0 v0")
    for p, lam in ((7, 3), (11, 2), (11, 3)):
        for (U, V, W) in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
            C = Cls(p, lam)
            u0, v0, w1 = (U, 0), (V, 0), (W, 1)
            P = [(u0, (W, i)) for i in range(p)] + [(v0, w1)]
            Pp = [(u0, v0)]
            # is Tr(P m0) = 0: every monomial shares a variable with m0, yes
            best = None
            for k in range(1, p):
                tp, tm = C.tr(u0, k), C.tr(u0, -k)
                v = C.E(tp, P) ^ C.E(tm, P)
                cl = [c for c in range(len(C.names)) if v >> c & 1]
                if all(C.is_yzw(c) for c in cl) and len(cl) == 2:
                    best = (k, cl)
                    break
            rows, units, _ = analyse(C, Pp, P)
            print("  p = %d lambda = %d groups (U, V, W) = %s: E_{g^k u0} + E_{g^-k u0} is a sum of two yzw-classes for k = %s; rows covered: %d"
                  % (p, lam, (U, V, W), best[0] if best else None, len(rows)))

    # (3) thm:mixed, all configurations
    print("thm:mixed: P' = s(x + y), P = sigma(x + y) + s l + eps x y, l in X; all groups, x, y, d != 0, l, eps")
    for p, lam in ((5, 2), (5, 3), (7, 2), (7, 3), (11, 2), (11, 3)):
        harmonic = lam % p in (2 % p, pow(2, p - 2, p), p - 1)
        C = Cls(p, lam)
        stat = {}
        viol_generic = 0
        viol_rows = 0
        ex = None
        xs = range(p) if p < 11 else (0, 3)
        for (S_, X_, Y_) in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
            s = (S_, 0)
            for xi in xs:
                x = (X_, xi)
                for yi in range(p):
                    y = (Y_, yi)
                    Pp = [(s, x), (s, y)]
                    K0 = C.cid((s, x, y))
                    for d in range(1, p):
                        sig = C.tr(s, d)
                        claimed = {C.tr(x, d), C.tr(x, -2 * d)}
                        for li in range(p):
                            l = (X_, li)
                            for eps in (0, 1):
                                P = [(sig, x), (sig, y), (s, l)] + ([(x, y)] if eps else [])
                                rows, units, _ = analyse(C, Pp, P)
                                assert K0 in units
                                second = len(units) > 1
                                allowed = (eps == 0 and l in claimed)
                                key = ('l = x' if l == x else 'l != x', eps, len(units), len(rows))
                                stat[key] = stat.get(key, 0) + 1
                                if second and not allowed:
                                    if l == x:
                                        if ex is None:
                                            ex = (S_, X_, Y_, xi, yi, d, eps, [C.names[u] for u in units], sorted(rows))
                                    else:
                                        viol_generic += 1
                                if len(rows) > (2 if harmonic else 1):
                                    viol_rows += 1
                                if len(rows) == 2 and not (l == C.tr(x, -2 * d) and harmonic and eps == 0):
                                    viol_rows += 1
        print("  p = %d lambda = %d (harmonic: %s)" % (p, lam, harmonic))
        for key in sorted(stat):
            print("    %-7s eps = %d: %d units, %d rows: %d configurations" % (key + (stat[key],)))
        print("    violations of the unit clause with l != x: %d; violations of the row clauses: %d" % (viol_generic, viol_rows))
        if ex:
            print("    first violation of the unit clause with l = x: groups (S, X, Y) = (%d, %d, %d), x index %d, y index %d, d = %d, eps = %d, units %s, rows %s" % ex)

    # (4) thm:mixed2 for L meeting {x, y} (|L| = 2), p = 7
    print("thm:mixed2 with |L| = 2 and L meeting {x, y}; and a control with L avoiding {x, y}")
    for p, lam in ((7, 2), (7, 3)):
        harmonic = lam % p in (2 % p, pow(2, p - 2, p), p - 1)
        C = Cls(p, lam)
        stat = {}
        maxrows = 0
        ctrl_bad = 0
        ctrl_n = 0
        for (S_, X_, Y_) in ((0, 1, 2), (1, 0, 2), (2, 0, 1)):      # X < Y, the statement is symmetric in X, Y
            s = (S_, 0)
            XY = [(X_, i) for i in range(p)] + [(Y_, i) for i in range(p)]
            for xi in (0, 2):
                x = (X_, xi)
                for yi in range(p):
                    y = (Y_, yi)
                    Pp = [(s, x), (s, y)]
                    for d in range(1, p):
                        sig = C.tr(s, d)
                        fam = [({C.tr(a, -d), C.tr(a, -2 * d)}, 0) for a in (x, y)]
                        fam.append(({C.tr(x, d), C.tr(y, d)}, 1))
                        hd = (-d * pow(2, p - 2, p)) % p
                        fam.append(({C.tr(x, hd), C.tr(y, hd)}, 1))
                        for L in combinations(XY, 2):
                            meets = (x in L) + (y in L)
                            if meets == 0 and (yi + d) % 3:
                                continue         # control on a third of the generic configurations
                            for eps in (0, 1):
                                P = [(sig, x), (sig, y)] + [(s, l) for l in L] + ([(x, y)] if eps else [])
                                rows, units, _ = analyse(C, Pp, P)
                                infam = any(set(L) == f and eps == e for f, e in fam)
                                if meets == 0:
                                    ctrl_n += 1
                                    if (len(units) == 2) != infam or len(units) > 2 or len(rows) > (2 if harmonic else 1):
                                        ctrl_bad += 1
                                else:
                                    key = (meets, eps, len(units), infam)
                                    stat[key] = stat.get(key, 0) + 1
                                    maxrows = max(maxrows, len(rows))
        print("  p = %d lambda = %d" % (p, lam))
        for key in sorted(stat):
            print("    |L meet {x, y}| = %d, eps = %d, %d units, L in one of the four families: %s: %d configurations" % (key + (stat[key],)))
        print("    largest number of rows when L meets {x, y}: %d" % maxrows)
        print("    control, L avoiding {x, y}: %d configurations, disagreements with the theorem: %d" % (ctrl_n, ctrl_bad))


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'ABCS'
    if 'A' in what:
        partA()
    if 'B' in what:
        partB()
    if 'C' in what:
        partC()
    if 'S' in what:
        partS()
