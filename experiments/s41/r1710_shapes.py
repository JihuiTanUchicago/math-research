"""Round 1710 (R750): vertex Moebius blocks for functions of the edge count of a star, a clique and a complete bipartite graph.
F = (-1)^G(w_J), m = abs(J), phi(c) = E(-1)^G(c + Bin(m - c, 1/2)) - E(-1)^G(Bin(m, 1/2)) (c edges of J forced present).
Psi(U) = 0 unless every vertex of U has a J-edge inside U. Shapes:
  star (centre z, m leaves): U = {z} + t leaves, Psi = (Delta^t phi)(0), count C(m, t), Pr P_(t+1);
  clique on r vertices: U = u clique vertices, Psi = (Delta^u psi)(0) with psi(s) = phi(C(s,2)), count C(r, u), Pr P_u;
  K_(a,b): U = alpha + beta vertices, Psi = sum C(alpha,i) C(beta,j) (-1)^(alpha-i+beta-j) phi(i j), count C(a,alpha) C(b,beta), Pr P_(alpha+beta).
(a) brute-force check at n = 7 against the Walsh-Hadamard Psi; (b) planted difference, first-order term and vertex-absolute tail
for square waves of degree D (best shift) at n = 10^4, k = 16 and n = 10^6, k = 32."""
import itertools, random, sys
from fractions import Fraction
from math import comb
import numpy as np

def phi_fun(G, m, cmax):
    def mean_from(c):
        r = m - c
        return Fraction(sum(comb(r, t) * (1 - 2 * G[c + t]) for t in range(r + 1)), 2 ** r)
    base = mean_from(0)
    return [mean_from(c) - base for c in range(cmax + 1)]

def psi_star(ph, t): return sum(comb(t, s) * (-1) ** (t - s) * ph[s] for s in range(t + 1))
def psi_clique(ph, u): return sum(comb(u, s) * (-1) ** (u - s) * ph[comb(s, 2)] for s in range(u + 1))
def psi_bip(ph, al, be): return sum(comb(al, i) * comb(be, j) * (-1) ** (al - i + be - j) * ph[i * j] for i in range(al + 1) for j in range(be + 1))

def brute(n=7):
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    N = 2 ** m; g = np.arange(N, dtype=np.int64)
    vs = np.zeros(N, dtype=np.int64); pc = np.zeros(N, dtype=np.int64)
    for i, (a, b) in enumerate(edges):
        bit = (g >> i) & 1; vs |= bit * ((1 << a) | (1 << b)); pc += bit
    sign = 1.0 - 2.0 * (pc & 1)
    rng = random.Random(1710); worst = 0.0
    shapes = {'star': ([(0, v) for v in range(1, 5)], lambda U: None),
              'clique': ([e for e in itertools.combinations(range(4), 2)], None),
              'K23': ([(a, b) for a in (0, 1) for b in (2, 3, 4)], None)}
    for name, (J, _) in shapes.items():
        mJ = len(J); w = sum(((g >> eid[e]) & 1) for e in J)
        for trial in range(4):
            G = [rng.randint(0, 1) for _ in range(mJ + 1)]
            F = 1.0 - 2.0 * np.array(G)[w]
            a = F.copy(); h = 1
            while h < N:
                a = a.reshape(-1, 2 * h); x = a[:, :h].copy(); y = a[:, h:].copy(); a[:, :h] = x + y; a[:, h:] = x - y; a = a.reshape(-1); h *= 2
            Fh = a / N; Fh[0] = 0
            psi = np.bincount(vs, weights=Fh * sign, minlength=2 ** n)
            ph = phi_fun(G, mJ, mJ)
            for U in range(2 ** n):
                Uv = [v for v in range(n) if (U >> v) & 1]
                ok = all(any(((x == p and y in Uv) or (y == p and x in Uv)) for (x, y) in J) for p in Uv) and len(Uv) >= 2
                if not ok: pred = 0.0
                elif name == 'star': pred = float(psi_star(ph, len(Uv) - 1))
                elif name == 'clique': pred = float(psi_clique(ph, len(Uv)))
                else: pred = float(psi_bip(ph, len([v for v in Uv if v < 2]), len([v for v in Uv if v >= 2])))
                worst = max(worst, abs(psi[U] - pred))
    print('(a) n = 7 brute force (star m = 4, clique r = 4, K_(2,3); 4 random G each): max error %.2e' % worst); sys.stdout.flush()

def analyse(n, k, D, shape, size):
    P = lambda u: Fraction(comb(n - u, k - u), comb(n, k)) if u <= k else Fraction(0)
    rho = P(2)
    if shape == 'star': m = size
    elif shape == 'clique': m = comb(size, 2)
    else: m = size * size
    best = None
    for c in range(2 * D):
        G = [1 if (w + c) % (2 * D) >= D else 0 for w in range(m + 1)]
        if shape == 'star':
            ph = phi_fun(G, m, min(m, k))
            terms = [(t, comb(m, t) * P(t + 1) * psi_star(ph, t)) for t in range(1, min(m, k - 1) + 1)]
            first = terms[0][1]
        elif shape == 'clique':
            ph = phi_fun(G, m, min(m, comb(min(size, k), 2)))
            terms = [(u, comb(size, u) * P(u) * psi_clique(ph, u)) for u in range(2, min(size, k) + 1)]
            first = terms[0][1]
        else:
            ph = phi_fun(G, m, min(m, (k // 2) * (k - k // 2)))
            terms = []
            for al in range(1, min(size, k) + 1):
                for be in range(1, min(size, k - al) + 1):
                    terms.append(((al, be), comb(size, al) * comb(size, be) * P(al + be) * psi_bip(ph, al, be)))
            first = [t for s, t in terms if s == (1, 1)][0]
        diff = sum(t for _, t in terms)
        if best is None or abs(diff) > abs(best[0]): best = (diff, first, terms, c)
    diff, first, terms, c = best
    tail = sum(abs(t) for s, t in terms) - abs(first)
    print('(b) n=%.0e k=%d D=%d %s size=%d (m=%d) shift %d: diff/rho %.4f, first-order/rho %.4f, vertex-absolute tail/rho %.3e' % (
        n, k, D, shape, size, m, c, float(diff / rho), float(first / rho), float(tail / rho))); sys.stdout.flush()

def main():
    brute()
    for n, k in ((10 ** 4, 16), (10 ** 6, 32)):
        for D in (4, 8):
            for shape, sizes in (('star', [round(0.8 * D * D), n // (4 * k), n // 8]), ('clique', [round((1.6 * D * D) ** 0.5) + 1, k, 2 * k]), ('bip', [round(0.9 * D), k])):
                for s in sizes:
                    if shape == 'star' and s > 3000: continue
                    analyse(n, k, D, shape, s)

if __name__ == '__main__':
    main()
