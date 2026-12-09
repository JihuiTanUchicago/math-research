"""Round 1701 (R741): square waves (audit run 142) and the averaged influence E_K abs(Delta_K) for symmetric functions of an edge count.
(a) ANF degree of the square wave 1[(w + c) mod 2D >= D] for D = 2, 4 and m <= 12, all c (symmetric ANF: coefficient of e_j is sum over i subset j of g(i)).
(b) For f = g(w_J), w_J = number of present edges of J: Delta_K = E g(a + Bin(m - a)) - E g(Bin(m)), a = abs(J cap E(K)) (exact, p = 1/2);
    Adv = abs(E_K Delta_K) and E_K abs(Delta_K) in plus-minus one units, F = (-1)^g.
(c) Exhaustive over all symmetric g of degree <= D and edge sets J at n = 7, k = 3 (all J up to 9 edges sampled, and all matchings),
    and matchings at n = 1000, k = 8 for D = 2, 4, 8."""
import itertools, random
from fractions import Fraction
from math import comb

def sym_deg(gv):
    m = len(gv) - 1; d = 0
    for j in range(m + 1):
        if sum(gv[i] for i in range(j + 1) if (i & j) == i) % 2: d = j
    return d

def square(m, D, c):
    return [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]

def bin_mean(gv, a, m):
    # E (-1)^g(a + Bin(m - a, 1/2))
    r = m - a
    return Fraction(sum(comb(r, t) * (1 - 2 * gv[a + t]) for t in range(r + 1)), 2 ** r)

def stats(gv, m, dist):
    # dist: dict a -> probability over K
    base = bin_mean(gv, 0, m)
    E = sum(pr * (bin_mean(gv, a, m) - base) for a, pr in dist.items())
    A = sum(pr * abs(bin_mean(gv, a, m) - base) for a, pr in dist.items())
    return abs(E), A

def dist_small(n, k, J):
    cnt = {}
    Ks = list(itertools.combinations(range(n), k))
    for K in Ks:
        s = set(K); a = sum(1 for (u, v) in J if u in s and v in s); cnt[a] = cnt.get(a, 0) + 1
    return {a: Fraction(c, len(Ks)) for a, c in cnt.items()}

def dist_matching(n, k, m):
    tot = comb(n, k); d = {}
    for a in range(0, min(m, k // 2) + 1):
        ways = comb(m, a) * sum(comb(m - a, j) * 2 ** j * comb(n - 2 * m, k - 2 * a - j) for j in range(0, k - 2 * a + 1) if n - 2 * m >= k - 2 * a - j >= 0)
        if ways: d[a] = Fraction(ways, tot)
    return d

def all_deg_le(m, D):
    # all symmetric g with ANF degree <= D: g(w) = sum_j c_j C(w, j) mod 2
    out = []
    for cs in itertools.product([0, 1], repeat=D + 1):
        out.append([sum(cs[j] * comb(w, j) for j in range(D + 1)) % 2 for w in range(m + 1)])
    return out

def main():
    print('(a) square-wave ANF degrees')
    for D in (2, 4):
        worst = 0
        for m in range(1, 13):
            for c in range(2 * D): worst = max(worst, sym_deg(square(m, D, c)))
        print('  D=%d: max ANF degree over m <= 12 and all shifts = %d' % (D, worst))
    print('(b,c) n = 7, k = 3, rho = 1/7: max E_K abs(Delta_K)/rho over symmetric g of degree <= D on edge sets J')
    rng = random.Random(1701); n, k = 7, 3
    edges = list(itertools.combinations(range(n), 2)); rho = Fraction(3, 21)
    Js = [list(c) for c in [[(0, 1), (2, 3), (4, 5)]]] + [rng.sample(edges, s) for s in range(1, 22) for _ in range(40)]
    for D in (2, 3, 4):
        best = (0, 0, None)
        for J in Js:
            m = len(J); dist = dist_small(n, k, J)
            for gv in all_deg_le(m, D):
                adv, A = stats(gv, m, dist)
                if A > best[0]: best = (A, adv, (m, ''.join(map(str, gv))))
        print('  D=%d: E abs(Delta)/rho = %.4f, Adv/rho = %.4f at m = %d, g = %s' % (D, best[0] / rho, best[1] / rho, best[2][0], best[2][1]))
    print('(c) matchings, n = 1000, k = 8, rho = %.3e: best over all symmetric g of degree <= D and m' % (28 / comb(1000, 2)))
    n, k = 1000, 8; rho = Fraction(28, comb(n, 2))
    for D in (2, 4, 8):
        best = (0, 0, None)
        for m in range(1, 4 * D * D // 3 + 2):
            dist = dist_matching(n, k, m)
            gs = all_deg_le(m, D) if D <= 4 else [square(m, D, c) for c in range(2 * D)]
            for gv in gs:
                adv, A = stats(gv, m, dist)
                if A > best[0]: best = (A, adv, (m, ''.join(map(str, gv))))
        print('  D=%d (%s): E abs(Delta)/rho = %.4f, Adv/rho = %.4f at m = %d' % (D, 'all degree <= D' if D <= 4 else 'square waves', best[0] / rho, best[1] / rho, best[2][0]))

if __name__ == '__main__':
    main()
