#!/usr/bin/env python3
"""Audit run 198, second part (pass 31 on STATUS_ROUTE_B_CLAUDE.md, rounds 1385 to 1404).
EXACT advantage of the STARS families of R434 / R435 (Sections 252, 253 of
proofs/MILESTONE_B_FILTERS_CLAUDE.md) under the dominated planted law Y = N + E(K),
N = G(n,p), K a uniform k-subset.  The author computed the first term of GATE and a bound
on second-order terms; run 100 gave leading-order estimates.  Here: no approximation.

Family: members {x, y, c_i, v}, v one of the d leaves of the star with centre c_i, i = 1..r.
Given K, with ix = [x in K], iy = [y in K], ic = [c in K], t = number of leaves of the star in K:
  P[pair xy present] = 1 if ix = iy = 1, else p;
  P[star i has no member | pair xy present] = 1 - a (1 - (1 - p^3)^(d-t) (1 - s)^t),
     a = p^((1 - ix ic) + (1 - iy ic)),  s = p^(3 - ix - iy - ic),
  and the stars are independent given K (vertex-disjoint, all their pairs distinct).
Averaging over K: generating polynomial F(z) = sum_(ic, t) C(d,t) z^(ic+t) fail(ic,t) per star,
  P_Y[A] = sum_(ix,iy) e(ix,iy) sum_m C(n-V, k-ix-iy-m) ([z^m](1+z)^((d+1) r) - [z^m] F^r) / C(n,k).
Decimal arithmetic with 120 digits.  Part A validates the formula by brute force over all
graphs and all K on a small instance.  Python 3 standard library.  About 20 s.
"""
import math, itertools
from decimal import Decimal, getcontext
from fractions import Fraction
getcontext().prec = 120

def pw(b, e):
    return Decimal(1) if e == 0 else b ** e

def series_mul(A, B, deg):
    C = [Decimal(0)] * (deg + 1)
    for i, a in enumerate(A):
        if a == 0: continue
        for j, b in enumerate(B):
            if i + j > deg: break
            C[i + j] += a * b
    return C

def series_pow(A, r, deg):
    R = [Decimal(1)] + [Decimal(0)] * deg
    B = A[:]
    while r:
        if r & 1: R = series_mul(R, B, deg)
        r >>= 1
        if r: B = series_mul(B, B, deg)
    return R

def exact_adv(n, k, p, d, r):
    p = Decimal(p) if not isinstance(p, Decimal) else p
    V = 2 + r * (d + 1)
    assert n >= V
    deg = k
    total = Decimal(0)
    Cnk = math.comb(n, k)
    G = [Decimal(math.comb((d + 1) * r, m)) for m in range(deg + 1)]
    q3 = 1 - p ** 3
    for ix in (0, 1):
        for iy in (0, 1):
            F = [Decimal(0)] * (deg + 1)
            for ic in (0, 1):
                a = p ** ((1 - ix * ic) + (1 - iy * ic))
                s = p ** (3 - ix - iy - ic)
                for t in range(0, min(d, deg - ic) + 1):
                    fail = 1 - a * (1 - pw(q3, d - t) * pw(1 - s, t))
                    F[ic + t] += Decimal(math.comb(d, t)) * fail
            Fr = series_pow(F, r, deg)
            e = Decimal(1) if ix and iy else p
            for m in range(0, k - ix - iy + 1):
                total += e * Decimal(math.comb(n - V, k - ix - iy - m)) * (G[m] - Fr[m])
    PY = total / Decimal(Cnk)
    P0 = (1 - p ** 2 * (1 - q3 ** d)) ** r
    PX = p * (1 - P0)
    return PY - PX, PX, P0

