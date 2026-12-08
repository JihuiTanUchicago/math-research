#!/usr/bin/env python3
"""Second AI audit, run 107: Sections 289-292 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R471 DENSE, R472 SHAPE, R473 CORE, R474 ONE). Standard library only. Independent of experiments/s41/."""
import math, itertools, random
from math import comb, log10, lgamma, log
L10 = math.log(10)
def lC(n, k): return (lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)) / L10 if n < 10**15 else \
    (sum(log(n - i) for i in range(k)) - lgamma(k + 1)) / L10
def lff(n, j): return sum(log10(n - i) for i in range(j))

print("== A. threshold density and SHAPE table (R472 (iii)) ==")
for bits, k in ((64, 44), (256, 177), (1024, 710)):
    n = 2**bits; E = comb(k, 2); lp = -lC(n, k) / E; p = 10**lp
    print(f"n=2^{bits} k={k} p={p:.4f} p^-1 (log10)={-lp:.3f}  2 = ln-ratio check: ln(1/p)={-lp*L10:.3f}")
    # true copy counts
    mu1 = lC(n, k) + log10(E) + lp * (E - 1)
    mu3 = lC(n, k) + log10(k * comb(k - 1, 3)) + lp * (E - 3)
    mu1_author = lC(n, k) + log10(k - 1) + lp * (E - 1)
    mu3_author = lC(n, k) + log10(comb(k - 1, 3)) + lp * (E - 3)
    print(f"  K_k-1 edge: log10 mu true {mu1:.2f} (author's count C(k-1,1): {mu1_author:.2f}); R = p: {lp:.2f}")
    print(f"  K_k-3 edges at a vertex: true {mu3:.2f} (author's C(k-1,3): {mu3_author:.2f}); R = p^3: {3*lp:.2f}")
    j = k - 1; muj = lC(n, j) + lp * comb(j, 2)
    print(f"  K_(k-1): mu {muj:.2f}  R main term {lff(k, j) - lff(n, j) - lp*comb(j,2):.2f}")
    j = k // 2; muj = lC(n, j) + lp * comb(j, 2)
    print(f"  K_(k/2): mu {muj:.2f}  R main term {lff(k, j) - lff(n, j) - lp*comb(j,2):.2f}")
    print(f"  pendant deg 2: mu {lC(n,k) + log10(n-k) + log10(E) + lp*(E+2):.2f}")
    if bits <= 256:
        # counterexample to 'R_F >= n^(-o(1)) only for near-cliques': complete (k/2)-partite graph, parts of size s
        for s in (4, 5, 6, 8):
            t = k // 2
            # S = two vertices in each part: C(s,2)^t sets, each = K with prob 1/C(n,k); e_F(S) = E - t
            lowR = t * log10(comb(s, 2)) - lC(n, k) - lp * (E - t)
            edges = comb(t, 2) * s * s
            lcopies = lff(n, t * s) - t * lgamma(s + 1) / L10 - lgamma(t + 1) / L10
            print(f"  K_({s} x {t}) [min non-edges on any k-set = {t}]: log10 R_F >= {lowR:.2f}; "
                  f"log10 mu(all copies) = {lcopies + lp*edges:.1f}")
    # CORE table
    d0 = [log10(comb(k, j)) + lC(n - k, k - j) - lC(n, k) - lp * comb(j, 2) for j in range(2, k)]
    m = max(d0); tot = m + log10(sum(10**(x - m) for x in d0))
    print(f"  CORE: log10 Delta0/mu0^2 = {tot:.2f} (largest term j = {2 + d0.index(m)}: {m:.2f})")
    mus = [lC(n, k) + log10(comb(E, d)) + lp * (E - d) + d * log10(1 - p) for d in (0, 1, 2)]
    print("  log10 mu_d (exactly d missing):", " / ".join(f"{x:.2f}" for x in mus))
    mu = 10**mus[1]; r = 10**tot
    print(f"  d=1: correct second moment 1/(1 + 1/mu + Delta/mu^2) = {1/(1 + 1/mu + r):.6f};"
          f" formula of (ii) mu^2/(mu + Delta) = {mu/(1 + r*mu):.1f}  (> 1: not a probability bound)")

print("== B. brute force of SHAPE (i), (ii) on 5 vertices, k = 3 ==")
n, k = 5, 3
V = range(n); edges = list(itertools.combinations(V, 2)); eid = {e: i for i, e in enumerate(edges)}
def mask(es): return sum(1 << eid[tuple(sorted(e))] for e in es)
Ks = [mask(itertools.combinations(K, 2)) for K in itertools.combinations(V, k)]
rnd = random.Random(7); worst_i = worst_ii = 0.0
for trial in range(300):
    p = rnd.choice((0.2, 0.35, 0.5))
    terms = set()
    for _ in range(rnd.randint(1, 5)):
        terms.add(sum(1 << i for i in rnd.sample(range(10), rnd.randint(2, 5))))
    mins = [F for F in terms if not any(G != F and G & F == G for G in terms)]
    f = lambda x: any(x & F == F for F in mins)
    PX = PY = 0.0
    for x in range(1 << 10):
        w = p**bin(x).count("1") * (1 - p)**(10 - bin(x).count("1"))
        if f(x): PX += w
        PY += w * sum(f(x | K) for K in Ks) / len(Ks)
    bound = sum(p**bin(F).count("1") * (sum(p**(-bin(F & K).count("1")) for K in Ks) / len(Ks) - 1) for F in mins)
    mu = sum(p**bin(F).count("1") for F in mins)
    Delta = sum(p**bin(F | G).count("1") for F in mins for G in mins if F != G and F & G)
    worst_i = max(worst_i, (PY - PX) - bound); worst_ii = max(worst_ii, (1 - PX) - math.exp(-mu + Delta / 2))
