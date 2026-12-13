#!/usr/bin/env python3
"""Audit pass 35 (run 199, third part): Lemma INTERP (R508, Section 326) and conjecture C1381, independent program.
g(q) = ln f(A,q) / (r ln(1 - q^2/2)), f(A,q) = E_S[2^(-rank(A_S)/2)].
All 32767 nonempty labelled graphs on 6 vertices:
  (a) sign of the analytic derivative: D(q) = (f'/f) ln t + (ln f) q/t, t = 1 - q^2/2 (g' = D/(r ln^2 t)), at q = i/100,
      i = 1..100 (the author's grid has 20 points and uses differences);
  (b) g > 1 on (0,1) except for matchings, where g = 1 identically (the section says 'min g = 1, attained only at q = 1'
      for all graphs of nonzero rank);
  (c) example row C5 at q = 0.1, 0.25, 0.27, 0.5, 0.8, 1;
  (d) endpoint derivative (auditor): g'(1) = -(2r - d)/(r ln 2), d = number of vertices whose deletion lowers the rank
      (d <= 2r because the unit vectors e_w of such vertices are independent elements of col(A)); compared with D(1).
"""
import math
from itertools import combinations
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        x = rows.pop()
        if x:
            r += 1; lb = x & -x
            rows = [y ^ x if y & lb else y for y in rows]
    return r
def H_of(adj, N):
    H = [0.0] * (N + 1)
    for S in range(1 << N):
        rk = rank2([adj[u] & S for u in range(N) if S >> u & 1])
        H[bin(S).count("1")] += 2.0 ** (-(rk // 2))
    return H, rank2(adj) // 2
def fdf(H, N, q):
    f = df = 0.0
    for s, h in enumerate(H):
        w = q ** s * (1 - q) ** (N - s)
        dw = (s * q ** (s - 1) * (1 - q) ** (N - s) if s else 0.0) - ((N - s) * q ** s * (1 - q) ** (N - s - 1) if s < N else 0.0)
        f += h * w; df += h * dw
    return f, df
N = 6; pairs = list(combinations(range(N), 2)); grid = [i / 100 for i in range(1, 101)]
worstD = -1e9; worst = None; end_dev = 0.0; n_flat = 0; dmax_viol = 0; nonmatch_min = 9.0; nm = 0; match_dev = 0.0; viol = 0
for g in range(1, 1 << len(pairs)):
    adj = [0] * N
    for i, (u, v) in enumerate(pairs):
        if g >> i & 1: adj[u] |= 1 << v; adj[v] |= 1 << u
    H, r = H_of(adj, N)
    ismatch = all(bin(a).count("1") <= 1 for a in adj)
    full = (1 << N) - 1
    d = sum(1 for w in range(N) if rank2([adj[u] & (full ^ (1 << w)) for u in range(N) if u != w]) < 2 * r)
    f1, df1 = fdf(H, N, 1.0)
    D1 = (df1 / f1) * math.log(0.5) + math.log(f1) * 2
    end_dev = max(end_dev, abs(D1 / (r * math.log(0.5) ** 2) + (2 * r - d) / (r * math.log(2))))
    n_flat += (d == 2 * r); dmax_viol += (d > 2 * r)
    for q in grid:
        f, df = fdf(H, N, q); t = 1 - q * q / 2; lt = math.log(t); lf = math.log(f)
        D = (df / f) * lt + lf * q / t
        rel = D / (abs(df / f * lt) + abs(lf * q / t))
        gv = lf / (r * lt)
        if ismatch: match_dev = max(match_dev, abs(gv - 1))
        else:
            if q < 1: nonmatch_min = min(nonmatch_min, gv)
            if rel > worstD: worstD, worst = rel, (g, q)
            if rel > 1e-9: viol += 1
    nm += ismatch
print("graphs:", (1 << len(pairs)) - 1, " matchings:", nm)
print("(a) non-matchings: points with D > 0 (relative 1e-9):", viol, " largest relative D: %.3e at graph %d, q = %.2f" % (worstD, worst[0], worst[1]))
print("(b) matchings: max |g - 1| = %.2e ; non-matchings: min g on q <= 0.99 = %.6f" % (match_dev, nonmatch_min))
adj = [0] * 5
for i in range(5):
    j = (i + 1) % 5; adj[i] |= 1 << j; adj[j] |= 1 << i
H, r = H_of(adj, 5)
print("(c) C5:", ["%.2f" % (math.log(fdf(H, 5, q)[0]) / (r * math.log(1 - q * q / 2))) for q in (0.1, 0.25, 0.27, 0.5, 0.8, 1.0)])
print("(d) max |g'(1) + (2r - d)/(r ln 2)| = %.2e ; graphs with d > 2r: %d ; graphs with g'(1) = 0 (d = 2r): %d" % (end_dev, dmax_viol, n_flat))
