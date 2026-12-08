#!/usr/bin/env python3
"""Auditor (run 117, second unit): Section 379 (R558 JUNTA-VDC), exact tests on toy instances.
T1  heterogeneous bias bound: |E_mu[(-1)^Q]| <= (1 - 2 p_min^2)^(rank/2) for quadratic forms with linear part under a
    product measure with biases p_v <= 1/2 (379.3).
T2  heterogeneous domination: rank(A_S)/2 >=_st Bin(r, q_min^2) when v enters S with probability q_v >= q_min.
T3  the chain of 379.2 on random cubics P (+ quadratic part) with arbitrary planted sets E(K):
    (a) (E_x[(-1)^P F])^2 = E_h E_(K,K') E_(mu_h)[(-1)^(D_h P) phi]            (identity)
    (b) each term <= E|phi| * beta(h, J),  J = J_K u J_K'                       (conditioning)
    (c) beta(h, J) <= (1 - 2 p_*^2)^((rank(D_h P)/2 - |J|)_+)                   (rank bound)
    (d) |phi| <= 4 for c in [-1, 1], hence (E_x[(-1)^P F])^2 <= 4 E_h max_J (...)
usage: python3 audit_r1515_junta_vdc.py [seed]"""
import sys, random, itertools
from math import comb
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1515)
def rank2(rows):
    rows = list(rows); r = 0
    while rows:
        p = rows.pop()
        if p:
            r += 1; lb = p & -p
            rows = [x ^ p if x & lb else x for x in rows]
    return r
def par(x): return bin(x).count("1") & 1
EPS = 1e-12
# ---- T1
bad = tot = 0
for _ in range(400):
    n = rng.randint(3, 9)
    rows = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.4: rows[i] |= 1 << j; rows[j] |= 1 << i
    lin = rng.getrandbits(n)
    pv = [rng.choice([0.5, 0.5, 0.02391, rng.uniform(0.01, 0.5)]) for _ in range(n)]
    E = 0.0
    for x in range(1 << n):
        w = 1.0
        for v in range(n): w *= pv[v] if x >> v & 1 else 1 - pv[v]
        qv = par(x & lin)
        for i in range(n):
            if x >> i & 1: qv ^= par(rows[i] & x & ((1 << i) - 1))
        E += -w if qv else w
    r = rank2(rows); tot += 1
    if abs(E) > (1 - 2 * min(pv) ** 2) ** (r / 2) + EPS: bad += 1
print("T1 heterogeneous bias bound: %d violations in %d forms" % (bad, tot))
# ---- T1b: conditional version used in (c), non-vacuous: beta(J) <= (1 - 2 p_min^2)^((rank/2 - |J|)_+)
bad = tot = nonvac = 0
for _ in range(300):
    n = rng.randint(6, 10)
    rows = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.5: rows[i] |= 1 << j; rows[j] |= 1 << i
    lin = rng.getrandbits(n); pst = rng.choice([0.02391, 0.2, 0.35, 0.5])
    pv = [rng.choice([0.5, pst]) for _ in range(n)]
    J = sum(1 << v for v in rng.sample(range(n), rng.randint(1, 3))); nJ = bin(J).count("1")
    num = {}; den = {}
    for x in range(1 << n):
        w = 1.0
        for v in range(n): w *= pv[v] if x >> v & 1 else 1 - pv[v]
        qv = par(x & lin)
        for i in range(n):
            if x >> i & 1: qv ^= par(rows[i] & x & ((1 << i) - 1))
        num[x & J] = num.get(x & J, 0.0) + (-w if qv else w); den[x & J] = den.get(x & J, 0.0) + w
    beta = max(abs(num[k]) / den[k] for k in num)
    r = rank2(rows) // 2; tot += 1; nonvac += r > nJ
    if beta > (1 - 2 * min(pv) ** 2) ** max(r - nJ, 0) + EPS: bad += 1
