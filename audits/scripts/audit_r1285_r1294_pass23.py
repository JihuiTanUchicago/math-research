#!/usr/bin/env python3
"""Audit run 194, pass 23 on proofs/STATUS_ROUTE_B_CLAUDE.md (rounds 1285 to 1294).
Independent of audit_r1285_r1291_signed_tail.py (run 85) and audit_r1292_r1299_active_split.py (run 86).
  geo  : Lemma CSV (R342) (a), (b), (c) and Lemma GEO (R343) (a), (b), (c) by brute-force Moebius inversion on subsets
         of K, with k = 1, 2, 3 critical vertices, overlapping sets Abar_x that may contain other critical vertices,
         and the weighted tail as an exact integer polynomial in eps (lambda_x = 1 + c_x eps): valuation >= v_0 - 2k.
  diff : Lemma DIFF (R349) in exact rationals; valuation s - 1 - D for the weights r^D lambda^(r-1).
  act  : Lemma ACT (c) (R347) and auditor Lemma ACT' (run 86): exact probabilities on 6 vertices from the definition
         of activity (C program), j = 1, 2, 3 gates at distinct vertices and two gates at one vertex.
Usage: python3 audit_r1285_r1294_pass23.py [geo|diff|act]   (no argument: all; about 30 s)"""
import sys, os, random, subprocess, tempfile
from fractions import Fraction as Fr
from itertools import product
from math import comb

def A(m, r, s): return sum((-1) ** (j - r) * comb(m, j) * comb(j - 1, r - 1) for j in range(max(s, r), m + 1))

def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): c[i + j] += x * y
    return c
def ppow(a, e):
    r = [1]
    for _ in range(e): r = pmul(r, a)
    return r
def val(p):
    for i, x in enumerate(p):
        if x: return i
    return None                                           # zero polynomial

def tail(f, kk, v0):
    """sum of the Moebius coefficients of f (a list indexed by subsets of [kk]) on sets of size >= v0"""
    mu = list(f)
    for i in range(kk):
        for U in range(1 << kk):
            if U >> i & 1: mu[U] -= mu[U ^ (1 << i)]
    return sum(c for U, c in enumerate(mu) if bin(U).count('1') >= v0)

