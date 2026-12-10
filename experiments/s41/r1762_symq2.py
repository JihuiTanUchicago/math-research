"""Round 1762 (R802): C1518d (abs(Q2) <= D^2 M_adj, D the F2-degree of f) for symmetric functions of the edge count at n up to 40,
and support-restricted exact transforms at n = 8.

(a) For f(x) = g(abs(x)) on N = C(n,2) edges and F = (-1)^f, every level-2 coefficient equals
    c2 = 2^-N sum_m (-1)^g(m) K2(m),   K2(m) = C(N-2, m) - 2 C(N-2, m-1) + C(N-2, m-2)
(the number of x of weight m with x_e = x_e2 minus the number with x_e != x_e2, for a fixed pair).
Hence Q2 = c2 (A M_adj + Dj M_disj), A = n C(n-1, 2) adjacent pairs, Dj = C(N, 2) - A disjoint pairs,
M_adj = C(n-3, k-3)/C(n, k), M_disj = C(n-4, k-4)/C(n, k). The F2-degree: g(m) = sum over j bitwise inside m of a_j (Lucas), a_j = sum over i bitwise inside j of g(i), D = max j with a_j = 1.
(b) For f supported on an edge set E2 with at most 22 edges, the transform runs over 2^abs(E2) points.
Usage: python3 r1762_symq2.py a | check | b seed"""
import sys
import itertools
from fractions import Fraction
from math import comb, isqrt


def f2deg(gvals, N):
    D = 0
    for j in range(N + 1):
        a = 0
        i = j
        while True:
            a ^= gvals[i]
            if i == 0:
                break
            i = (i - 1) & j
        if a:
            D = j
    return D


def sym_ratio(n, k, gvals):
    N = n * (n - 1) // 2
    D = f2deg(gvals, N)
    s = 0
    for m in range(N + 1):
        K2 = comb(N - 2, m) - 2 * (comb(N - 2, m - 1) if m >= 1 else 0) + (comb(N - 2, m - 2) if m >= 2 else 0)
        s += (-1) ** gvals[m] * K2
    c2 = Fraction(s, 2 ** N)
    A = n * comb(n - 1, 2); Dj = comb(N, 2) - A
    madj = Fraction(comb(n - 3, k - 3), comb(n, k)) if k >= 3 else Fraction(0)
    mdis = Fraction(comb(n - 4, k - 4), comb(n, k)) if k >= 4 else Fraction(0)
    Q2 = c2 * (A * madj + Dj * mdis)
    return Q2, D, (abs(Q2) / (D * D * madj) if D and madj else Fraction(0))


