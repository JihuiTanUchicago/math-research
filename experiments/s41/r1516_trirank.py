"""Round 1516: rank over F2 of the alternating matrix of D_h t for the triangle parity t(x) = sum over triangles of
   x_ab x_ac x_bc on K_n (edge variables): (M_h)_(ab, ac) = h_bc for edges sharing a vertex, 0 otherwise. h has iid
   Bernoulli(s) coordinates, s = 2p(1-p), p = e^(-2). Compares rank/2 with 2 J_*, J_* = |E(K)| + k (n - k) = number of
   edges meeting the clique (the coordinates on which g_K depends for the triangle parity)."""
import itertools, math, random, sys


def rank_bits(rows):
    rows = [r for r in rows if r]
    rk = 0
    piv = {}
    for r in rows:
        while r:
            top = r.bit_length() - 1
            if top in piv:
                r ^= piv[top]
            else:
                piv[top] = r
                rk += 1
                break
    return rk


def sample_rank(n, s, rng):
    E = list(itertools.combinations(range(n), 2))
    idx = {e: i for i, e in enumerate(E)}
    h = {e: (rng.random() < s) for e in E}
    rows = [0] * len(E)
    for a, b, c in itertools.combinations(range(n), 3):
        for (e, f, g) in (((a, b), (a, c), (b, c)), ((a, b), (b, c), (a, c)), ((a, c), (b, c), (a, b))):
            if h[g]:
                i, j = idx[e], idx[f]
                rows[i] ^= 1 << j
                rows[j] ^= 1 << i
    return rank_bits(rows), len(E)


if __name__ == "__main__":
    p = math.exp(-2)
    s = 2 * p * (1 - p)
    pstar = p * p / (p * p + (1 - p) ** 2)
    rng = random.Random(1516)
    print("s = %.4f, p_* = %.5f, decay base 1 - 2 p_*^2 = %.6f" % (s, pstar, 1 - 2 * pstar ** 2))
    for n in (30, 50, 80):
        ranks = []
        reps = 3 if n < 80 else 2
        for _ in range(reps):
            r, N = sample_rank(n, s, rng)
            ranks.append(r)
        rmin = min(ranks)
        line = "n = %d, N = %d edges: rank(D_h t) samples %s (rank/N = %.3f)" % (n, N, ranks, rmin / N)
        for delta in (0.3, 0.4, 0.5):
            k = round(n ** delta)
            J = k * (k - 1) // 2 + k * (n - k)
            expo = rmin / 2 - 2 * J
            line += "; delta %.1f: k = %d, J_* = %d, rank/2 - 2 J_* = %d" % (delta, k, J, expo)
        print(line, flush=True)
