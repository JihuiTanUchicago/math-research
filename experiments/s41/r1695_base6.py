"""Round 1695 (R735): re-check of the base identity of R728 (i) at n = 6, k = 3, p in {1/4, 1/2}, all edge sets with |S| <= 2:
Delta(S) = E_K[(-1)^(j_K) (1-2p)^(|S| - j_K)] - (1-2p)^|S| (formula) versus a direct computation of E_planted (-1)^(x_S) - E_null (-1)^(x_S)
by summing over the 2^|S| patterns of the edges of S with their exact probabilities; and the bound |Delta(S)| <= 2 Pr[S meets E(K)]."""
import itertools
from fractions import Fraction

def main():
    n, k = 6, 3
    edges = list(itertools.combinations(range(n), 2)); Ks = list(itertools.combinations(range(n), k))
    for p in (Fraction(1, 4), Fraction(1, 2)):
        bad = viol = cnt = 0; mx = Fraction(0)
        for size in (1, 2):
            for S in itertools.combinations(range(len(edges)), size):
                inside = [[edges[e][0] in K and edges[e][1] in K for e in S] for K in Ks]
                formula = sum(Fraction((-1) ** sum(ins)) * (1 - 2 * p) ** (size - sum(ins)) for ins in inside) / len(Ks) - (1 - 2 * p) ** size
                direct = Fraction(0)
                for ins in inside:
                    tot = Fraction(0)
                    for pattern in itertools.product((0, 1), repeat=size):
                        w = Fraction(1)
                        for b, forced in zip(pattern, ins):
                            w *= (1 if b else 0) if forced else (p if b else 1 - p)
                        tot += w * (-1) ** sum(pattern)
                    direct += tot / len(Ks)
                null = Fraction(0)
                for pattern in itertools.product((0, 1), repeat=size):
                    w = Fraction(1)
                    for b in pattern: w *= p if b else 1 - p
                    null += w * (-1) ** sum(pattern)
                direct -= null
                cnt += 1; bad += formula != direct
                pr = Fraction(sum(1 for ins in inside if any(ins)), len(Ks))
                viol += abs(direct) > 2 * pr
                mx = max(mx, abs(direct))
        print('n = 6, k = 3, p = %s: %d edge sets, formula mismatches %d, bound violations %d, max |Delta| = %s' % (p, cnt, bad, viol, mx))

if __name__ == '__main__':
    main()
