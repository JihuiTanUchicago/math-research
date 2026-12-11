"""Audit run 156 (second AI audit) of R802 (Section 630), with spot checks of R792, R793 (Sections 620, 621).
Independent of the author's r1762_symq2.py except for the definition of the families (copied from its text).

  python3 audit_r1752_r1762_symq2.py brute   # Q2 and F2-degree from the definitions at n = 5 (all k) against the formula of R802 (i)
  python3 audit_r1752_r1762_symq2.py table   # the rows of Table 630.2
  python3 audit_r1752_r1762_symq2.py mono    # single monomials and the adjacent-pair character of 620.2, n = 5
"""
import sys, random
from itertools import combinations
from fractions import Fraction as Fr
from math import comb, isqrt


def walsh(F):
    F = F[:]
    h = 1
    while h < len(F):
        for i in range(0, len(F), 2 * h):
            for j in range(i, i + h):
                a, b = F[j], F[j + h]
                F[j], F[j + h] = a + b, a - b
        h *= 2
    return F


def anf_degree(f):
    f = f[:]
    h = 1
    while h < len(f):
        for i in range(0, len(f), 2 * h):
            for j in range(i, i + h):
                f[j + h] ^= f[j]
        h *= 2
    return max((bin(x).count("1") for x in range(len(f)) if f[x]), default=0)


def setup(n):
    edges = list(combinations(range(n), 2))
    return edges, len(edges)


def q2_def(n, k, f):
    """Q2 = sum over edge pairs of hat F(pair) Pr[both edges inside a uniform k-set K], from the definition."""
    edges, N = setup(n)
    W = walsh([1 - 2 * v for v in f])
    tot = Fr(0)
    Ks = list(combinations(range(n), k))
    for a in range(N):
        for b in range(a + 1, N):
            V = set(edges[a]) | set(edges[b])
            pr = Fr(sum(1 for K in Ks if V <= set(K)), len(Ks))
            tot += Fr(W[(1 << a) | (1 << b)], 1 << N) * pr
    return tot


def lucas_deg(g, N):
    D = 0
    for j in range(N + 1):
        if sum(g[i] for i in range(j + 1) if i & j == i) & 1:
            D = j
    return D


def c2_formula(g, N):
    s = 0
    for m in range(N + 1):
        K2 = comb(N - 2, m) - 2 * (comb(N - 2, m - 1) if m >= 1 else 0) + (comb(N - 2, m - 2) if m >= 2 else 0)
        s += (1 - 2 * g[m]) * K2
    return Fr(s, 1 << N)


def q2_formula(n, k, g):
    N = comb(n, 2)
    A = n * comb(n - 1, 2)
    Dj = comb(N, 2) - A
    madj = Fr(comb(n - 3, k - 3), comb(n, k)) if k >= 3 else Fr(0)
    mdis = Fr(comb(n - 4, k - 4), comb(n, k)) if k >= 4 else Fr(0)
    return c2_formula(g, N) * (A * madj + Dj * mdis), madj


def families(N):
    out = []
    for mask in range(1, 16):
        out.append(("e" + "".join(str(j) for j in range(1, 5) if mask >> (j - 1) & 1),
                    [sum(1 for j in range(1, 5) if mask >> (j - 1) & 1 and m & j == j) & 1 for m in range(N + 1)]))
    for w in (1, 2, 3, 4, 5, 6, 8, 16):
        for off in range(0, 2 * w, max(1, w // 2)):
            out.append(("sq w=%d off=%d" % (w, off), [((m + off) // w) & 1 for m in range(N + 1)]))
    for t in sorted(set([1, 2, 3, N // 4, N // 2, N // 2 + 1, 3 * N // 4, N - 1])):
        if 1 <= t <= N:
            out.append(("thr %d" % t, [1 if m >= t else 0 for m in range(N + 1)]))
    return out


mode = sys.argv[1]
if mode == "brute":
    n = 5
    edges, N = setup(n)
    rng = random.Random(156)
    bad = 0
    for trial in range(12):
        g = [rng.randrange(2) for _ in range(N + 1)]
        f = [g[bin(x).count("1")] for x in range(1 << N)]
        d1, d2 = anf_degree(f), lucas_deg(g, N)
        for k in range(2, n + 1):
            qd = q2_def(n, k, f)
            qf, _ = q2_formula(n, k, g)
            if qd != qf or d1 != d2:
                bad += 1
        print("g=%s degree %d (ANF) %d (Lucas)" % ("".join(map(str, g)), d1, d2))
    print("mismatches:", bad)
elif mode == "table":
    for n in (6, 7, 10, 16, 20, 32, 40):
        N = comb(n, 2)
        fams = families(N)
        ks = sorted(set([3, 4, max(3, round(n ** 0.5)), max(3, n // 4)]))
        row = []
        for k in ks:
            best = (Fr(0), "", 0)
            for name, g in fams:
                q, madj = q2_formula(n, k, g)
                D = lucas_deg(g, N)
                if D and abs(q) / (D * D * madj) > best[0]:
                    best = (abs(q) / (D * D * madj), name, D)
            row.append("k=%d %.3f (%s, D=%d)" % (k, float(best[0]), best[1], best[2]))
        print("n=%2d  " % n + " | ".join(row))
elif mode == "mono":
    n = 5
    edges, N = setup(n)
    eid = {e: i for i, e in enumerate(edges)}

    def table(monos):
        f = [0] * (1 << N)
        for mono in monos:
            mk = sum(1 << eid[e] for e in mono)
            for x in range(1 << N):
                if x & mk == mk:
                    f[x] ^= 1
        return f
    tests = {"adjacent-pair character": [[(0, 1)], [(0, 2)]], "path monomial": [[(0, 1), (0, 2)]],
             "star of 3": [[(0, 1), (0, 2), (0, 3)]], "triangle": [[(0, 1), (0, 2), (1, 2)]],
             "2-matching": [[(0, 1), (2, 3)]], "3 matchings of K4": [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]}
    for name, monos in tests.items():
        f = table(monos)
        D = anf_degree(f)
        for k in (3, 4):
            madj = Fr(comb(n - 3, k - 3), comb(n, k))
            q = q2_def(n, k, f)
            print("%-26s k=%d D2=%d Q2/M_adj=%s ratio=%s" % (name, k, D, q / madj, abs(q) / (D * D * madj)))
