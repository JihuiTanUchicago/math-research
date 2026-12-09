"""Round 1719 (R759): star plus disjoint matching, and sparse quadratics.
F = (-1)^G(w_1, w_2), w_1 = present star edges (centre z, m_1 leaves), w_2 = present matching edges (m_2 pairs, disjoint from the star).
Lemma: Psi(U) != 0 only for U = {z} + t leaves + j pairs (t >= 1), value Delta_1^t Delta_2^j phi(0,0), or U = j pairs (j >= 1), value Delta_2^j phi(0,0).
(a) brute force at n = 7 (centre 0, leaves 1, 2; pairs 34, 56; 64 random G on the 3 x 3 grid);
(b) AND / XOR of square waves at n = 10^4, k = 16 (planted difference, first order, vertex tail);
(c) random sparse quadratics at n = 7: vertex tail beyond the first order against M^2 P_3 (M = number of monomials)."""
import itertools, random
from fractions import Fraction
from math import comb
import numpy as np

def phi_table(G, m1, m2):
    def mean_from(c1, c2):
        r1, r2 = m1 - c1, m2 - c2
        tot = sum(comb(r1, a) * comb(r2, b) * (1 - 2 * G[(c1 + a, c2 + b)]) for a in range(r1 + 1) for b in range(r2 + 1))
        return Fraction(tot, 2 ** (r1 + r2))
    base = mean_from(0, 0)
    return {(i, j): mean_from(i, j) - base for i in range(m1 + 1) for j in range(m2 + 1)}

def mdiff(ph, t, j):
    return sum(comb(t, a) * comb(j, b) * (-1) ** (t - a + j - b) * ph[(a, b)] for a in range(t + 1) for b in range(j + 1))

n7 = 7
edges = list(itertools.combinations(range(n7), 2)); M = len(edges); eid = {e: i for i, e in enumerate(edges)}
NN = 2 ** M; g = np.arange(NN, dtype=np.int64)
vs = np.zeros(NN, dtype=np.int64); pc = np.zeros(NN, dtype=np.int64)
for i, (a, b) in enumerate(edges):
    bit = (g >> i) & 1; vs |= bit * ((1 << a) | (1 << b)); pc += bit
sign = 1.0 - 2.0 * (pc & 1)

def psi_of(F):
    a = F.copy(); h = 1
    while h < NN:
        a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
    Fh = a / NN; Fh[0] = 0
    return np.bincount(vs, weights=Fh * sign, minlength=2 ** n7), Fh

def part_a(rng):
    star = [(0, 1), (0, 2)]; mat = [(3, 4), (5, 6)]
    w1 = sum(((g >> eid[e]) & 1) for e in star); w2 = sum(((g >> eid[e]) & 1) for e in mat)
    worst = 0.0
    for trial in range(64):
        G = {(i, j): rng.randint(0, 1) for i in range(3) for j in range(3)}
        tab = np.array([[G[(i, j)] for j in range(3)] for i in range(3)])
        F = 1.0 - 2.0 * tab[w1, w2]
        psi, _ = psi_of(F); ph = phi_table(G, 2, 2)
        for U in range(2 ** n7):
            leaves = [v for v in (1, 2) if (U >> v) & 1]; zin = U & 1
            pairs = [p for p in ((3, 4), (5, 6)) if (U >> p[0]) & 1 and (U >> p[1]) & 1]
            half = [p for p in ((3, 4), (5, 6)) if ((U >> p[0]) & 1) != ((U >> p[1]) & 1)]
            pred = 0.0
            if not half:
                if zin and leaves: pred = float(mdiff(ph, len(leaves), len(pairs)))
                elif not zin and not leaves and pairs: pred = float(mdiff(ph, 0, len(pairs)))
            worst = max(worst, abs(psi[U] - pred))
    print('(a) n = 7 star(2) + matching(2), 64 random G: max error %.2e' % worst)

def part_b(n, k, D1, D2, m1, mode):
    m2 = round(0.8 * D2 * D2)
    P = lambda u: Fraction(comb(n - u, k - u), comb(n, k)) if u <= k else Fraction(0); rho = P(2); best = None
    for c1 in range(2 * D1):
        for c2 in range(2 * D2):
            s1 = [1 if (w + c1) % (2 * D1) >= D1 else 0 for w in range(m1 + 1)]
            s2 = [1 if (w + c2) % (2 * D2) >= D2 else 0 for w in range(m2 + 1)]
            G = {(i, j): (s1[i] ^ s2[j]) if mode == 'xor' else (s1[i] & s2[j]) for i in range(m1 + 1) for j in range(m2 + 1)}
            ph = phi_table(G, m1, m2); terms = {}
            for t in range(0, min(m1, k - 1) + 1):
                for j in range(0, min(m2, k // 2) + 1):
                    if t == 0 and j == 0: continue
                    u = (1 + t if t else 0) + 2 * j
                    if u > k: continue
                    terms[(t, j)] = comb(m1, t) * comb(m2, j) * P(u) * mdiff(ph, t, j)
            diff = sum(terms.values()); first = terms.get((1, 0), 0) + terms.get((0, 1), 0)
            tail = sum(abs(v) for key, v in terms.items() if key not in ((1, 0), (0, 1)))
            if best is None or abs(diff) > abs(best[0]): best = (diff, first, tail)
    diff, first, tail = best
    print('(b) n=%.0e k=%d %s: star D1=%d m1=%d, matching D2=%d m2=%d: diff/rho %.4f, first/rho %.4f, tail/rho %.3e' % (n, k, mode, D1, m1, D2, m2, float(diff / rho), float(first / rho), float(tail / rho)))

def part_c(rng):
    for Mmon in (2, 4, 8, 16):
        for k in (3, 4):
            P = lambda u: comb(n7 - u, k - u) / comb(n7, k) if u <= k else 0.0
            ratios = []
            for trial in range(6):
                mons = [(1 << a) | (1 << b) for a, b in [tuple(rng.sample(range(M), 2)) for _ in range(Mmon)]]
                f = np.zeros(NN, dtype=np.int8)
                for mo in mons: f ^= ((g & mo) == mo).astype(np.int8)
                psi, Fh = psi_of(1.0 - 2.0 * f)
                tail = sum(abs(psi[U]) * P(bin(U).count('1')) for U in range(2 ** n7) if bin(U).count('1') >= 3)
                ratios.append(tail / (Mmon ** 2 * P(3)))
            print('(c) n = 7, k = %d, %2d random quadratic monomials: vertex tail / (M^2 P_3): mean %.4f, max %.4f' % (k, Mmon, np.mean(ratios), max(ratios)))

if __name__ == '__main__':
    rng = random.Random(1719)
    part_a(rng)
    for mode in ('and', 'xor'):
        for m1 in (13, 51, 156):
            part_b(10 ** 4, 16, 4, 4, m1, mode)
    part_c(rng)
