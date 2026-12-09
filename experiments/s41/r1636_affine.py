"""Round 1636 (R677): AFFINE-EXP-MOMENT in the form of SGEN Section 3, exact check by full enumeration.
(i) 2^(-rank F) = E_(x,y) (-1)^(x^T F y) for every F over F2.
(ii) For F = F0 + sum_k u_k W_k with u uniform: E_u 2^(-rank F) = E_(x,y) (-1)^(x^T F0 y) 1[x^T W_k y = 0 for all k];
     with F0 = 0 (the linear case of SGEN Section 3) this is an equality with P_(x,y)(x^T W_k y = 0 for all k).
Full enumeration over x, y and u for a x b matrices, a, b <= 4, K <= 4 directions."""
import random, itertools
from fractions import Fraction

def rank(rows, b):
    rows = list(rows); r = 0
    for c in range(b):
        p = next((i for i in range(r, len(rows)) if rows[i] >> c & 1), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> c & 1: rows[i] ^= rows[r]
        r += 1
    return r

def bil(M, x, y, a):
    s = 0
    for i in range(a):
        if x >> i & 1: s ^= bin(M[i] & y).count('1') & 1
    return s

def _main():
    rng = random.Random(1636); bad1 = bad2 = bad3 = 0; cases = 0
    for _ in range(300):
        a, b, K = rng.randint(1, 4), rng.randint(1, 4), rng.randint(1, 4)
        F0 = [rng.randrange(1 << b) for _ in range(a)] if rng.random() < 0.5 else [0] * a
        W = [[rng.randrange(1 << b) for _ in range(a)] for _ in range(K)]
        lhs = Fraction(0)
        for u in range(1 << K):
            F = F0[:]
            for k in range(K):
                if u >> k & 1: F = [f ^ w for f, w in zip(F, W[k])]
            lhs += Fraction(1, 2 ** rank(F, b))
            e = sum((-1) ** bil(F, x, y, a) for x in range(1 << a) for y in range(1 << b))
            if Fraction(e, 2 ** (a + b)) != Fraction(1, 2 ** rank(F, b)): bad1 += 1
        lhs /= 2 ** K
        rhs = Fraction(0); prob = Fraction(0)
        for x in range(1 << a):
            for y in range(1 << b):
                if all(bil(Wk, x, y, a) == 0 for Wk in W):
                    rhs += (-1) ** bil(F0, x, y, a); prob += 1
        rhs /= 2 ** (a + b); prob /= 2 ** (a + b)
        if lhs != rhs: bad2 += 1
        if not any(F0) and lhs != prob: bad3 += 1
        if lhs > prob: bad3 += 1
        cases += 1
    print('cases', cases, '(i) failures', bad1, '(ii) failures', bad2, 'linear equality / upper bound failures', bad3)

if __name__ == '__main__':
    _main()
