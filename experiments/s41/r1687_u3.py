"""Round 1687 (R727): Gowers-norm identities one and two degrees lower, exact at N = 5, 6.
||e(R)||_(U3)^8 = bias(T_R) for non-classical R of degree <= 3 (T_R = third-derivative trilinear form, bias = Pr[T(h1,h2,.) = 0]);
||e(R)||_(U2)^4 = bias(T_R) for degree <= 2 (T_R bilinear, bias = Pr[T(h1,.) = 0] = 2^(-rank T))."""
import itertools, random, cmath, math
import numpy as np
from r1664_slice import form3
from r1666_basisfree import rand_poly, ev

def form2(N, val):
    T = np.zeros((N, N), dtype=np.int64)
    for a in range(N):
        for b in range(N):
            ya, yb = 1 << a, 1 << b
            d = val(0) - val(ya) - val(yb) + val(ya ^ yb)
            T[a, b] = 1 if abs(d % 1.0 - 0.5) < 1e-6 else 0
    return T

def gowers(vals, N, k):
    f = np.array([cmath.exp(2j * math.pi * v) for v in vals]); n = 2 ** N; idx = np.arange(n)
    def rec(g, depth):
        if depth == k - 1: return abs(g.sum()) ** 2
        return sum(rec(g * np.conj(g[idx ^ h]), depth + 1) for h in range(n))
    return rec(f, 0) / n ** (k + 1)

def main():
    rng = random.Random(1687)
    for N in (5, 6):
        X = np.array([[(h >> i) & 1 for i in range(N)] for h in range(2 ** N)], dtype=np.int64)
        worst3 = worst2 = 0.0
        for _ in range(3):
            R = rand_poly(N, 3, rng); val = lambda y: ev(R, y)
            T3 = form3(N, val); A = np.zeros((N, N, N), dtype=np.int64)
            for idx, v in T3.items(): A[idx] = v
            M = np.einsum('xa,yb,abc->xyc', X, X, A) % 2
            b3 = np.all(M == 0, axis=2).mean()
            worst3 = max(worst3, abs(gowers([val(y) % 1 for y in range(2 ** N)], N, 3) - b3))
            Q = rand_poly(N, 2, rng); vq = lambda y: ev(Q, y)
            T2 = form2(N, vq); b2 = np.all((X @ T2) % 2 == 0, axis=1).mean()
            worst2 = max(worst2, abs(gowers([vq(y) % 1 for y in range(2 ** N)], N, 2) - b2))
        print('N = %d: max |U3^8 - bias(T)| = %.2e (degree 3), max |U2^4 - bias(T)| = %.2e (degree 2)' % (N, worst3, worst2))

if __name__ == '__main__':
    main()
