#!/usr/bin/env python3
"""Second AI audit, run 108: Sections 296 to 300 of proofs/MILESTONE_B_FILTERS_CLAUDE.md
(R478 LOCAL, R479 MIX0, R480 CUT, R481 CORECUT, R482 SPREAD). Standard library only.
A. tables of R480 (v), R481 (iv), R482 (ii) in log space; repaired spread threshold R**.
B. R480 (ii): the 'first reaches size >= s' nodes of a caterpillar (chain) certificate are not a cut;
   brute force of (i) with that set on n = 6, k = 4.
C. R482 (i), R480 (iii): exact P[no member is a clique] for triangle families on 6 vertices against the
   second moment, a safe Janson form, the spread bound, and the universal lower bound on D."""
import math, itertools, random
from math import lgamma, log, exp, comb

def lC(n, k): return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
def lfall(n, u): return lgamma(n + 1) - lgamma(n - u + 1)
def lse(xs):
    m = max(xs); return m + log(sum(exp(x - m) for x in xs))

print("== A. tables ==")
for bits in (64, 256, 1024):
    n = 2.0 ** bits if bits < 1024 else None
    ln_n = bits * log(2)
    k = round(ln_n); s = k // 4
    # lgamma on n = 2^bits: use Stirling-free exact logs of falling factorials [n]_u = n^u (1 - O(u^2/n))
    def lfall_n(u): return u * ln_n            # relative error u^2/n < 1e-13
    def lC_n(u): return u * ln_n - lgamma(u + 1)
    lp = -lC_n(k) / comb(k, 2)                 # threshold density
    def lNstar(u): return lfall(k, u) - lfall_n(u) - comb(u, 2) * lp
    vals = [(lNstar(u), u) for u in range(s, 2 * s + 1)]
    lN, uarg = max(vals)
    print(f"n=2^{bits} k={k} s={s} p={exp(lp):.4f}: log10 max N*_u = {lN/log(10):.2f} at u={uarg}; power of n: {-lN/ln_n:.2f}; "
          f"N*_2 = n^{lNstar(2)/ln_n:.3f}")
    cs = [1, 2, 3, math.isqrt(k) + (0 if math.isqrt(k) ** 2 == k else 1), s]
    print("   core exponents c ->", ", ".join(f"c={c}: {(lfall_n(c) - lfall(k, c))/ln_n:.2f}" for c in cs))
    for u in (s, 2 * s):
        def lSigma(lR): return lse([lC(u, j) - j * lR - comb(j, 2) * lp for j in range(2, u)])
        def least(target):
            lo, hi = 0.0, 2 * ln_n
            for _ in range(200):
                mid = (lo + hi) / 2
                if lSigma(mid) <= target: hi = mid
                else: lo = mid
            return hi
        lR1 = least(log(0.5))
        lR2 = least(-log(4 * (-lN)))           # Sigma <= 1/(4 ln(1/N*))
        jdom = max(range(2, u), key=lambda j: lC(u, j) - j * lR1 - comb(j, 2) * lp)
        print(f"   u={u}: log_n R* (Sigma<=1/2) = {lR1/ln_n:.3f} (dominant j={jdom}); log_n(n/u) = {(ln_n - log(u))/ln_n:.3f}; "
              f"repaired log_n R** (Sigma <= 1/(4 ln(1/N*)) = {exp(-log(4 * (-lN))):.2e}) = {lR2/ln_n:.3f}")
        # largest mu for which the second moment can give D <= 1 for ANY family: D >= mu C(u,2)/(C(n,2) p) - 1
        lmu_max = log(2) + log(2) + 2 * ln_n - log(2) + lp - log(comb(u, 2))
        print(f"        D <= 1 forces mu <= 2 C(n,2) p / C(u,2) = n^{lmu_max/ln_n:.3f}; "
              f"mu of the complete family of u-sets = n^{(lC_n(u) + comb(u, 2) * lp)/ln_n:.2f}")

print("== B. CUT (ii): caterpillar certificate ==")
def caterpillar(k):
    """AND chain over the edges of K_k in lexicographic order; returns list of nodes (union, children)."""
    edges = list(itertools.combinations(range(k), 2))
    nodes = [(frozenset(e), ()) for e in edges]           # leaves 0..m-1
    cur = 0
    for i in range(1, len(edges)):
        nodes.append((nodes[cur][0] | nodes[i][0], (cur, i)))
        cur = len(nodes) - 1
    return nodes, cur, len(edges)
