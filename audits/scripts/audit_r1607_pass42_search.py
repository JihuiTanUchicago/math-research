#!/usr/bin/env python3
"""Audit pass 42 (run 204): independent local search for min arank^(0.9)/arank at N = 4 (Section 472, R649).
Float arithmetic (ratios are compared at 1e-9); python3 standard library. Usage: python3 <this> [restarts] [seed]"""
import random, sys, math, itertools
N = 4
def rank_rows(rows):
    rows = list(rows); rk = 0
    while rows:
        piv = rows.pop()
        if piv:
            rk += 1; low = piv & -piv
            rows = [x ^ piv if x & low else x for x in rows]
    return rk
SUB = [[x for x in range(1 << N) if x & ~S == 0] for S in range(1 << N)]
W = [0.9 ** bin(S).count("1") * 0.1 ** (N - bin(S).count("1")) for S in range(1 << N)]
def ratio(sl):
    # sl[i][j] = bitmask over k
    rkx = {}
    f = 0.0; full = None
    for S in range(1 << N):
        tot = 0.0
        for x in SUB[S]:
            rows = [0] * N
            for i in range(N):
                if (x >> i) & 1:
                    for j in range(N): rows[j] ^= sl[i][j]
            tot += 2.0 ** -rank_rows([rows[j] & S for j in range(N) if (S >> j) & 1])
        b = tot / len(SUB[S])
        f += W[S] * b
        if S == (1 << N) - 1: full = b
    if full > 1 - 1e-12: return None, 0.0
    return math.log(f) / math.log(full), -math.log2(full)
restarts = int(sys.argv[1]) if len(sys.argv) > 1 else 40
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 472)
best = (9.0, None, 0)
hist = []
for rs in range(restarts):
    dens = random.choice((0.05, 0.1, 0.2, 0.4))
    sl = [[sum((random.random() < dens) << k for k in range(N)) for j in range(N)] for i in range(N)]
    r, a = ratio(sl)
    if r is None: continue
    improved = True
    while improved:
        improved = False
        moves = list(itertools.product(range(N), repeat=3)); random.shuffle(moves)
        for (i, j, k) in moves:
            sl[i][j] ^= 1 << k
            r2, a2 = ratio(sl)
            if r2 is not None and r2 < r - 1e-9:
                r, a = r2, a2; improved = True
            else:
                sl[i][j] ^= 1 << k
    hist.append(round(r, 3))
    if r < best[0] - 1e-9:
        best = (r, [row[:] for row in sl], a)
mons = [(i, j, k) for i in range(N) for j in range(N) for k in range(N) if (best[1][i][j] >> k) & 1]
print("restarts %d: local minima (rounded) %s" % (len(hist), sorted(set(hist))))
print("best ratio arank^(0.9)/arank = %.4f, arank %.3f, %d monomials x_i y_j z_k: %s" % (best[0], best[2], len(mons), mons))
