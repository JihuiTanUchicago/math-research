#!/usr/bin/env python3
"""Second AI audit, run 341 (2026-12-21): papers/partition_rank_hardness.tex Section 10, pass 2.
Standard library only.

T1  The quoted linear Cauchy-Davenport inequality used in Theorem R133 (a):
        dim_F (XY) >= min(j, dim X + dim Y - 1)   for F-subspaces X, Y != 0 of the extension L of degree j, j prime,
    checked on ALL pairs of subspaces for F_32 / F_2 (j = 5), F_27 / F_3 (j = 3), F_25 / F_5 (j = 2), F_125 / F_5 (j = 3)
    (pass 1: F_4 and F_8 over F_2).  Control: it fails for F_16 / F_2 (j = 4, not prime).
T2  Theorem R133 (a): exact E_T[bias over F_Q] * Q^n from the formula Pr_T[T(x, y, .) = 0] = q^(-n dim XY),
    summed over all pairs of subspaces with the exact numbers of x with span X (Moebius inversion on
    subspaces is avoided: number of spanning n-tuples of an a-dimensional space = prod_{i<a} (q^n - q^i)),
    for n = j .. j + 3, against the bound 2 + 16 j^2 and against the trivial lower value 1.
T3  Theorem R130 (2), (3): the stated exponents, exact rational arithmetic in the exponents.
"""
import itertools
from fractions import Fraction

def make_field(p, mod):
    """F_p[x] / (mod), mod = monic coefficient list low to high of degree j.  Elements: tuples of length j."""
    j = len(mod) - 1
    def mul(a, b):
        r = [0] * (2 * j - 1)
        for i, ai in enumerate(a):
            if ai:
                for k, bk in enumerate(b):
                    r[i + k] = (r[i + k] + ai * bk) % p
        for d in range(2 * j - 2, j - 1, -1):
            c = r[d]
            if c:
                for i in range(j + 1):
                    r[d - j + i] = (r[d - j + i] - c * mod[i]) % p
        return tuple(r[:j])
    return j, mul

def irreducible(p, mod):
    j, mul = make_field(p, mod)
    # the quotient is a field iff every nonzero element has no zero divisor partner (brute force, tiny)
    els = [e for e in itertools.product(range(p), repeat=j) if any(e)]
    return all(any(mul(a, b)) for a in els for b in els)

def rref(vecs, p, j):
    rows = []
    for v in vecs:
        v = list(v)
        for r in rows:
            piv = next(i for i in range(j) if r[i])
            if v[piv]:
                c = v[piv]
                v = [(x - c * y) % p for x, y in zip(v, r)]
        if any(v):
            piv = next(i for i in range(j) if v[i])
            inv = pow(v[piv], p - 2, p)
            v = [x * inv % p for x in v]
            rows = [[(x - r[piv] * y) % p for x, y in zip(r, v)] if r[piv] else r for r in rows]
            rows.append(v)
    return tuple(sorted(tuple(r) for r in rows))

def subspaces(p, j):
    els = [e for e in itertools.product(range(p), repeat=j) if any(e)]
    seen = {()}
    frontier = [()]
    while frontier:
        nxt = []
        for B in frontier:
            for v in els:
                C = rref(list(B) + [v], p, j)
                if len(C) > len(B) and C not in seen:
                    seen.add(C); nxt.append(C)
        frontier = nxt
    return [B for B in seen if B]

def t1_t2():
    cases = [(2, [1, 0, 1, 0, 0, 1], True), (3, [1, 2, 0, 1], True), (5, [2, 0, 1], True), (5, [2, 3, 0, 1], True), (2, [1, 1, 0, 0, 1], False)]
    for p, mod, prime_degree in cases:
        assert irreducible(p, mod), (p, mod)
        j, mul = make_field(p, mod)
        subs = subspaces(p, j)
        viol = 0; pairs = 0
        tight = 0
        dimXY = {}
        for X in subs:
            for Y in subs:
                d = len(rref([mul(a, b) for a in X for b in Y], p, j))
                pairs += 1
                bound = min(j, len(X) + len(Y) - 1)
                if d < bound: viol += 1
                if d == bound: tight += 1
                key = (len(X), len(Y), d)
                dimXY[key] = dimXY.get(key, 0) + 1
        q = p; Q = q ** j
        print("T1 F_%d over F_%d (j = %d%s): %d subspaces, %d pairs, violations of dim XY >= min(j, dim X + dim Y - 1): %d (equality in %d)"
              % (Q, q, j, '' if prime_degree else ', NOT prime: control', len(subs), pairs, viol, tight))
        if prime_degree:
            assert viol == 0
            out = []
            for n in range(j, j + 4):
                span = lambda a: Fraction(1) if a == 0 else Fraction(1) * eval('*'.join('(%d - %d)' % (q ** n, q ** i) for i in range(a)))
                tot = Fraction(0)
                # x = 0 or y = 0: probability 1
                tot += Fraction(2 * Q ** n - 1)
                for (a, b, d), c in dimXY.items():
                    tot += c * span(a) * span(b) * Fraction(1, q ** (n * d))
                e = tot / Q ** (2 * n) * Q ** n
                assert 1 <= e <= 2 + 16 * j * j
                out.append((n, round(float(e), 4)))
            print("   T2 exact E_T[bias over F_%d] * Q^n for n = j..j+3: %s  (bound of R133 (a): %d)" % (Q, out, 2 + 16 * j * j))
        else:
            assert viol > 0

def t3():
    ok = True
    for eps in (Fraction(1, 10), Fraction(1, 3), Fraction(1, 2), Fraction(9, 10)):
        for n in range(2, 60):
            thr = -((-(1 - eps) * n) // 1)          # ceil((1 - eps) n)
            r = thr - 1
            # slice rank <= r: at most 3^r q^(r (n + n^2)) tensors out of q^(n^3)
            if not (r * (n + n * n) - n ** 3 <= -eps * n ** 3 + n * n and r <= n): ok = False
            for D in (4, 5, 6):
                if not (r * (n ** (D - 1) + n) - n ** D <= -eps * n ** D + n * n and (D - 1) * r <= D * n): ok = False
                if not all(n ** a + n ** (D - a) <= n ** (D - 1) + n for a in range(1, D)): ok = False
    print("T3 R130 (2): exponents r(n + n^2) - n^3 <= -eps n^3 + n^2 and r(n^(D-1) + n) - n^D <= -eps n^D + n^2 for r = ceil((1 - eps) n) - 1, n < 60, D = 4, 5, 6:", ok)

if __name__ == '__main__':
    t1_t2()
    t3()
