#!/usr/bin/env python3
"""Audit run 135: independent exact checks for MILESTONE_B_FILTERS Section 514 (R690).
Standard library only, a few seconds.  python3 audits/scripts/audit_r690_oddgraph.py"""
import random, itertools, math, cmath
random.seed(1351)
fails = 0
def check(name, ok, n):
    global fails
    print("%-66s cases %6d  failures %d" % (name, n, n - ok)); fails += n - ok
def rank(rows):
    rows = [r for r in rows if r]; rk = 0
    while rows:
        p = rows.pop(); rk += 1; lb = p & -p
        rows = [r ^ p if r & lb else r for r in rows]; rows = [r for r in rows if r]
    return rk
def par(x): return bin(x).count('1') & 1
def biasL(adj, N):
    """E_h 2^(-rank L_h), L_h = A D_h + D_h A + D_(Ah); adj[e] = bitmask of neighbours."""
    tot = 0.0
    for h in range(1 << N):
        rows = []
        for e in range(N):
            r = adj[e] & h                      # (A D_h)[e, .]
            if h >> e & 1: r ^= adj[e]          # (D_h A)[e, .]
            if par(adj[e] & h): r ^= 1 << e     # D_(Ah)
            rows.append(r)
        tot += 2.0 ** -rank(rows)
    return tot / (1 << N)
def TQ(adj, N, h, g, k):
    s = 0
    for e in range(N):
        for f in range(N):
            if e != f and adj[e] >> f & 1:
                he, ge, ke = h >> e & 1, g >> e & 1, k >> e & 1
                s ^= (he & ge & (k >> f & 1)) ^ (he & ke & (g >> f & 1)) ^ (ge & ke & (h >> f & 1))
    return s
def graph(N, edges):
    adj = [0] * N
    for e, f in edges: adj[e] |= 1 << f; adj[f] |= 1 << e
    return adj
def tau(N, edges):
    for s in range(N + 1):
        for C in itertools.combinations(range(N), s):
            if all(e in C or f in C for e, f in edges): return s
def nu(N, edges):
    best = 0
    def rec(i, used, m):
        nonlocal best
        best = max(best, m)
        for j in range(i, len(edges)):
            e, f = edges[j]
            if not (used >> e & 1) and not (used >> f & 1): rec(j + 1, used | 1 << e | 1 << f, m + 1)
    rec(0, 0, 0); return best

# G1: formula (i) against the direct trilinear bias, N = 3, 4
ok = n = 0
for _ in range(10):
    N = random.choice([3, 4]); ed = [p for p in itertools.combinations(range(N), 2) if random.random() < .6]
    adj = graph(N, ed)
    s = sum(1 - 2 * TQ(adj, N, h, g, k) for h in range(1 << N) for g in range(1 << N) for k in range(1 << N))
    n += 1; ok += abs(s / 8 ** N - biasL(adj, N)) < 1e-12
check("G1 bias(T_Q) = E_h 2^(-rank L_h)", ok, n)

# G2: arank <= 3 tau; record arank/nu
ok = n = 0; ratios = []
fam = []
for N in (4, 6, 8):
    fam += [("star", N, [(0, i) for i in range(1, N)]), ("matching", N, [(2 * i, 2 * i + 1) for i in range(N // 2)]),
            ("clique", N, list(itertools.combinations(range(N), 2))), ("cycle", N, [(i, (i + 1) % N) for i in range(N)])]
for _ in range(14):
    N = random.randint(4, 8); fam.append(("random", N, [p for p in itertools.combinations(range(N), 2) if random.random() < random.choice([.2, .4, .7])]))
for name, N, ed in fam:
    if not ed: continue
    ar = -math.log2(biasL(graph(N, ed), N)); t = tau(N, ed); m = nu(N, ed)
    n += 1; ok += ar <= 3 * t + 1e-9
    ratios.append((round(ar / m, 3), name, N))
    if name != "random": print("   %-8s N %d nu %d tau %d arank %.3f" % (name, N, m, t, ar))
check("G2 arank(T_Q) <= 3 tau(G)", ok, n)
print("   arank/nu: min", min(ratios), "max", max(ratios))

# G3: (iv) |E i^L (-1)^B|^2 <= 2^(-rank(A_B + diag(c mod 2))), and equality up to the phase sum
ok = n = 0
for _ in range(40):
    N = random.choice([3, 4, 5, 6, 7])
    c = [random.randrange(4) for _ in range(N)]
    bq = [p for p in itertools.combinations(range(N), 2) if random.random() < .4]
    bl = [random.randrange(2) for _ in range(N)]
    tot = 0j
    for x in range(1 << N):
        L = sum(c[e] for e in range(N) if x >> e & 1)
        B = sum(1 for e, f in bq if x >> e & 1 and x >> f & 1) + sum(bl[e] for e in range(N) if x >> e & 1)
        tot += 1j ** (L % 4) * (-1) ** (B & 1)
    adj = graph(N, bq); M = [adj[e] | ((c[e] & 1) << e) for e in range(N)]
    n += 1; ok += abs(tot / (1 << N)) ** 2 <= 2.0 ** -rank(M) + 1e-12
check("G3 |E i^L (-1)^B|^2 <= 2^(-rank(A_B + diag c))", ok, n)

# G4: a rank-r matrix has rows I, columns J (|I| = |J| = r) nonsingular; R = I u J has rank M[R, R] >= r
ok = n = 0
for _ in range(300):
    N = random.randint(3, 8); adj = graph(N, [p for p in itertools.combinations(range(N), 2) if random.random() < .4])
    M = [adj[e] | (random.randrange(2) << e) for e in range(N)]; r = rank(M)
    best = N + 1
    for s in range(0, min(2 * r, N) + 1):
        if any(rank([sum(((M[e] >> f) & 1) << i for i, f in enumerate(R)) for e in R]) >= r for R in itertools.combinations(range(N), s)):
            best = s; break
    n += 1; ok += best <= 2 * r
check("G4 some R with |R| <= 2 rank M has rank M[R,R] = rank M", ok, n)
print("total failures:", fails)

# G5 (added in the same run): cliques K_N for large N by symmetry (rank L_h depends on |h| only)
print("G5 arank(T_Q) for the clique K_N (odd graph complete), nu = floor(N/2):")
for N in (8, 9, 12, 16, 17, 24, 32, 33, 48, 64):
    adj = [((1 << N) - 1) ^ (1 << e) for e in range(N)]
    tot = 0.0
    for w in range(N + 1):
        h = (1 << w) - 1; rows = []
        for e in range(N):
            r = adj[e] & h
            if h >> e & 1: r ^= adj[e]
            if par(adj[e] & h): r ^= 1 << e
            rows.append(r)
        tot += math.comb(N, w) * 2.0 ** -rank(rows)
    print("   N %2d  arank %.4f  arank/nu %.4f" % (N, -math.log2(tot / 2 ** N), -math.log2(tot / 2 ** N) / (N // 2)))
