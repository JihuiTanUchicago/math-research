#!/usr/bin/env python3
"""Second AI audit, run 110, second unit: MILESTONE_B_FILTERS_CLAUDE.md Sections 316 to 318 (R498 to R500).
Needs numpy only for part D (fast Walsh transform); parts A to C are standard library. About 15 s.
A. R498 (i): the formula for E_Y[chi_S] against brute force on a small slice; Delta(edge) = 0; the quoted values.
B. R498 (ii): E_X[cl_k].   C. R499 (i): star biases from the reduced formula against the general one, quoted values.
D. R500 (ii): n = 7, k = 3, m = 6 exhaustive: TV, best single character, triangle-count parity.
"""
import itertools, math
from fractions import Fraction as Fr
from math import comb

def h(N, K, t):
    if t == 0: return Fr(1)
    return Fr(sum((-1) ** j * comb(K, j) * comb(N - K, t - j) for j in range(0, t + 1)), comb(N, t))

def delta(n, k, m, S):
    """S: list of edges (pairs of vertex labels). Formula of R498 (i)."""
    M = comb(n, 2); K2 = comb(k, 2); V = sorted({v for e in S for v in e}); v = len(V); s = len(S)
    EY = Fr(0)
    for r in range(0, min(v, k) + 1):
        for W in itertools.combinations(V, r):
            Ws = set(W); eW = sum(1 for (a, b) in S if a in Ws and b in Ws)
            EY += Fr(comb(n - v, k - r), comb(n, k)) * (-1) ** eW * h(M - K2, m - K2, s - eW)
    return EY - h(M, m, s)

SHAPES = {"edge": [(0, 1)], "2-path": [(0, 1), (1, 2)], "2-matching": [(0, 1), (2, 3)], "triangle": [(0, 1), (1, 2), (0, 2)],
          "3-star": [(0, 1), (0, 2), (0, 3)], "4-cycle": [(0, 1), (1, 2), (2, 3), (0, 3)],
          "K4": list(itertools.combinations(range(4), 2))}

def part_A():
    print("A. R498 (i)")
    n, k, m = 6, 3, 5
    pairs = list(itertools.combinations(range(n), 2)); M = len(pairs); K2 = comb(k, 2)
    bad = 0
    for name, S in SHAPES.items():
        Sset = set(S)
        ex = Fr(sum((-1) ** len(Sset & set(G)) for G in itertools.combinations(pairs, m)), comb(M, m))
        ey = Fr(0); cnt = 0
        for K in itertools.combinations(range(n), k):
            EK = set(itertools.combinations(K, 2)); rest = [e for e in pairs if e not in EK]
            for Z in itertools.combinations(rest, m - K2):
                ey += (-1) ** len(Sset & (EK | set(Z))); cnt += 1
        bf = ey / cnt - ex
        if bf != delta(n, k, m, S): bad += 1
    print(f"  brute force n={n} k={k} m={m}, 7 shapes: mismatches {bad}")
    for (n, k) in [(100, 5), (1000, 7)]:
        M = comb(n, 2); m = round(math.exp(-2) * M)
        print(f"  n={n} k={k}: " + ", ".join(f"{nm} {float(delta(n, k, m, S)):+.1e}" for nm, S in SHAPES.items()))

def part_B():
    print("B. R498 (ii): E_X[cl_k] = C(n,k)[m]_K2/[M]_K2")
    for (n, k) in [(40, 4), (1000, 7), (10 ** 6, 14)]:
        M = comb(n, 2); m = round(math.exp(-2) * M); K2 = comb(k, 2)
        lE = sum(math.log((n - i) / (i + 1)) for i in range(k)) + sum(math.log((m - i) / (M - i)) for i in range(K2))
        print(f"  n={n} k={k}: {math.exp(lE):.2e}")

def star(n, k, m, t):
    M = comb(n, 2); K2 = comb(k, 2); tot = Fr(0)
    for c in (0, 1):
        for r in range(0, min(t, k - c) + 1):
            tot += Fr(comb(t, r) * comb(n - t - 1, k - c - r), comb(n, k)) * (-1) ** (c * r) * h(M - K2, m - K2, t - c * r)
    return tot - h(M, m, t)

def part_C():
    print("C. R499 (i): stars")
    n, k, m = 12, 4, 20
    ok = all(star(n, k, m, t) == delta(n, k, m, [(0, i) for i in range(1, t + 1)]) for t in (1, 2, 3, 4, 5))
    print(f"  reduced formula = general formula for t = 1..5 at n=12, k=4, m=20: {ok}")
    for (n, k) in [(10 ** 4, 16), (10 ** 4, 63), (10 ** 6, 63)]:
        M = comb(n, 2); m = round(math.exp(-2) * M)
        print(f"  n={n} k={k}: " + ", ".join(f"t={t}: {float(star(n, k, m, t)):.1e}" for t in (2, 4, 8, 16, 32)))

def part_D():
    import numpy as np
    print("D. R500 (ii): n = 7, k = 3, m = 6, exhaustive")
    n, k, m = 7, 3, 6
    pairs = list(itertools.combinations(range(n), 2)); M = 21
    idx = {p: i for i, p in enumerate(pairs)}
    tri = [(1 << idx[(a, b)]) | (1 << idx[(b, c)]) | (1 << idx[(a, c)]) for a, b, c in itertools.combinations(range(n), 3)]
    D = np.zeros(1 << M); nsl = comb(M, m); nseed = comb(n, k) * comb(M - 3, m - 3)
    tv = 0.0; podd_x = 0; podd_y = 0; free = 0
    for G in itertools.combinations(range(M), m):
        g = sum(1 << i for i in G); T = sum(1 for t in tri if g & t == t)
        d = T / nseed - 1 / nsl; D[g] = d; tv += abs(d)
        if T == 0: free += 1
        if T % 2: podd_x += 1; podd_y += T
    print(f"  slice size {nsl}; TV(X,Y) = {tv/2:.3f}; P_X[T = 0] = {free/nsl:.3f}; triangle-count parity advantage = {abs(podd_y/nseed - podd_x/nsl):.3f}")
    a = D.copy(); hstep = 1
    while hstep < len(a):
        a = a.reshape(-1, 2, hstep); a = np.concatenate((a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]), axis=1).reshape(-1) if False else np.stack((a[:, 0, :] + a[:, 1, :], a[:, 0, :] - a[:, 1, :]), axis=1).reshape(-1)
        hstep *= 2
    a[0] = 0.0
    S = int(np.argmax(np.abs(a)))
    print(f"  best single character: advantage max_S |Delta(S)|/2 = {abs(a[S])/2:.3f}, attained at |S| = {bin(S).count('1')}")

part_A(); part_B(); part_C(); part_D()