for k, s in ((44, 11), (12, 3)):
    nodes, root, m = caterpillar(k)
    minimal = [v for v, (U, ch) in enumerate(nodes) if len(U) >= s and ch and all(len(nodes[c][0]) < s for c in ch)]
    covered = set()
    def leaves(v):
        U, ch = nodes[v]
        if not ch: return [v]
        return [x for c in ch for x in leaves(c)] if len(ch) and v < 10 ** 9 else []
    import sys; sys.setrecursionlimit(10000)
    for v in minimal: covered |= set(leaves(v))
    # lowest node with union >= s on each root-to-leaf path
    parent = {}
    for v, (U, ch) in enumerate(nodes):
        for c in ch: parent[c] = v
    low_sizes = []
    for leaf in range(m):
        v = leaf
        while len(nodes[v][0]) < s: v = parent[v]
        low_sizes.append(len(nodes[v][0]))
    print(f"k={k}, s={s}: {m} leaves; minimal nodes with union >= s: {len(minimal)} (union sizes {[len(nodes[v][0]) for v in minimal]}), "
          f"leaves below them: {len(covered)} of {m}; 'lowest on path' nodes: union sizes from {min(low_sizes)} to {max(low_sizes)} "
          f"({sum(1 for x in low_sizes if x > 2*s)} paths with union > 2s)")

n, k = 6, 4
E = list(itertools.combinations(range(n), 2)); idx = {e: i for i, e in enumerate(E)}
kmasks = [sum(1 << idx[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
cnt_noK4 = [0] * 16
for X in range(1 << 15):
    if not any(X & m == m for m in kmasks): cnt_noK4[bin(X).count("1")] += 1
for p in (0.3, 0.4, 0.5):
    beta = sum(c * p ** e * (1 - p) ** (15 - e) for e, c in enumerate(cnt_noK4))
    print(f"n=6, k=4, s=3, chain detector, p={p}: beta = P[no K4] = {beta:.4f}; the single 'first reaches s' node AND(01,02) "
          f"has P[off] = {1 - p*p:.4f}; (i) with this set would need beta <= {1 - p*p:.4f}: {beta <= 1 - p*p}; "
          f"with the leaves 03,12,13,23 added (a true cut): bound {1 - p*p + 4*(1-p):.4f}")

print("== C. triangle families on 6 vertices: exact P[off] against the bounds ==")
tris = list(itertools.combinations(range(6), 3))
tmask = {T: sum(1 << idx[e] for e in itertools.combinations(T, 2)) for T in tris}
random.seed(108)
bad = 0; worst_sm = 0; worst_j = 0; tested = 0; minD = 1e9
for trial in range(60):
    size = random.choice([2, 3, 5, 8, 12, 20])
    F = random.sample(tris, size) if size < 20 else tris
    masks = [tmask[T] for T in F]
    cnt = [0] * 16
    for X in range(1 << 15):
        if not any(X & m == m for m in masks): cnt[bin(X).count("1")] += 1
    for p in (0.2, 0.5, 0.8):
        off = sum(c * p ** e * (1 - p) ** (15 - e) for e, c in enumerate(cnt))
        mu = len(F) * p ** 3
        Delta = sum(p ** (6 - comb(len(set(a) & set(b)), 2)) for a in F for b in F if a != b and len(set(a) & set(b)) >= 2)
        sm = (1 + Delta / mu) / mu
        jan = exp(-mu * mu / (2 * (mu + Delta)))
        # spread R of F and Sigma(R)
        R = min((len(F) / d) ** (1.0 / j) for j in (1, 2, 3) for C in itertools.combinations(range(6), j)
                for d in [sum(1 for T in F if set(C) <= set(T))] if d)
        Sigma = comb(3, 2) * R ** -2 / p
        Dlow = mu * 3 / (15 * p) - p ** 2
        tested += 1
        ok = off <= sm + 1e-12 and off <= jan + 1e-12 and Delta / mu <= mu * Sigma + 1e-12 and Delta / mu >= Dlow - 1e-12
        bad += not ok
        worst_sm = max(worst_sm, off / min(1, sm)); worst_j = max(worst_j, off / jan)
print(f"{tested} (family, p) cases: violations of [P[off] <= (1+Delta/mu)/mu, P[off] <= exp(-mu^2/(2(mu+Delta))), "
      f"Delta/mu <= mu Sigma(R), Delta/mu >= mu C(u,2)/(C(n,2) p) - p^(C(u,2)-1)]: {bad}; "
      f"max P[off]/min(1, second moment) = {worst_sm:.3f}; max P[off]/Janson = {worst_j:.3f}")
print("second moment at Sigma(R) = 1/2: bound 1/mu + 1/2 >= 1/2 for every mu; "
      "Janson form at Sigma = eps, mu >= 1/eps: <= exp(-1/(4 eps))")
