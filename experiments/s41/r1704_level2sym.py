"""Round 1704 (R744): exact level-2 Fourier weight of symmetric F2-polynomials.
For symmetric F = (-1)^g(w) on N variables all level-2 coefficients are equal, so L_(1,2) = abs(sum over pairs hat F({i,j}))
= abs(E[F ((N - 2w)^2 - N)/2]), w ~ Bin(N, 1/2). Max over all 2^(D+1) symmetric tables of degree <= D and N <= 64, exact rationals."""
import itertools
from fractions import Fraction
from math import comb

def main():
    for D in (1, 2, 3, 4, 8):
        best = (Fraction(0), None)
        for N in range(2, 65):
            for cs in itertools.product([0, 1], repeat=D + 1):
                g = [sum(cs[j] * comb(w, j) for j in range(D + 1)) % 2 for w in range(N + 1)]
                s = Fraction(sum(comb(N, w) * (1 - 2 * g[w]) * ((N - 2 * w) ** 2 - N) for w in range(N + 1)), 2 * 2 ** N)
                if abs(s) > best[0]: best = (abs(s), (N, ''.join(map(str, g[:min(N + 1, 40)]))))
        print('D=%d: max L_(1,2) = %.4f (= %.4f D^2) at N = %d, g = %s' % (D, float(best[0]), float(best[0]) / D ** 2, best[1][0], best[1][1]))

if __name__ == '__main__':
    main()
