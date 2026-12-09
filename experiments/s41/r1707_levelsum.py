"""Round 1707 (R747, F374): the level sum under the CHLT-type hypothesis H: L_(1,l) <= (c D)^l.
M_l = max over l-edge sets S of Pr[S subset E(K)] = C(n - v, k - v)/C(n, k), v = v_min(l) = least v with C(v, 2) >= l.
(a) brute-force check of M_l at n = 7, k = 4 over all l-edge sets, l = 1..6;
(b) log10 of the terms T_l = (c D)^l M_l at the levels l = C(v, 2) (the worst level for each v), for n = 10^3, 10^4, 10^6, k = n^delta;
    the largest v (and l) up to which all terms stay below 10^(-2) times the first-order bound, and the maximal term over all l <= C(k, 2)."""
import itertools
from math import comb, lgamma, log, log10

def vmin(l):
    v = 2
    while comb(v, 2) < l: v += 1
    return v

def log_M(n, k, v):
    if v > k: return float('-inf')
    lc = lambda a, b: lgamma(a + 1) - lgamma(b + 1) - lgamma(a - b + 1)
    return lc(n - v, k - v) - lc(n, k)

def main():
    n, k = 7, 4
    edges = list(itertools.combinations(range(n), 2)); Ks = list(itertools.combinations(range(n), k))
    for l in range(1, 7):
        best = 0
        for S in itertools.combinations(edges, l):
            vs = set(x for e in S for x in e)
            pr = sum(1 for K in Ks if vs <= set(K)) / len(Ks)
            best = max(best, pr)
        v = vmin(l); formula = comb(n - v, k - v) / comb(n, k)
        print('n=7 k=4 l=%d: brute-force max %.6f, formula %.6f (v_min = %d), (k/n)^v = %.6f' % (l, best, formula, v, (k / n) ** v))
    c = 4
    for n in (10 ** 3, 10 ** 4, 10 ** 6):
        for delta in (0.25, 0.4):
            k = max(3, round(n ** delta))
            for D in (1, 2, 4, 16):
                first = log(c * D) + log_M(n, k, 2)
                ok_v = 2; worst = (float('-inf'), None)
                for v in range(2, k + 1):
                    l = comb(v, 2); t = l * log(c * D) + log_M(n, k, v)
                    if t > worst[0]: worst = (t, v)
                    if v > 2 and t - first <= log(0.01) and ok_v == v - 1: ok_v = v
                print('n=%.0e k=%d D=%d: first-order bound 10^%.1f; terms below 0.01*first up to v=%d (l=%d); max term 10^%.1f at v=%d (l=%d)' % (
                    n, k, D, first / log(10), ok_v, comb(ok_v, 2), worst[0] / log(10), worst[1], comb(worst[1], 2)))

if __name__ == '__main__':
    main()