def families(N):
    out = []
    for cs in itertools.product((0, 1), repeat=4):
        if not any(cs):
            continue
        g = [0] * (N + 1)
        for m in range(N + 1):
            v = 0
            for j in range(1, 5):
                if cs[j - 1] and (m & j) == j:
                    v ^= 1
            g[m] = v
        out.append(("e-sum %s" % (cs,), g))
    for w in (1, 2, 3, 4, 5, 6, 8, 16):
        for off in range(0, 2 * w, max(1, w // 2)):
            out.append(("square w=%d off=%d" % (w, off), [((m + off) // w) & 1 for m in range(N + 1)]))
    for t in sorted(set([1, 2, 3, N // 4, N // 2, N // 2 + 1, 3 * N // 4, N - 1])):
        if 1 <= t <= N:
            out.append(("threshold >= %d" % t, [1 if m >= t else 0 for m in range(N + 1)]))
    return out


mode = sys.argv[1]
if mode == "a":
    print("n, k, worst ratio abs(Q2)/(D^2 M_adj) over the symmetric families, with the family and D")
    for n in list(range(6, 21)) + [24, 28, 32, 36, 40]:
        N = n * (n - 1) // 2
        fams = families(N)
        for k in sorted(set([3, 4, max(3, round(n ** 0.5)), max(3, n // 4)])):
            best = (Fraction(0), "", 0)
            for name, g in fams:
                Q2, D, r = sym_ratio(n, k, g)
                if r > best[0]:
                    best = (r, name, D)
            print("n=%2d k=%2d worst %.4f  (%s, D=%d)" % (n, k, float(best[0]), best[1], best[2]))
elif mode == "check":
    # brute-force check of c2 at n = 5, 6 for a few g
    for n in (5, 6):
        edges = list(itertools.combinations(range(n), 2)); N = len(edges)
        for name, g in families(N)[:6] + families(N)[-3:]:
            s = 0
            for x in range(1 << N):
                m = bin(x).count("1")
                s += (-1) ** (g[m] + (x & 1) + ((x >> 1) & 1))
            c2b = Fraction(s, 2 ** N)
            s2 = 0
            for m in range(N + 1):
                K2 = comb(N - 2, m) - 2 * (comb(N - 2, m - 1) if m >= 1 else 0) + (comb(N - 2, m - 2) if m >= 2 else 0)
                s2 += (-1) ** g[m] * K2
            print("n=%d %-22s brute c2 %s formula %s %s" % (n, name, c2b, Fraction(s2, 2 ** N), "ok" if c2b == Fraction(s2, 2 ** N) else "MISMATCH"))
elif mode == "b":
    import numpy as np
    seed = int(sys.argv[2]); rng = np.random.default_rng(seed)
    n = 8
    edges = list(itertools.combinations(range(n), 2)); eid = {e: i for i, e in enumerate(edges)}

    def analyse(E2, monos, k):
        m = len(E2); X = np.arange(1 << m, dtype=np.int64)
        f = np.zeros(1 << m, dtype=np.int64)
        for mono in monos:
            mk = 0
            for e in mono:
                mk |= 1 << E2.index(e)
            f ^= ((X & mk) == mk).astype(np.int64)
        a = (1 - 2 * f).astype(np.float64); h = 1
        while h < len(a):
            a = a.reshape(-1, 2, h); a = np.stack([a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]], axis=1).reshape(-1); h *= 2
        hat = a / (1 << m)
        madj = comb(n - 3, k - 3) / comb(n, k); mdis = comb(n - 4, k - 4) / comb(n, k) if k >= 4 else 0.0
        Q2 = 0.0
        for p, q in itertools.combinations(range(m), 2):
            vs = set(E2[p]) | set(E2[q]); Q2 += hat[(1 << p) | (1 << q)] * (madj if len(vs) == 3 else mdis)
        D = max(len(mono) for mono in monos)
        return Q2, D, abs(Q2) / (D * D * madj)

    worst = 0.0
    for k in (3, 4):
        tests = []
        star = [(0, j) for j in range(1, n)]
        for w in (1, 2, 3, 4):
            # square wave of the star count via its ANF: monomials = all subsets S of the star with sum over ... computed by table instead
            pass
        K5 = [e for e in edges if e[1] < 5]
        K6 = [e for e in edges if e[1] < 6]
        tests.append(("path monomials at 0", star, [[(0, a), (0, b)] for a, b in itertools.combinations(range(1, n), 2)]))
        tests.append(("2-matchings in K5", K5, [[e1, e2] for e1, e2 in itertools.combinations(K5, 2) if not set(e1) & set(e2)]))
        tests.append(("triangles in K5", K5, [[(a, b), (a, c), (b, c)] for a, b, c in itertools.combinations(range(5), 3)]))
        tests.append(("triangles in K6", K6, [[(a, b), (a, c), (b, c)] for a, b, c in itertools.combinations(range(6), 3)]))
        tests.append(("paths of length 2 in K6", K6, [[(min(a, b), max(a, b)), (min(a, c), max(a, c))] for a in range(6) for b, c in itertools.combinations([v for v in range(6) if v != a], 2)]))
        tests.append(("adjacent pair character", [(0, 1), (0, 2)], [[(0, 1)], [(0, 2)]]))
        for name, E2, ms in tests:
            Q2, D, r = analyse(E2, ms, k); worst = max(worst, r)
            print("n=8 k=%d %-28s edges %2d D %d Q2 %+.5f ratio %.4f" % (k, name, len(E2), D, Q2, r))
        # random sparse on 20 random edges, and hill climbing
        for t in range(6):
            E2 = [edges[i] for i in rng.choice(len(edges), size=20, replace=False)]
            ms = [[E2[i] for i in rng.choice(20, size=int(rng.integers(1, 4)), replace=False)] for _ in range(int(rng.integers(2, 12)))]
            cur = analyse(E2, ms, k)[2]
            for step in range(60):
                new = [list(mm) for mm in ms]
                op = rng.integers(0, 3)
                if op == 0 and len(new) < 14:
                    new.append([E2[i] for i in rng.choice(20, size=int(rng.integers(1, 4)), replace=False)])
                elif op == 1 and len(new) > 1:
                    new.pop(int(rng.integers(0, len(new))))
                else:
                    j = int(rng.integers(0, len(new))); new[j] = [E2[i] for i in rng.choice(20, size=int(rng.integers(1, 4)), replace=False)]
                r = analyse(E2, new, k)[2]
                if r >= cur:
                    ms, cur = new, r
            worst = max(worst, cur)
            print("n=8 k=%d random sparse + climb run %d: best ratio %.4f with %d monomials" % (k, t, cur, len(ms)))
    print("WORST at n = 8: %.4f" % worst)