def brute(n, k, pf, d, r):
    """All graphs on the relevant pairs, all K; exact rationals."""
    x, y = 0, 1
    stars = []
    v = 2
    for i in range(r):
        c = v; leaves = list(range(v + 1, v + 1 + d)); v += 1 + d
        stars.append((c, leaves))
    V = v
    pairs = [(x, y)]
    for c, lv in stars:
        pairs += [(x, c), (y, c)]
        for w in lv:
            pairs += [(x, w), (y, w), (c, w)]
    idx = {pr: i for i, pr in enumerate(pairs)}
    members = []
    for c, lv in stars:
        for w in lv:
            mask = 0
            for pr in [(x, y), (x, c), (y, c), (x, w), (y, w), (c, w)]:
                mask |= 1 << idx[pr]
            members.append(mask)
    def A(g):
        return any(g & m == m for m in members)
    E = len(pairs)
    wt = [pf ** bin(g).count("1") * (1 - pf) ** (E - bin(g).count("1")) for g in range(1 << E)]
    PX = sum(wt[g] for g in range(1 << E) if A(g))
    PY = Fraction(0)
    cnt = 0
    for K in itertools.combinations(range(n), k):
        Ks = set(K)
        km = 0
        for pr, i in idx.items():
            if pr[0] in Ks and pr[1] in Ks:
                km |= 1 << i
        PY += sum(wt[g] for g in range(1 << E) if A(g | km))
        cnt += 1
    return PY / cnt - PX

def star_params(beta, p):
    L1 = math.log(1 / beta)
    d = int(L1 / (-math.log(1 - p ** 3)))
    while (1 - p ** 3) ** (d + 1) > beta: d += 1
    while (1 - p ** 3) ** d <= beta: d -= 1
    per = 1 - p ** 2 * (1 - (1 - p ** 3) ** d)
    r = int(L1 / (-math.log(per)))
    while per ** (r + 1) > beta: r += 1
    while per ** r <= beta: r -= 1
    return d, r

def main():
    print("A. validation against brute force (all graphs on the relevant pairs, all K), exact rationals")
    for (n, k, d, r, pf) in ((7, 3, 1, 2, Fraction(1, 3)), (8, 4, 2, 1, Fraction(1, 2)), (9, 3, 2, 2, Fraction(2, 5)), (8, 5, 1, 2, Fraction(1, 5))):
        b = brute(n, k, pf, d, r)
        a, _, _ = exact_adv(n, k, Decimal(pf.numerator) / Decimal(pf.denominator), d, r)
        print("   n=%d k=%d d=%d r=%d p=%s: brute %.15e  formula %.15e  rel diff %.1e" % (n, k, d, r, pf, float(b), float(a), abs(float(b) - float(a)) / float(b)))
    print("B. the five rows of the table of Section 253 (n = 10 V, k = round(1 + 2 ln n/ln(1/p)))")
    print("   beta   p     d      r      n         k   exact adv    first term   exact/first-1   2nd order (run 100 formula)/first")
    for beta, ps in ((1e-3, "0.3"), (1e-3, "0.05"), (1e-10, "0.2"), (1e-30, "0.3"), (1e-30, "0.05")):
        p = float(ps)
        d, r = star_params(beta, p)
        V = 2 + r * (d + 1)
        n = 10 * V
        k = int(round(1 + 2 * math.log(n) / math.log(1 / p)))
        adv, PX, P0 = exact_adv(n, k, Decimal(ps), d, r)
        pd = Decimal(ps)
        pair = Decimal(k * (k - 1)) / Decimal(n * (n - 1))
        first = pair * (1 - pd) * (1 - P0)
        f = 1 - pd ** 2 * (1 - (1 - pd ** 3) ** d)
        second = 2 * r * pair * pd ** 2 * (1 - pd) * P0 * (1 - (1 - pd ** 3) ** d) / f
        print("   %.0e  %-4s  %-6d %-6d %.3e %-3d %.6e %.6e %+.5f        %.5f" % (
            beta, ps, d, r, n, k, float(adv), float(first), float(adv / first - 1), float(second / first)))
    print("C. same families at other n (is the correction a second-order effect in k/n?)")
    for beta, ps in ((1e-3, "0.3"), (1e-3, "0.05")):
        p = float(ps); d, r = star_params(beta, p); V = 2 + r * (d + 1)
        for mult in (2, 10, 100, 1000):
            n = mult * V
            k = int(round(1 + 2 * math.log(n) / math.log(1 / p)))
            adv, PX, P0 = exact_adv(n, k, Decimal(ps), d, r)
            pd = Decimal(ps)
            first = Decimal(k * (k - 1)) / Decimal(n * (n - 1)) * (1 - pd) * (1 - P0)
            print("   beta=%.0e p=%s n=%d V (k=%d): exact/first - 1 = %+.5f" % (beta, ps, mult, k, float(adv / first - 1)))

if __name__ == "__main__":
    main()
