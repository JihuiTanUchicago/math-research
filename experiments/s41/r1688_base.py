"""Round 1688 (R728 (i)): base case in the planted model of R687 (p-biased edges; planted: edges inside a uniform k-set K forced to 1).
Delta(S) = E_planted (-1)^(x_S) - E_null (-1)^(x_S) = (1-2p)^|S| E_K[ ((-1)/(1-2p))^(j_K) - 1 ],  j_K = |S cap E(K)|  (p < 1/2),
and |Delta(S)| <= 2 Pr_K[S cap E(K) nonempty] if |S| is small, <= 2 (1-2p)^(|S| - C(k,2)) otherwise.
(a) brute-force check of the formula at n = 5, k = 2 (all 1024 graphs, weights) for all edge sets S, p in {1/4, 1/2};
(b) the bound max_S |Delta(S)| <= 2 min over m of [ (C(k,2) + m) * C(k,2)/C(n,2) * ... ] evaluated exactly at n = 7, k = 3 over all S with |S| <= 3."""
import itertools, math
from fractions import Fraction

def delta_formula(S, edges, n, k, p):
    Ks = list(itertools.combinations(range(n), k)); tot = Fraction(0)
    for K in Ks:
        j = sum(1 for e in S if edges[e][0] in K and edges[e][1] in K)
        # planted: forced edges contribute (-1) each, others (1-2p)
        tot += Fraction((-1) ** j) * (1 - 2 * p) ** (len(S) - j)
    return tot / len(Ks) - (1 - 2 * p) ** len(S)

def delta_brute(S, edges, n, k, p):
    m = len(edges); Ks = list(itertools.combinations(range(n), k))
    def E(planted):
        tot = Fraction(0)
        for K in (Ks if planted else [None]):
            for g in range(2 ** m):
                w = Fraction(1)
                for e in range(m):
                    forced = planted and edges[e][0] in K and edges[e][1] in K
                    bit = g >> e & 1
                    if forced: w *= 1 if bit else 0
                    else: w *= p if bit else 1 - p
                if w == 0: continue
                tot += w * (-1) ** sum(g >> e & 1 for e in S)
        return tot / (len(Ks) if planted else 1)
    return E(True) - E(False)

def main():
    n, k = 5, 2; edges = list(itertools.combinations(range(n), 2)); bad = 0; cnt = 0
    for p in (Fraction(1, 4), Fraction(1, 2)):
        for size in range(0, 4):
            for S in itertools.combinations(range(len(edges)), size):
                cnt += 1
                if delta_formula(S, edges, n, k, p) != delta_brute(S, edges, n, k, p): bad += 1
    print('(a) n = 5, k = 2: formula versus brute force, %d edge sets (|S| <= 3, two p): mismatches %d' % (cnt, bad))
    n, k = 7, 3; edges = list(itertools.combinations(range(n), 2))
    for p in (Fraction(1, 4), Fraction(1, 2)):
        mx = Fraction(0); worst = None; viol = 0
        for size in range(1, 4):
            for S in itertools.combinations(range(len(edges)), size):
                d = abs(delta_formula(S, edges, n, k, p))
                pr = sum(1 for K in itertools.combinations(range(n), k) if any(edges[e][0] in K and edges[e][1] in K for e in S)) / Fraction(math.comb(n, k))
                if d > 2 * pr: viol += 1
                if d > mx: mx, worst = d, S
        print('(b) n = 7, k = 3, p = %s: max |Delta(S)| over |S| <= 3 = %.5f (S = %s); violations of |Delta| <= 2 Pr[S meets E(K)]: %d; (k/n)^2 = %.5f' % (p, float(mx), worst, viol, (k / n) ** 2))

if __name__ == '__main__':
    main()
