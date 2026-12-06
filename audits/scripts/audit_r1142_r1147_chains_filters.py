"""Audit run 65 (rounds 1142 to 1147). Modes:
  mc1 : Lemma MC1 (ii): mean triangle shift of the step P_i -> N_i (planted k-clique in G(m,p), uniformly random
        degree-preserving switch removing a clique edge ab and a background edge cd, adding ac, bd) and the standard
        deviation of the triangle count; prediction of the auditor: shift = (k-2)(1-p)^2, Var T ~ (m^4/2) p^5 (1-p).
  opt : Lemma MC1 (iii): minimiser of 5 log2(m)/(k-1) + log2(k), and the corrected triangle bound for dense backgrounds.
Usage: python3 audit_r1142_r1147_chains_filters.py mc1|opt
"""
import sys, math
import numpy as np
rng = np.random.default_rng(65)
def planted(m, k, p):
    U = rng.random((m, m)) < p; A = np.triu(U, 1); A = (A | A.T)
    A[:k, :k] = True; A[np.arange(m), np.arange(m)] = False
    return A
def shift(m, k, p):
    A = planted(m, k, p); a, b = 0, 1
    while True:
        c, d = rng.integers(k, m, 2)
        if c != d and A[c, d] and not A[a, c] and not A[b, d]: break
    Ai = A.astype(np.int64)
    lost = Ai[a] @ Ai[b] + Ai[c] @ Ai[d]
    B = Ai.copy()
    for (u, v, val) in [(a, b, 0), (c, d, 0), (a, c, 1), (b, d, 1)]: B[u, v] = B[v, u] = val
    gained = B[a] @ B[c] + B[b] @ B[d]
    return lost - gained          # T(P_i) - T(N_i)
def tri(m, p):
    U = rng.random((m, m)) < p; A = np.triu(U, 1); A = (A | A.T).astype(np.float64)
    return np.trace(A @ A @ A) / 6
if sys.argv[1] == 'mc1':
    for (m, k, p, R) in [(300, 12, 0.2, 6000), (300, 12, 0.5, 6000), (300, 12, 0.7, 6000), (300, 30, 0.9, 6000)]:
        s = np.array([shift(m, k, p) for _ in range(R)])
        print(f"m={m} k={k} p={p}: mean shift {s.mean():.2f} +- {s.std()/math.sqrt(R):.2f}; (k-2)(1-p)^2 = {(k-2)*(1-p)**2:.2f}; k-2 = {k-2}; sd of shift {s.std():.1f}", flush=True)
    for (m, p, R) in [(200, 0.5, 400), (200, 0.9, 400)]:
        t = np.array([tri(m, p) for _ in range(R)])
        print(f"m={m} p={p}: sd(T) = {t.std():.0f}; sqrt(m^4 p^5 (1-p)/2) = {math.sqrt(m**4*p**5*(1-p)/2):.0f}; m^2 p^2.5 = {m*m*p**2.5:.0f}")
if sys.argv[1] == 'opt':
    for lm in [20, 40, 80, 160, 1000]:   # log2 m
        f = lambda k: 5*lm/(k-1) + math.log2(k)
        kb = min(range(3, 200000), key=f)
        ka = lm/math.log2(lm)
        print(f"log2 m={lm}: argmin k = {kb} (5 ln m = {5*lm*math.log(2):.0f}), min = {f(kb):.2f}; at k = log m/log log m = {ka:.1f}: {f(max(3,ka)):.2f}; log2 log2 m = {math.log2(lm):.2f}")
    print("dense backgrounds, p = m^(-2/(k-1)), corrected deficit log2(k (1-p)^1.5 p^-2.5) (0 if negative):")
    for lm in [40, 1000]:
        for e in [1, 2, 3, 4]:
            k = (lm*math.log(2))**e; p = 2**(-2*lm/(k-1))
            print(f"  log2 m={lm}, k=(ln m)^{e}={k:.0f}: p={p:.4f}, MC1 formula {5*lm/(k-1)+math.log2(k):.1f}, corrected {max(0.0, math.log2(k*(1-p)**1.5/p**2.5)):.1f}")
# ---------------------------------------------------------------------------------------------------------------
#  ts  : Section 6 of MILESTONE_B_FILTERS_CLAUDE.md. Independent construction of the Tseitin-Karp graphs K(B, c);
#        checks m, degree 4N - 10, equal edge counts, clique number on small bases; then a POLYNOMIAL-TIME decoder
#        (codegrees in the complement -> constraint classes -> pair partitions -> parity) run on random relabellings
#        with no access to the labelling. It separates K(B, even) from K(B, odd) on every sample; together with
#        the equal edge counts (one slice) this gives a poly-size MONOTONE separator (slice replacement of negated
#        inputs by thresholds), i.e. d_s(P, N) = 1: Lemma OBS applies and C1147 has a negative answer.
import itertools, random
def karp(Badj, c):
    """Badj: dict v -> sorted list of 3 neighbours; c: dict v -> 0/1. Returns (n, adjacency sets) of K(B, c)."""
    verts = []
    for v in Badj:
        for a in itertools.product((0, 1), repeat=3):
            if sum(a) % 2 == c[v]: verts.append((v, dict(zip(Badj[v], a))))
    n = len(verts); adj = [set() for _ in range(n)]
    for i in range(n):
        v, a = verts[i]
        for j in range(i):
            w, b = verts[j]
            if v == w: continue
            if w in a and a[w] != b[v]: continue      # shared edge variable vw, disagreement
            adj[i].add(j); adj[j].add(i)
    return n, adj
