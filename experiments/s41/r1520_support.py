"""Round 1520: support rank sigma_h(P) = rank of M_h[supp h, :] (M_h = sum_i h_i C_i, the alternating matrix of D_h P) for
   several cubic families, h iid Bernoulli(s), s = 2p(1 - p), p = e^(-2); reports the mean of sigma_h and the R563 factor
   E_h (1 - pi_0)^(sigma_h/2) (pi_0 = 0.04668) which bounds adv(P)^2 when J is empty (no clique-touched coordinates)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits

p = math.exp(-2)
s = 2 * p * (1 - p)
ps = p * p / (p * p + (1 - p) ** 2)
pi0 = 2 * ps * (1 - ps)


def support_rank(N, mons, rng):
    h = [rng.random() < s for _ in range(N)]
    rows = [0] * N
    for (i, j, k) in mons:
        for a, b, c in ((i, j, k), (j, i, k), (k, i, j)):
            if h[a]:
                rows[b] ^= 1 << c
                rows[c] ^= 1 << b
    R = [rows[i] for i in range(N) if h[i]]
    return rank_bits(R)


def edge_triangles(n, keep=None):
    E = list(itertools.combinations(range(n), 2))
    idx = {e: i for i, e in enumerate(E)}
    mons = []
    for a, b, c in itertools.combinations(range(n), 3):
        if keep is None or (keep[(a, b)] and keep[(a, c)] and keep[(b, c)]):
            mons.append((idx[(a, b)], idx[(a, c)], idx[(b, c)]))
    return len(E), mons


if __name__ == "__main__":
    rng = random.Random(1520)
    fams = []
    N, mons = edge_triangles(25)
    fams.append(("triangle parity K_25", N, mons))
    keep = {e: rng.random() < 0.5 for e in itertools.combinations(range(25), 2)}
    N2, mons2 = edge_triangles(25, keep)
    fams.append(("triangles of a fixed G(25, 1/2)", N2, mons2))
    for m in (300, 3000):
        fams.append(("random cubic, N = 300, %d monomials" % m, 300, [tuple(sorted(rng.sample(range(300), 3))) for _ in range(m)]))
    # x_e * (triangle parity on the other edges): monomials of degree 4 are not cubic; use x_0 * (quadratic) instead:
    # quadratic = sum over cherries (pairs of edges sharing a vertex) restricted to a random half -> cubic monomials {0, e, f}
    E = list(itertools.combinations(range(25), 2))
    quad = [(i, j) for i in range(1, len(E)) for j in range(i + 1, len(E)) if set(E[i]) & set(E[j]) and rng.random() < 0.5]
    fams.append(("x_0 * (dense quadratic), N = 300", len(E), [(0, i, j) for i, j in quad]))
    # product of three linear forms L1 L2 L3 with disjoint supports of size 30: all monomials (a, b, c), a in S1, b in S2, c in S3
    S = [list(range(30 * t, 30 * t + 30)) for t in range(3)]
    fams.append(("L1 L2 L3 (supports 30 each), N = 300", 300, [(a, b, c) for a in S[0] for b in S[1] for c in S[2]]))
    for name, N, mons in fams:
        ranks = [support_rank(N, mons, rng) for _ in range(6)]
        fac = sum((1 - pi0) ** (r / 2) for r in ranks) / len(ranks)
        print("%-42s monomials %6d: support ranks %s, mean factor E(1 - pi_0)^(sigma/2) = %.3e" % (name, len(mons), ranks, fac), flush=True)