def mode_geo():
    rng = random.Random(12851294)
    # CSV (a): tail of [x in U][|U cap Abar| >= r] equals A(m, r, v0 - 1); (b): sum_r A = 0
    cases = bad = 0
    for kk in range(2, 9):
        for m in range(1, kk):
            Ab = sum(1 << i for i in range(1, m + 1))
            for r in range(1, m + 1):
                f = [int(U & 1 and bin(U & Ab).count('1') >= r) for U in range(1 << kk)]
                for v0 in range(2, kk + 2):
                    cases += 1; bad += tail(f, kk, v0) != A(m, r, v0 - 1)
    sb = sum(1 for m in range(1, 40) for s in range(2, 16) if sum(A(m, r, s) for r in range(1, m + 1)) != 0)
    print(f"geo: CSV (a): {cases} cases, mismatches {bad}; CSV (b): m < 40, 2 <= s < 16: nonzero sums {sb}")
    # CSV (c): Abel summation
    ab = 0
    for _ in range(300):
        m = rng.randint(2, 12); s = rng.randint(2, m + 1); w = [Fr(rng.randint(-9, 9), rng.randint(1, 5)) for _ in range(m)]
        lhs = sum(w[r - 1] * A(m, r, s) for r in range(1, m + 1))
        B = [sum(A(m, q, s) for q in range(1, r + 1)) for r in range(1, m + 1)]
        ab += lhs != sum((w[r - 1] - w[r]) * B[r - 1] for r in range(1, m))
    print(f"geo: CSV (c) Abel form: 300 random rational weight sequences, mismatches {ab}")
    # GEO (a), (b), (c)
    stats = {}; a_bad = c_bad = v_bad = inst = 0
    for _ in range(140):
        kk = rng.randint(4, 7); k = rng.choice((1, 2, 2, 3)); C = list(range(k))
        Ab = []
        for x in C:
            others = [y for y in range(kk) if y != x]
            Ab.append(sum(1 << y for y in rng.sample(others, rng.randint(1, min(4, len(others))))))
        ms = [bin(a).count('1') for a in Ab]; cs = [rng.choice((1, 2, 3, -1, -2)) for _ in C]
        tails = {}
        for r in product(*[range(1, m + 1) for m in ms]):
            f = [int(any(U >> x & 1 and bin(U & Ab[x]).count('1') >= r[x] for x in C)) for U in range(1 << kk)]
            for v0 in range(2, kk + 1): tails[(r, v0)] = tail(f, kk, v0)
        for v0 in range(2, kk + 1):
            P = [0]
            for r in product(*[range(1, m + 1) for m in ms]):
                wpoly = [1]
                for x in C: wpoly = pmul(wpoly, ppow([1, cs[x]], r[x] - 1))
                P = padd(P, [tails[(r, v0)] * c for c in wpoly])
            v = val(P); inst += 1
            if k == 1:                                    # (a): P = sum_{j >= v0 - 1} C(m, j) (c eps)^(j - 1)
                m = ms[0]; Q = [0] * (m + 1)
                for j in range(max(v0 - 1, 1), m + 1): Q[j - 1] = comb(m, j) * cs[0] ** (j - 1)
                a_bad += val(padd(P, [-q for q in Q])) is not None
            if v0 > 2 * k and P[0] != 0: c_bad += 1       # (c)
            if v is not None and v < v0 - 2 * k: v_bad += 1  # (b)
            if v is not None and v0 >= 2 * k:
                key = (k, v0); stats.setdefault(key, [0, 0]); stats[key][0] += 1; stats[key][1] += (v == v0 - 2 * k)
    print(f"geo: GEO: {inst} (instance, v_0) pairs, k in {{1, 2, 3}}, overlapping Abar sets: (a) mismatches {a_bad};"
          f" (c) nonzero constant terms with v_0 > 2k: {c_bad}; (b) valuation below v_0 - 2k: {v_bad}")
    print("geo: nonzero weighted tails with valuation exactly v_0 - 2k / all nonzero, by (k, v_0): "
          + ", ".join(f"({k},{v0}) {b}/{a}" for (k, v0), (a, b) in sorted(stats.items())))

def mode_diff():
    rng = random.Random(1294)
    bad = n = 0
    for _ in range(500):
        m = rng.randint(1, 13); s = rng.randint(2, m + 2); w = [Fr(rng.randint(-20, 20), rng.randint(1, 7)) for _ in range(m)]
        lhs = sum(w[r - 1] * A(m, r, s) for r in range(1, m + 1))
        d = [list(w)]
        while len(d[-1]) > 1: d.append([d[-1][i + 1] - d[-1][i] for i in range(len(d[-1]) - 1)])
        rhs = sum(d[j][0] * comb(m, j + 1) for j in range(s - 1, m))
        n += 1; bad += lhs != rhs
    print(f"diff: Lemma DIFF: {n} random rational instances (m <= 13, 2 <= s <= m + 2): mismatches {bad}")
    out = []
    for m, s in ((10, 4), (12, 6), (9, 3)):
        for D in range(0, s + 1):
            P = [0]
            for r in range(1, m + 1): P = padd(P, [r ** D * A(m, r, s) * c for c in ppow([1, 1], r - 1)])
            out.append(f"(m={m},s={s},D={D}): {val(P)}")
    print("diff: valuation in (lambda - 1) of sum_r r^D lambda^(r-1) A(m, r, s) (claimed s - 1 - D for D <= s - 1): " + ", ".join(out))

    # run 85, item 3: ratios 1 + O(eps) alone give first-order cancellation only: w_r = 1 + eps (-1)^r, m = 10, s = 6
    m, s = 10, 6
    print(f"diff: oscillating weights 1 + eps (-1)^r, m = 10, s = 6: signed tail = {sum((-1) ** r * A(m, r, s) for r in range(1, m + 1))} eps"
          f" (constant part {sum(A(m, r, s) for r in range(1, m + 1))}); absolute tail sum_r |A| = {sum(abs(A(m, r, s)) for r in range(1, m + 1))}")

