"""Round 1680 (R721): consistency check for the literature route to C1490 (b) in degree 4.
For a degree-4 phase P, ||e(P)||_(U4)^16 = E_(x,h1..h4) e(D^4 P) = bias(T_P) (the fourth derivative is the constant multilinear form).
Exact check of this identity at N = 5, 6 for e(sigma_4/2) and for random degree-4 non-classical phases, by direct computation of the U4
norm from the function values (sum over x, h1..h4 of the alternating product) and of bias(T_P) = Pr[T(h1,h2,h3,.) = 0]."""
import itertools, cmath, random, math
import numpy as np
import r1661_pairint as P
from r1666_basisfree import rand_poly, ev
from r1668_arank import to_arr, vecs

def u4_16(vals, N):
    f = np.array([cmath.exp(2j * math.pi * v) for v in vals])
    n = 2 ** N; tot = 0
    idx = np.arange(n)
    for h1 in range(n):
        g1 = f * np.conj(f[idx ^ h1])
        for h2 in range(n):
            g2 = g1 * np.conj(g1[idx ^ h2])
            for h3 in range(n):
                g3 = g2 * np.conj(g2[idx ^ h3])
                # sum over h4 and x of g3(x) conj(g3(x+h4)) = |sum_x g3|^2
                tot += abs(g3.sum()) ** 2
    return tot / n ** 5

def bias4(T, N):
    A = to_arr(T, N); X = vecs(N)
    M = np.einsum('xa,yb,zc,abcd->xyzd', X, X, X, A) % 2
    return np.all(M == 0, axis=3).mean()

def main():
    rng = random.Random(1680)
    for N in (5, 6):
        P.N = N; rows = []
        funcs = [('sigma_4/2', lambda y: (math.comb(bin(y).count('1'), 4) % 2) / 2)]
        for i in range(2):
            poly = rand_poly(N, 4, rng); funcs.append(('random degree-4 #%d' % i, (lambda pp: (lambda y: ev(pp, y)))(poly)))
        for name, fn in funcs:
            vals = [fn(y) % 1.0 for y in range(2 ** N)]
            u = u4_16(vals, N); b = bias4(P.form_of(fn), N)
            print('N = %d %-20s ||e(P)||_U4^16 = %.6f, bias(T_P) = %.6f, difference %.1e' % (N, name, u, b, abs(u - b)))

if __name__ == '__main__':
    main()