def relabel(n, adj, rnd):
    perm = list(range(n)); rnd.shuffle(perm)
    out = [set() for _ in range(n)]
    for i in range(n):
        out[perm[i]] = {perm[j] for j in adj[i]}
    return out
def decode(n, adj):
    """Parity of the Tseitin charge from an unlabelled copy (B triangle-free, connected, cubic)."""
    H = [set(range(n)) - adj[i] - {i} for i in range(n)]                 # complement, degree 9
    cls = {}; classes = []
    for x in range(n):
        if x in cls: continue
        C = [x] + [y for y in H[x] if len(H[x] & H[y]) == 4]             # same class: codegree 4; else 2
        assert len(C) == 4
        for y in C: cls[y] = len(classes)
        classes.append(C)
    lab = {}                                                              # (vertex, other class) -> bit
    for ci, C in enumerate(classes):
        nb = sorted({cls[y] for x in C for y in H[x]} - {ci})
        assert len(nb) == 3
        for cj in nb:
            if ci > cj: continue
            D = classes[cj]
            x0 = C[0]; A0 = [x for x in C if (H[x] & set(D)) == (H[x0] & set(D))]   # pair of x0
            assert len(A0) == 2
            for x in C: lab[(x, cj)] = 0 if x in A0 else 1
            for y in D: lab[(y, ci)] = 0 if not (H[y] & set(A0)) else 1    # compatible = non-adjacent in H
    tot = 0
    for ci, C in enumerate(classes):
        nb = sorted({cls[y] for x in C for y in H[x]} - {ci})
        par = {sum(lab[(x, cj)] for cj in nb) % 2 for x in C}
        assert len(par) == 1
        tot ^= par.pop()
    return tot
def random_cubic_trianglefree(N, rnd):
    while True:
        pts = [v for v in range(N) for _ in range(3)]; rnd.shuffle(pts)
        E = set(); ok = True
        for i in range(0, 3*N, 2):
            u, v = pts[i], pts[i+1]
            if u == v or (min(u, v), max(u, v)) in E: ok = False; break
            E.add((min(u, v), max(u, v)))
        if not ok: continue
        adjB = {v: [] for v in range(N)}
        for u, v in E: adjB[u].append(v); adjB[v].append(u)
        if any(set(adjB[u]) & set(adjB[v]) for u, v in E): continue
        seen = {0}; st = [0]
        while st:
            u = st.pop()
            for v in adjB[u]:
                if v not in seen: seen.add(v); st.append(v)
        if len(seen) == N: return {v: sorted(adjB[v]) for v in adjB}
def clique_number(n, adj):
    best = 0
    def rec(R, P):
        nonlocal best
        if R > best: best = R
        if R + len(P) <= best: return
        for v in sorted(P):
            rec(R + 1, P & adj[v]); P = P - {v}
    rec(0, set(range(n))); return best
if sys.argv[1] == 'ts':
    rnd = random.Random(1147)
    K33 = {v: ([3, 4, 5] if v < 3 else [0, 1, 2]) for v in range(6)}
    pet = {i: sorted([(i+1) % 5, (i-1) % 5, i+5]) for i in range(5)}
    pet.update({i+5: sorted([i, (i+2) % 5 + 5, (i-2) % 5 + 5]) for i in range(5)})
    bases = [('K3,3', K33), ('Petersen', pet)] + [(f'random cubic N={N}', random_cubic_trianglefree(N, rnd)) for N in (12, 20, 30)]
    for name, B in bases:
        N = len(B); res = []
        for par in (0, 1):
            good = 0
            for t in range(6):
                c = {v: rnd.randint(0, 1) for v in B}
                if sum(c.values()) % 2 != par: c[0] ^= 1
                n, adj = karp(B, c)
                assert n == 4*N and all(len(a) == 4*N - 10 for a in adj)
                good += decode(n, relabel(n, adj, rnd)) == par
            res.append(good)
        cl = ''
        if N <= 10:
            c = {v: 0 for v in B}; n, adj = karp(B, c); w0 = clique_number(n, adj)
            c[0] = 1; n, adj = karp(B, c); cl = f'; clique numbers {w0} / {clique_number(n, adj)}'
        print(f"{name}: m={4*N}, degree {4*N-10}, edges {2*N*(4*N-10)} in both; decoder correct on {res[0]}/6 even, {res[1]}/6 odd relabelled copies{cl}", flush=True)