def mode_act():
    here = os.path.dirname(os.path.abspath(__file__))
    with tempfile.TemporaryDirectory() as d:
        exe = os.path.join(d, 'act6')
        subprocess.check_call(['gcc', '-O2', '-o', exe, os.path.join(here, 'audit_r1285_r1294_pass23_act6.c')])
        lines = subprocess.check_output([exe]).decode().split('\n')
    n, N = 6, 15; cnt = {}
    for ln in lines:
        t = ln.split()
        if t: cnt.setdefault(int(t[0]), []).append((int(t[1]), int(t[2]), int(t[3])))
    def pr(mask, p, a): return sum(c * p ** w * (1 - p) ** (N - w) * a ** k * (1 - a) ** (n - k) for w, k, c in cnt.get(mask, []))
    def gates(mask): return [(b // 3, b % 3 + 2) for b in range(9) if mask >> b & 1]
    tests = fail_mid = fail_right = 0; worst = {}; ratios = {}
    for p in (Fr(1, 2), Fr(3, 10)):
        for kap in (Fr(1, 2), Fr(1), Fr(2), Fr(3)):
            a = kap / n
            for mask in range(1, 512):
                g = gates(mask); j = len(g)
                if j > 3: continue
                ex = pr(mask, p, a)
                if len({x for x, _ in g}) == j:           # distinct vertices: ACT'
                    mstar = max(comb(n - j, i) * p ** i * (1 - p) ** (n - j - i) for i in range(n - j + 1))
                    mom = sum(comb(n - j, i) * a ** i * (1 - a) ** (n - j - i) * (j - 1 + i) ** j for i in range(n - j + 1))
                    mid = a ** j * mstar ** j * mom; right = (2 * kap * (kap + j) * mstar / n) ** j
                    tests += 1; fail_mid += ex > mid; fail_right += mid > right
                    worst[j] = max(worst.get(j, 0), ex / mid)
                    if j == 2:
                        r = ex / (pr(1 << (3 * g[0][0] + g[0][1] - 2), p, a) * pr(1 << (3 * g[1][0] + g[1][1] - 2), p, a))
                        ratios[('distinct', p, kap)] = max(ratios.get(('distinct', p, kap), 0), r)
                elif j == 2:
                    r = ex / (pr(mask & -mask, p, a) * pr(mask & (mask - 1), p, a))
                    ratios[('same', p, kap)] = max(ratios.get(('same', p, kap), 0), r)
    print(f"act: ACT' on 6 vertices, exact: {tests} tests (j = 1, 2, 3 gates at distinct vertices, levels 2 to 4, p' in {{1/2, 3/10}},"
          f" kappa in {{1/2, 1, 2, 3}}): exact > middle bound: {fail_mid}; middle > right bound: {fail_right};"
          f" max exact / middle by j: " + ", ".join(f"j={j}: {float(v):.4f}" for j, v in sorted(worst.items())))
    print("act: max of Pr[both active] / (Pr[one] Pr[other]) over level pairs: "
          + "; ".join(f"{kind}, p'={p}, kappa={kap}: {float(v):.2f}" for (kind, p, kap), v in sorted(ratios.items(), key=str)))

if __name__ == '__main__':
    for m in (sys.argv[1:] or ['geo', 'diff', 'act']): {'geo': mode_geo, 'diff': mode_diff, 'act': mode_act}[m]()
