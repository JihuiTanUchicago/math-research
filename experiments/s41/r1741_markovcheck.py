"""Round 1741 (F385): check of the degree claim in R762. For F = (-1)^f with F2-degree D, p_A(eps) = sum over S subset A of hat F(S) eps^abs(S)
has degree up to abs(A) in eps (the real degree of F), not D. Exhaustive over all F2-polynomials of degree <= D on m <= 4 variables (A = all):
max abs(W_1), max abs(W_2), the claimed bounds D and 2 floor(D/2)^2, and the true eps-degree of p_A."""
import itertools
from fractions import Fraction

for m in (2, 3, 4):
    for D in (1, 2, 3):
        if D > m: continue
        monos = [sum(1 << i for i in c) for dd in range(1, D + 1) for c in itertools.combinations(range(m), dd)]
        mw1 = mw2 = Fraction(0); maxdeg = 0; ex2 = None
        for mask in range(2 ** len(monos)):
            f = [0] * (2 ** m)
            for i, mo in enumerate(monos):
                if (mask >> i) & 1:
                    for x in range(2 ** m):
                        if (x & mo) == mo: f[x] ^= 1
            F = [1 - 2 * v for v in f]
            hat = {S: Fraction(sum(F[x] * (1 - 2 * (bin(x & S).count('1') & 1)) for x in range(2 ** m)), 2 ** m) for S in range(2 ** m)}
            coef = [sum(v for S, v in hat.items() if bin(S).count('1') == l) for l in range(m + 1)]
            deg = max(l for l in range(m + 1) if coef[l] != 0)
            maxdeg = max(maxdeg, deg)
            if abs(coef[1]) > mw1: mw1 = abs(coef[1])
            if abs(coef[2]) > mw2: mw2 = abs(coef[2]); ex2 = mask
        print('m=%d D=%d: max abs(W_1) = %s (claimed bound %d), max abs(W_2) = %s (claimed bound %d), max eps-degree of p = %d (claimed <= %d)' % (
            m, D, mw1, D, mw2, 2 * (D // 2) ** 2, maxdeg, D))
