"""Round 1718 (R758): vertex Moebius blocks for multi-count functions on disjoint matchings.
F = (-1)^G(w_1, ..., w_r), w_i the number of present edges of the matching J_i (m_i edges), the J_i disjoint with a matching union.
phi(c) = E(-1)^G(c_1 + Bin(m_1 - c_1), ...) - E(-1)^G(Bin(m_1), ...). Lemma: Psi(U) = 0 unless U is a union of matched pairs, and then
Psi(U) = mixed forward difference Delta^j phi(0), j_i = number of pairs of J_i in U. Planted - null = sum_j prod C(m_i, j_i) P_(2 abs(j)) Delta^j phi(0).
(a) brute force at n = 6 (J_1 = {01, 23}, J_2 = {45}, all 2^6 tables G on the 3 x 2 grid); (b) products and XORs of two square waves at n = 10^4, k = 16."""
import itertools
from fractions import Fraction
from math import comb
import numpy as np

def phi_table(G, ms):
    r = len(ms)
    def mean_from(c):
        tot = Fraction(0)
        for t in itertools.product(*[range(ms[i] - c[i] + 1) for i in range(r)]):
            w = 1
            for i in range(r): w *= comb(ms[i] - c[i], t[i])
            tot += w * (1 - 2 * G[tuple(c[i] + t[i] for i in range(r))])
        den = 1
        for i in range(r): den *= 2 ** (ms[i] - c[i])
        return tot / den
    base = mean_from(tuple(0 for _ in ms))
    return {c: mean_from(c) - base for c in itertools.product(*[range(m + 1) for m in ms])}

def mixed_diff(ph, j):
    tot = Fraction(0)
    for a in itertools.product(*[range(x + 1) for x in j]):
        w = 1
        for x, y in zip(j, a): w *= comb(x, y) * (-1) ** (x - y)
        tot += w * ph[a]
    return tot

def brute():
    n = 6; edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    N = 2 ** m; g = np.arange(N, dtype=np.int64)
    J1, J2 = [(0, 1), (2, 3)], [(4, 5)]
    w1 = sum(((g >> eid[e]) & 1) for e in J1); w2 = sum(((g >> eid[e]) & 1) for e in J2)
    vs = np.zeros(N, dtype=np.int64); pc = np.zeros(N, dtype=np.int64)
    for i, (a, b) in enumerate(edges):
        bit = (g >> i) & 1; vs |= bit * ((1 << a) | (1 << b)); pc += bit
    sign = 1.0 - 2.0 * (pc & 1); worst = 0.0
    pair_of = {0: (0, 0), 1: (0, 1), 2: (1, 0)}  # pair index p covers vertices 2p, 2p+1; pairs 0, 1 in J_1, pair 2 in J_2
    for bits in itertools.product([0, 1], repeat=6):
        G = {(i, j): bits[3 * j + i] for i in range(3) for j in range(2)}
        F = 1.0 - 2.0 * np.vectorize(lambda x, y: G[(x, y)])(w1, w2).astype(float)
        a = F.copy(); h = 1
        while h < N:
            a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
        Fh = a / N; Fh[0] = 0
        psi = np.bincount(vs, weights=Fh * sign, minlength=64)
        ph = phi_table(G, (2, 1))
        for U in range(64):
            pairs = [p for p in range(3) if (U >> (2 * p)) & 3 == 3]
            union = sum(3 << (2 * p) for p in pairs)
            if union == U and U:
                j = (sum(1 for p in pairs if p < 2), sum(1 for p in pairs if p == 2))
                pred = float(mixed_diff(ph, j))
            else: pred = 0.0
            worst = max(worst, abs(psi[U] - pred))
    print('(a) n = 6, all 64 tables G: max abs(Psi brute force - mixed difference) = %.2e' % worst)

def big(n, k, D1, D2, mode):
    m1, m2 = round(0.8 * D1 * D1), round(0.8 * D2 * D2)
    P = lambda u: Fraction(comb(n - u, k - u), comb(n, k)); rho = P(2); best = None
    for c1 in range(2 * D1):
        for c2 in range(2 * D2):
            s1 = [1 if (w + c1) % (2 * D1) >= D1 else 0 for w in range(m1 + 1)]
            s2 = [1 if (w + c2) % (2 * D2) >= D2 else 0 for w in range(m2 + 1)]
            G = {(i, j): (s1[i] ^ s2[j]) if mode == 'xor' else (s1[i] & s2[j]) for i in range(m1 + 1) for j in range(m2 + 1)}
            ph = phi_table(G, (m1, m2)); terms = {}
            for j1 in range(0, min(m1, k // 2) + 1):
                for j2 in range(0, min(m2, k // 2 - j1) + 1):
                    if j1 + j2 == 0: continue
                    terms[(j1, j2)] = comb(m1, j1) * comb(m2, j2) * P(2 * (j1 + j2)) * mixed_diff(ph, (j1, j2))
            diff = sum(terms.values()); first = terms.get((1, 0), 0) + terms.get((0, 1), 0)
            tail = sum(abs(v) for key, v in terms.items() if sum(key) >= 2)
            if best is None or abs(diff) > abs(best[0]): best = (diff, first, tail, c1, c2)
    diff, first, tail, c1, c2 = best
    print('(b) n=%.0e k=%d %s of square waves D1=%d (m1=%d), D2=%d (m2=%d), shifts %d,%d: diff/rho %.4f, first order/rho %.4f, tail/rho %.3e' % (
        n, k, mode, D1, m1, D2, m2, c1, c2, float(diff / rho), float(first / rho), float(tail / rho)))

if __name__ == '__main__':
    brute()
    for mode in ('xor', 'and'):
        big(10 ** 4, 16, 2, 2, mode)
        big(10 ** 4, 16, 4, 2, mode)
        big(10 ** 4, 16, 4, 4, mode)
