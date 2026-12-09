"""Round 1697 (R737): overlapping edge sets for the lower-bound side of C1508b (p = 1/2, 0/1 outputs, units rho = C(k,2)/C(n,2)).
(a) star K_(1,m): if the centre is in K (prob k/n) the number s of leaves in K is hypergeometric HG(n-1, m, k-1) and s edges are forced;
(b) clique K_r: s = |K cap V(K_r)| ~ HG(n, r, k), C(s,2) of the C(r,2) edges forced;
(c) triangle count inside K_r (r <= 6) thresholded: exact over the 2^C(r,2) edge patterns, averaging over which s-subset is forced.
Edge-count thresholds are symmetric in the structure edges, so their GF(2) degree is that of TH_t on m variables; for (c) the degree is computed
by the Moebius transform over the C(r,2) edges. Closed forms are checked against explicit enumeration of K at n = 7, k = 3."""
import itertools, math
from fractions import Fraction
import numpy as np
from r1696_thresh import deg_th

def hg(N, M, draws, s):
    if s < 0 or s > M or draws - s < 0 or draws - s > N - M: return Fraction(0)
    return Fraction(math.comb(M, s) * math.comb(N - M, draws - s), math.comb(N, draws))

def adv_count(law, m, t):
    null = sum(Fraction(math.comb(m, c), 2 ** m) for c in range(t, m + 1))
    pl = Fraction(0)
    for j, pj in law.items():
        r = m - j
        pl += pj * sum(Fraction(math.comb(r, c - j), 2 ** r) for c in range(max(t, j), m + 1) if 0 <= c - j <= r)
    return abs(pl - null)

def law_star(n, k, m):
    law = {0: 1 - Fraction(k, n)}
    for s in range(0, m + 1):
        law[s] = law.get(s, 0) + Fraction(k, n) * hg(n - 1, m, k - 1, s)
    return law

def law_clique(n, k, r):
    law = {}
    for s in range(0, r + 1):
        j = s * (s - 1) // 2; law[j] = law.get(j, 0) + hg(n, r, k, s)
    return law

def explicit_law(n, k, edges):
    law = {}; Ks = list(itertools.combinations(range(n), k))
    for K in Ks:
        j = sum(1 for a, b in edges if a in K and b in K); law[j] = law.get(j, 0) + Fraction(1, len(Ks))
    return law

def triangle_threshold(r, t):
    E = list(itertools.combinations(range(r), 2)); m = len(E); eid = {e: i for i, e in enumerate(E)}
    tris = [sum(1 << eid[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(r), 3)]
    g = np.arange(2 ** m, dtype=np.int64)
    cnt = sum(((g & T) == T).astype(np.int64) for T in tris)
    f = (cnt >= t).astype(np.uint8)
    a = f.copy()
    for i in range(m):
        step = 1 << i
        for start in range(0, 2 ** m, step << 1): a[start + step:start + 2 * step] ^= a[start:start + step]
    pop = np.array([bin(i).count('1') for i in range(2 ** m)])
    deg = int(pop[a == 1].max()) if a.any() else 0
    # Pr[f = 1 | a given vertex subset W is forced]
    def pr_forced(W):
        mask = sum(1 << eid[e] for e in itertools.combinations(sorted(W), 2))
        sel = (g & mask) == mask
        return Fraction(int(f[sel].sum()), int(sel.sum()))
    by_s = {s: sum(pr_forced(W) for W in itertools.combinations(range(r), s)) / math.comb(r, s) for s in range(r + 1)}
    return deg, by_s, Fraction(int(f.sum()), 2 ** m)

def main():
    # exact checks of the laws at n = 7, k = 3
    n, k = 7, 3
    star = [(0, i) for i in range(1, 5)]; cl = list(itertools.combinations(range(4), 2))
    print('law checks at n = 7, k = 3: star m = 4 match', explicit_law(n, k, star) == {j: p for j, p in law_star(n, k, 4).items() if p != 0},
          '; clique r = 4 match', explicit_law(n, k, cl) == {j: p for j, p in law_clique(n, k, 4).items() if p != 0})
    for n in (10 ** 3, 10 ** 4):
        k = round(n ** 0.3); rho = Fraction(math.comb(k, 2), math.comb(n, 2)); res = {}
        for m in range(1, 65):
            law = law_star(n, k, m)
            for t in range(1, m + 1):
                d = deg_th(m, t); v = float(adv_count(law, m, t) / rho)
                res[('star', d)] = max(res.get(('star', d), 0), v)
        for r in range(2, 12):
            m = r * (r - 1) // 2; law = law_clique(n, k, r)
            for t in range(1, m + 1):
                d = deg_th(m, t); v = float(adv_count(law, m, t) / rho)
                res[('clique', d)] = max(res.get(('clique', d), 0), v)
        for r in (3, 4, 5, 6):
            for t in range(1, math.comb(r, 3) + 1):
                d, by_s, null = triangle_threshold(r, t)
                pl = sum(hg(n, r, k, s) * by_s[s] for s in range(r + 1))
                v = float(abs(pl - null) / rho)
                res[('triangles', d)] = max(res.get(('triangles', d), 0), v)
        def best(kind, D): return max([v for (kk, d), v in res.items() if kk == kind and d <= D] or [0])
        print('n = %d, k = %d: best Adv/rho at degree <= D (0/1 units)' % (n, k))
        for D in (1, 2, 3, 4, 6, 8, 10, 12, 16, 32):
            print('   D = %2d  star %.3f  clique %.3f  triangles %.3f' % (D, best('star', D), best('clique', D), best('triangles', D)))

if __name__ == '__main__':
    main()