print(f"300 random monotone DNFs: max(adv - sum_F p^|F| R_F) = {worst_i:.2e} (<= 0 expected); "
      f"max(beta - exp(-mu + Delta/2)) = {worst_ii:.2e} (<= 0 expected)")

print("== C. CORE (ii): second moment on 6 vertices, k = 3, events E_V^(1) ==")
n, k = 6, 3
V = range(n); edges = list(itertools.combinations(V, 2)); eid = {e: i for i, e in enumerate(edges)}; M = len(edges)
tri = [(set(T), mask(itertools.combinations(T, 2))) for T in itertools.combinations(V, k)]
for p in (0.1, 0.3, 0.5):
    some = 0.0; mu = 0.0; D = 0.0; D_all = 0.0
    for x in range(1 << M):
        c = bin(x).count("1"); w = p**c * (1 - p)**(M - c)
        on = [i for i, (_, m) in enumerate(tri) if bin(x & m).count("1") >= 2]
        if on: some += w
        mu += w * len(on)
        for a in on:
            for b in on:
                if a != b:
                    D_all += w
                    if len(tri[a][0] & tri[b][0]) >= 2: D += w
    print(f"p={p}: exact P[some]={some:.4f}  mu={mu:.3f}  Delta(dep. pairs)={D:.3f}  "
          f"stated mu^2/(mu+Delta)={mu*mu/(mu+D):.4f}  correct mu^2/(mu+all pairs)={mu*mu/(mu+D_all):.4f}")

print("== D. ONE (ii), (iii): exact P[small] against sum_v p^deg_H(v) ==")
def exact_small(t1, t2, L2, p):
    H = sorted(set(itertools.combinations(sorted(t1), 2)) | set(itertools.combinations(sorted(t2), 2)))
    W = set(t1) | set(t2); tot = 0.0
    for x in range(1 << len(H)):      # bit = edge present in X
        cov = set()
        for i, e in enumerate(H):
            if not x >> i & 1: cov.update(e)
        if len(cov) <= L2:
            c = bin(x).count("1"); tot += p**c * (1 - p)**(len(H) - c)
    deg = {v: 0 for v in W}
    for a, b in H: deg[a] += 1; deg[b] += 1
    return tot, sum(p**d for d in deg.values())
for (a, b, o, L2) in ((3, 3, 0, 5), (3, 4, 0, 6), (3, 5, 1, 6), (3, 6, 0, 8), (4, 5, 0, 8), (3, 6, 0, 7), (4, 4, 1, 5)):
    t1 = list(range(a)); t2 = list(range(a - o, a - o + b))
    for p in (0.14, 0.43):
        ex, ub = exact_small(t1, t2, L2, p)
        print(f"|T1|={a} |T2|={b} overlap={o} |W|={a+b-o} L2={L2} p={p}: exact P[small]={ex:.5f}  union bound={ub:.5f}")
print("max over all (|T1|,|T2|,overlap) with sizes in [3, L2], |W| > L2 of sum_v p^deg (upper bound for every |W|):")
for L2 in (8, 12, 22, 88, 355):
    p = 0.14; best = (0, None)
    for a in range(3, L2 + 1):
        for b in range(a, L2 + 1):
            for o in range(0, a):
                if a + b - o > L2:
                    s = (a - o) * p**(a - 1) + (b - o) * p**(b - 1) + o * p**(a + b - o - 1)
                    if s > best[0]: best = (s, (a, b, o))
    print(f"  L2={L2}: max {best[0]:.4f} at {best[1]};  3p^2 + (L2-2) p^(L2-3) = {3*p*p + (L2-2)*p**(L2-3):.4f}")
for L2 in (3, 4, 5):
    for p in (0.3, 0.43):
        best = max(((a - o) * p**(a - 1) + (b - o) * p**(b - 1) + o * p**(a + b - o - 1), (a, b, o))
                   for a in range(3, L2 + 1) for b in range(a, L2 + 1) for o in range(a) if a + b - o > L2)
        print(f"  L2={L2} p={p}: max union bound {best[0]:.3f} at {best[1]}")

print("== E. DENSE: p^(-d) at the simulated densities; Monte Carlo of the r = 2 chain ==")
for k in (5, 6):
    d = (k - 2) * (k - 3) // 2
    for n in (24, 32):
        p = comb(n, k)**(-1 / comb(k, 2))
        print(f"k={k} n={n}: p={p:.3f} d={d} p^-d={p**-d:.1f}   (at p = 0.14: {0.14**-d:.0f})")
n, k = 24, 5; p = comb(n, k)**(-1 / comb(k, 2)); rnd = random.Random(1); hits = 0; cnt = 0
for s in range(60):
    adj = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            adj[i][j] = adj[j][i] = rnd.random() < p
    c = 0
    for v in itertools.combinations(range(n), k):   # r = 2: triangle v0v1v2, then v_j joined to v_(j-2), v_(j-1)
        if adj[v[0]][v[1]] and adj[v[0]][v[2]] and adj[v[1]][v[2]] and all(adj[v[j]][v[j-1]] and adj[v[j]][v[j-2]] for j in range(3, k)):
            c += 1
    hits += c > 0; cnt += c
print(f"r=2 chain, n=24, k=5, 60 samples: P[C(X)=1] = {hits/60:.2f}, mean count {cnt/60:.1f} (first moment C(n,k) p^(2k-3) = {comb(n,k)*p**(2*k-3):.1f})")