print("T1b conditional bias bound: %d violations in %d cases (%d with positive exponent)" % (bad, tot, nonvac))
# ---- T2
bad = tot = 0
for _ in range(300):
    n = rng.randint(3, 8)
    rows = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < 0.45: rows[i] |= 1 << j; rows[j] |= 1 << i
    qv = [rng.choice([1.0, rng.uniform(0.05, 1.0)]) for _ in range(n)]
    r = rank2(rows) // 2; qm = min(qv) ** 2
    dist = [0.0] * (n // 2 + 1)
    for S in range(1 << n):
        w = 1.0
        for v in range(n): w *= qv[v] if S >> v & 1 else 1 - qv[v]
        dist[rank2([rows[i] & S for i in range(n) if S >> i & 1]) // 2] += w
    for j in range(1, r + 1):
        tot += 1
        if sum(dist[j:]) < sum(comb(r, i) * qm ** i * (1 - qm) ** (r - i) for i in range(j, r + 1)) - EPS: bad += 1
print("T2 heterogeneous domination: %d violations in %d tail comparisons" % (bad, tot))
# ---- T3
def run(N, p, nK, c):
    s = 2 * p * (1 - p); ps = p * p / (p * p + (1 - p) ** 2); base = 1 - 2 * ps * ps
    tri = [m for m in itertools.combinations(range(N), 3) if rng.random() < 0.35]
    quad = [m for m in itertools.combinations(range(N), 2) if rng.random() < 0.3]
    masks = [sum(1 << v for v in m) for m in tri + quad]
    P = [sum(1 for m in masks if x & m == m) & 1 for x in range(1 << N)]
    EK = [sum(1 << v for v in rng.sample(range(N), rng.randint(1, 2))) for _ in range(nK)]
    JK = []
    for e in EK:
        J = 0
        for m in masks:
            if m & e: J |= m
        JK.append(J)
    g = [[1 - 2 * (P[x | e] ^ P[x]) for x in range(1 << N)] for e in EK]
    wx = [p ** bin(x).count("1") * (1 - p) ** (N - bin(x).count("1")) for x in range(1 << N)]
    F = [sum(g[k][x] for k in range(nK)) / nK - c for x in range(1 << N)]
    lhs = sum(wx[x] * (1 - 2 * P[x]) * F[x] for x in range(1 << N)) ** 2
    tot = 0.0; final = 0.0; vb = vc = 0; maxphi = 0.0
    for h in range(1 << N):
        wh = s ** bin(h).count("1") * (1 - s) ** (N - bin(h).count("1"))
        mu = []
        for x in range(1 << N):
            w = 1.0
            for v in range(N):
                if h >> v & 1: w *= 0.5
                else: w *= ps if x >> v & 1 else 1 - ps
            mu.append(w)
        sgn = [1 - 2 * (P[x] ^ P[x ^ h]) for x in range(1 << N)]
        rows = [0] * N
        for (a, b, d) in tri:
            for (l, u, v) in ((a, b, d), (b, a, d), (d, a, b)):
                if h >> l & 1: rows[u] ^= 1 << v; rows[v] ^= 1 << u
        rk = rank2(rows) // 2
        worst = 0.0
        for k in range(nK):
            for k2 in range(nK):
                J = JK[k] | JK[k2]; nJ = bin(J).count("1")
                term = absphi = 0.0; num = {}; den = {}
                for x in range(1 << N):
                    phi = (g[k][x] - c) * (g[k2][x ^ h] - c)
                    maxphi = max(maxphi, abs(phi))
                    term += mu[x] * sgn[x] * phi; absphi += mu[x] * abs(phi)
                    key = x & J
                    num[key] = num.get(key, 0.0) + mu[x] * sgn[x]; den[key] = den.get(key, 0.0) + mu[x]
                beta = max(abs(num[key]) / den[key] for key in num)
                if term > absphi * beta + EPS: vb += 1
                bound = base ** max(rk - nJ, 0)
                if beta > bound + EPS: vc += 1
                worst = max(worst, bound)
                tot += wh * term / nK ** 2
        final += wh * worst
    return lhs, tot, 4 * final, vb, vc, maxphi
for (N, p, nK, c) in ((7, 0.3, 3, 1.0), (7, 0.1353, 3, 1.0), (8, 0.4, 2, 0.3), (8, 0.25, 2, -1.0)):
    lhs, tot, fin, vb, vc, mp = run(N, p, nK, c)
    print("T3 N=%d p=%.4f c=%.1f: lhs=%.6g identity rhs=%.6g |diff|=%.1e; violations (b) %d (c) %d; max|phi|=%.3f; 4 E_h bound=%.4f %s"
          % (N, p, c, lhs, tot, abs(lhs - tot), vb, vc, mp, fin, "OK" if lhs <= fin + EPS else "VIOLATED"))
