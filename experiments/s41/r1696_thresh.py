"""Round 1696 (R736): degree versus advantage for symmetric functions of m edges (p = 1/2).
(1) GF(2) degree of TH_t (count >= t) on m variables: ANF coefficient of a monomial of size s is sum_{w <= s} C(s, w) TH_t(w) mod 2.
(2) Exact planted advantage for m edges forming a MATCHING (vertex disjoint): Pr[a given set of a edges lies inside E(K)] = C(n-2a, k-2a)/C(n, k);
    the law of j = |S cap E(K)| follows by inclusion-exclusion; planted count = j + Bin(m - j, 1/2), null count = Bin(m, 1/2).
(3) For each D, the best Adv / rho over m <= 64 and t with deg(TH_t on m) <= D, rho = C(k,2)/C(n,2) (single edge), n = 10^3, 10^4, k = round(n^0.3).
Exact check of the closed form: brute force over all graphs at n = 6, k = 3, m = 3 (matching), all t."""
import itertools, math
from fractions import Fraction

def deg_th(m, t):
    d = 0
    for s in range(m + 1):
        if sum(math.comb(s, w) for w in range(t, s + 1)) % 2: d = s
    return d

def law_j(n, k, m):
    tot = math.comb(n, k); q = [Fraction(math.comb(n - 2 * a, k - 2 * a), tot) if k >= 2 * a else Fraction(0) for a in range(m + 1)]
    # Pr[exactly j] = sum_{a >= j} (-1)^(a-j) C(a, j) C(m, a) q_a
    return [sum((-1) ** (a - j) * math.comb(a, j) * math.comb(m, a) * q[a] for a in range(j, m + 1)) for j in range(m + 1)]

def adv_th(n, k, m, t, lj=None):
    lj = lj or law_j(n, k, m)
    null = sum(Fraction(math.comb(m, c), 2 ** m) for c in range(t, m + 1))
    pl = Fraction(0)
    for j, pj in enumerate(lj):
        if pj == 0: continue
        r = m - j
        pl += pj * sum(Fraction(math.comb(r, c - j), 2 ** r) for c in range(max(t, j), m + 1) if 0 <= c - j <= r)
    return abs(pl - null)

def brute(n, k, m, t):
    edges = [(2 * i, 2 * i + 1) for i in range(m)]
    Ks = list(itertools.combinations(range(n), k)); tot = Fraction(0)
    for K in Ks:
        forced = [a in K and b in K for a, b in edges]
        for pat in itertools.product((0, 1), repeat=m):
            if any(f and not x for f, x in zip(forced, pat)): continue
            w = Fraction(1, 2 ** sum(1 for f in forced if not f))
            tot += w * (1 if sum(pat) >= t else 0) / len(Ks)
    null = sum(Fraction(math.comb(m, c), 2 ** m) for c in range(t, m + 1))
    return abs(tot - null)

def main():
    bad = sum(adv_th(6, 3, 3, t) != brute(6, 3, 3, t) for t in range(0, 4))
    print('closed form versus brute force (n = 6, k = 3, m = 3 matching, t = 0..3): mismatches', bad)
    degs = {(m, t): deg_th(m, t) for m in range(1, 65) for t in range(1, m + 1)}
    print('GF(2) degree of MAJ_m (t = ceil(m/2)) for m = 1..16:', [degs[(m, (m + 1) // 2)] for m in range(1, 17)])
    for n in (10 ** 3, 10 ** 4):
        k = round(n ** 0.3); rho = Fraction(math.comb(k, 2), math.comb(n, 2))
        laws = {m: law_j(n, k, m) for m in range(1, 65) if 2 * m <= n}
        row = []
        for D in (1, 2, 3, 4, 6, 8, 12, 16, 24, 32):
            best = max(float(adv_th(n, k, m, t, laws[m]) / rho) for (m, t), d in degs.items() if d <= D and m in laws)
            row.append((D, round(best, 3), round(math.sqrt(D), 3)))
        print('n = %d, k = %d: (D, best Adv/rho, sqrt(D)):' % (n, k), row)

if __name__ == '__main__':
    main()
