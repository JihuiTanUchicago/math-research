"""Round 1683 (R724 / F363): can the derivative statistics of C1503 separate structured from random degree-4 phases at small N?
Structured T: sums of 2 pair pieces REAL(S(B,B2)) plus one linear quartic l^4 (forms of functions of few degree <= 3 polynomials, R702, R704);
random T: random coefficients on the realizable indicator basis E_V. For each T: bias(T) and the fraction of h with
bias(T(h,.,.,.)) >= bias(T)/2, at N = 5, 6, 7 (exact)."""
import itertools, random
import numpy as np
from r1664_slicefit import realS
from r1668_arank import rand_sym

def E_basis_random(N, rng):
    cV = {V: rng.randrange(2) for k in range(1, 5) for V in itertools.combinations(range(N), k)}
    A = np.zeros((N,) * 4, dtype=np.int64)
    for idx in itertools.product(range(N), repeat=4): A[idx] = cV[tuple(sorted(set(idx)))]
    return A

def structured(N, rng):
    A = np.zeros((N,) * 4, dtype=np.int64)
    for _ in range(2):
        R = realS(N, rand_sym(N, rng), rand_sym(N, rng))
        for idx, v in R.items(): A[idx] ^= v
    l = np.array([rng.randrange(2) for _ in range(N)])
    A ^= np.einsum('a,b,c,d->abcd', l, l, l, l)
    return A

def stats(A, N):
    X = np.array([[(h >> i) & 1 for i in range(N)] for h in range(2 ** N)], dtype=np.int64)
    M = np.einsum('ha,yb,zc,abcd->hyzd', X, X, X, A) % 2
    per_h = np.all(M == 0, axis=3).mean(axis=(1, 2))
    b = per_h.mean()
    return b, (per_h >= b / 2).mean(), per_h.min()

def main():
    rng = random.Random(1683)
    for N in (5, 6, 7):
        rows = {'structured': [], 'random': []}
        for _ in range(12 if N < 7 else 6):
            rows['structured'].append(stats(structured(N, rng), N))
            rows['random'].append(stats(E_basis_random(N, rng), N))
        for k, v in rows.items():
            v = np.array(v)
            print('N = %d %-10s bias(T): min %.4f mean %.4f max %.4f; fraction of good h: min %.3f mean %.3f' % (N, k, v[:, 0].min(), v[:, 0].mean(), v[:, 0].max(), v[:, 1].min(), v[:, 1].mean()))

if __name__ == '__main__':
    main()
