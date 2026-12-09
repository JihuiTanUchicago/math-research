"""Round 1698 (R738): level-1 Fourier quantities of (-1)^f for GF(2) polynomials of degree <= D, exhaustive at small N.
S1(f) = sum_i hat F(i) = E[F L]/... with F = (-1)^f, L = sum_i (-1)^(x_i) (the first-order term of R732 is rho * S1), and L11(f) = sum_i |hat F(i)|.
Exhaustive over all polynomials of degree <= D in N variables (constant term irrelevant up to sign): (N, D) = (5, 1), (5, 2), (6, 2), (4, 3)."""
import itertools
import numpy as np

def run(N, D):
    monos = [sum(1 << i for i in c) for d in range(1, D + 1) for c in itertools.combinations(range(N), d)]
    X = np.arange(2 ** N, dtype=np.int64)
    Mv = np.array([((X & mo) == mo).astype(np.int64) for mo in monos])        # (M, 2^N)
    chi = np.array([1 - 2 * ((X >> i) & 1) for i in range(N)], dtype=np.int64)  # (N, 2^N)
    best_s = 0.0; best_l = 0.0; nm = len(monos)
    for start in range(0, 2 ** nm, 1 << 16):
        cs = np.arange(start, min(start + (1 << 16), 2 ** nm), dtype=np.int64)
        C = ((cs[:, None] >> np.arange(nm)) & 1).astype(np.int64)
        F = 1 - 2 * ((C @ Mv) % 2)
        hat = (F @ chi.T) / 2 ** N                                             # (B, N)
        best_s = max(best_s, float(np.abs(hat.sum(axis=1)).max()))
        best_l = max(best_l, float(np.abs(hat).sum(axis=1).max()))
    return best_s, best_l, nm

def main():
    for N, D in ((5, 1), (5, 2), (6, 2), (4, 3), (5, 3)):
        if D == 3 and N == 5: continue
        s, l, nm = run(N, D)
        print('N = %d, D = %d (%d monomials, exhaustive): max |sum_i hat F(i)| = %.4f, max L_(1,1) = %.4f' % (N, D, nm, s, l))

if __name__ == '__main__':
    main()
