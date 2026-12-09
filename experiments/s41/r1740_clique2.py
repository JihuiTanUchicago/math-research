"""Round 1740 (R780, F384): is the signed level-2 mass inside one clique controlled by the level-1 mass inside it?
(a) Exhaustive over all F2-polynomials of degree <= 2 and <= 3 on the 3 edges of a triangle (k = 3) and the 6 edges of K_4 (k = 4, degree <= 2):
    W_1 = sum over e of hat F(e), A_1 = sum of abs(hat F(e)), W_2 = sum over pairs of hat F; report the max of abs(W_2) among polynomials with A_1 = 0
    and the max ratio abs(W_2)/A_1. (b) Clique coin polynomial p(eps) = sum_S hat F(S) eps^abs(S): compare abs(p''(0))/2 = abs(W_2) with abs(p'(0)) = abs(W_1)."""
import itertools
from fractions import Fraction

def analyse(m, D):
    pts = list(range(2 ** m))
    monos = [sum(1 << i for i in c) for dd in range(1, D + 1) for c in itertools.combinations(range(m), dd)]
    best_zero = Fraction(0); best_ratio = Fraction(0); ex = None; worst_markov = Fraction(0)
    for mask in range(2 ** len(monos)):
        f = [0] * (2 ** m)
        for i, mo in enumerate(monos):
            if (mask >> i) & 1:
                for x in pts:
                    if (x & mo) == mo: f[x] ^= 1
        F = [1 - 2 * v for v in f]
        def hat(S): return Fraction(sum(F[x] * (1 - 2 * (bin(x & S).count('1') & 1)) for x in pts), 2 ** m)
        h1 = [hat(1 << i) for i in range(m)]
        W1 = sum(h1); A1 = sum(abs(v) for v in h1)
        W2 = sum(hat((1 << i) | (1 << j)) for i, j in itertools.combinations(range(m), 2))
        if A1 == 0 and abs(W2) > best_zero: best_zero = abs(W2); ex = mask
        if A1 > 0 and abs(W2) / A1 > best_ratio: best_ratio = abs(W2) / A1
        if W1 != 0 and abs(W2) / abs(W1) > worst_markov: worst_markov = abs(W2) / abs(W1)
    print('m = %d edges, degree <= %d: max abs(W_2) with zero level-1 mass = %s (monomial mask %s); max abs(W_2)/A_1 = %s; max abs(W_2)/abs(W_1) = %s' % (
        m, D, best_zero, ex, best_ratio, worst_markov))

if __name__ == '__main__':
    analyse(3, 2)
    analyse(3, 3)
    analyse(6, 2)
