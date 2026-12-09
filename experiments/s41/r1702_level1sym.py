"""Round 1702 (R742): exhaustive level-1 sums for symmetric F2-polynomials.
For F = (-1)^g(w), g symmetric of ANF degree <= D on N variables: sum_i hat F(e_i) = E[F (N - 2w)], w ~ Bin(N, 1/2) (exact rationals).
Reports max over N <= 64 and all 2^(D+1) symmetric tables of degree <= D, the maximizer, and the ratio to D; also max of
abs(sum)/(2 Pr[g = 1]) to compare with the Blasiok-Ivanov-Jin-Lee-Servedio-Viola form L_(1,1) <= Pr[p = 1] O(d)."""
import itertools
from fractions import Fraction
from math import comb

def tables(N, D):
    for cs in itertools.product([0, 1], repeat=D + 1):
        yield cs, [sum(cs[j] * comb(w, j) for j in range(D + 1)) % 2 for w in range(N + 1)]

def main():
    for D in (1, 2, 4, 8):
        best = (Fraction(0), None); bestr = (Fraction(0), None)
        for N in range(1, 65):
            for cs, g in tables(N, D):
                s = Fraction(sum(comb(N, w) * (1 - 2 * g[w]) * (N - 2 * w) for w in range(N + 1)), 2 ** N)
                p1 = Fraction(sum(comb(N, w) * g[w] for w in range(N + 1)), 2 ** N)
                if abs(s) > best[0]: best = (abs(s), (N, ''.join(map(str, g[:min(N + 1, 40)]))))
                if p1 > 0 and abs(s) / (2 * p1) > bestr[0]: bestr = (abs(s) / (2 * p1), N)
        print('D=%d: max abs(sum_i hat F(e_i)) = %.4f (= %.4f D) at N = %d, g = %s ; max abs(sum)/(2 Pr[g=1]) = %.4f at N = %d' % (
            D, float(best[0]), float(best[0]) / D, best[1][0], best[1][1], float(bestr[0]), bestr[1]))

if __name__ == '__main__':
    main()
