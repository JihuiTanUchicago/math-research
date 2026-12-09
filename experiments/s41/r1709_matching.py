"""Round 1709 (R749): vertex Moebius blocks for functions of a matching count.
F = (-1)^G(w_J), J a matching of m edges. phi(i) = E[F | i given matched edges present] - E F = E(-1)^G(i + Bin(m - i)) - E(-1)^G(Bin(m)).
Lemma: Psi(U) = 0 unless U is a union of j matched pairs, and then Psi(U) = (Delta^j phi)(0) = sum_i C(j,i) (-1)^(j-i) phi(i).
Planted - null = sum_j C(m, j) P_(2j) (Delta^j phi)(0), P_u = C(n-u, k-u)/C(n, k). Exact rationals throughout.
(a) brute-force check at n = 6 (matching of 3 edges, all 16 tables G); (b) square waves D = 4, 8, 16, m about 0.8 D^2."""
import itertools
from fractions import Fraction
from math import comb
import numpy as np

def phi_list(G, m):
    def mean_from(i):
        r = m - i
        return Fraction(sum(comb(r, t) * (1 - 2 * G[i + t]) for t in range(r + 1)), 2 ** r)
    base = mean_from(0)
    return [mean_from(i) - base for i in range(m + 1)]

def fdiff(ph, j):
    return sum(comb(j, i) * (-1) ** (j - i) * ph[i] for i in range(j + 1))

def check_n6():
    n = 6; edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    J = [(0, 1), (2, 3), (4, 5)]; N = 2 ** m; g = np.arange(N, dtype=np.int64)
    w = sum(((g >> eid[e]) & 1) for e in J)
    vs = np.zeros(N, dtype=np.int64); pc = np.zeros(N, dtype=np.int64)
    for i, (a, b) in enumerate(edges):
        bit = (g >> i) & 1; vs |= bit * ((1 << a) | (1 << b)); pc += bit
    sign = 1.0 - 2.0 * (pc & 1)
    worst = 0.0
    for G in itertools.product([0, 1], repeat=4):
        F = 1.0 - 2.0 * np.array(G)[w]
        a = F.copy(); h = 1
        while h < N:
            a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
        Fh = a / N; Fh[0] = 0
        psi = np.bincount(vs, weights=Fh * sign, minlength=64)
        ph = phi_list(list(G), 3)
        for U in range(64):
            pairs = [p for p in range(3) if (U >> (2 * p)) & 3 == 3]
            union = sum(3 << (2 * p) for p in pairs)
            pred = float(fdiff(ph, len(pairs))) if (union == U and U) else 0.0
            worst = max(worst, abs(psi[U] - pred))
    print('(a) n = 6, all 16 tables G: max abs(Psi brute force - lemma) = %.2e' % worst)

def main():
    check_n6()
    for n, k in ((10 ** 4, 16), (10 ** 6, 32)):
        rho = Fraction(comb(k, 2), comb(n, 2))
        P = lambda u: Fraction(comb(n - u, k - u), comb(n, k))
        for D in (4, 8, 16):
            m = round(0.8 * D * D); best = None
            for c in range(2 * D):
                G = [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]
                ph = phi_list(G, m)
                terms = [comb(m, j) * P(2 * j) * fdiff(ph, j) for j in range(1, min(m, k // 2) + 1)]
                diff = sum(terms)
                if best is None or abs(diff) > abs(best[0]): best = (diff, terms, c)
            diff, terms, c = best
            tail = sum(abs(t) for t in terms[1:])
            print('(b) n=%.0e k=%d D=%d m=%d c=%d: diff/rho = %.4f, j=1 term/rho = %.4f, tail sum_(j>=2) abs/rho = %.3e, max_j abs term/rho = %.3e at j = %d' % (
                n, k, D, m, c, float(diff / rho), float(terms[0] / rho), float(tail / rho), float(max(abs(t) for t in terms[1:]) / rho), 2 + max(range(len(terms) - 1), key=lambda i: abs(terms[i + 1]))))

if __name__ == '__main__':
    main()
