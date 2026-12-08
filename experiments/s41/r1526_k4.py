"""Round 1526: rank of M[U, U] (R568, d = 6) for the 4-clique parity on K_n (monomials: the 6 edges of each 4-set).
   Directions h_1..h_4 iterated as in R568 (Bernoulli(1/2) on the current U, Bernoulli(2 pi (1 - pi)) elsewhere with
   pi = p, p_*, p_**, ...); entry (a, b) of M sums, over 4-cliques containing edges a and b, the determinant over F2 of
   the 4 x 4 matrix (h_j(e_i)) of the remaining four edges (the sum over bijections)."""
import itertools, math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits

p = math.exp(-2)


def det4(m):
    # determinant over F2 of a 4 x 4 0/1 matrix (= permanent mod 2)
    tot = 0
    for perm in itertools.permutations(range(4)):
        prod = 1
        for i in range(4):
            prod &= m[i][perm[i]]
        tot ^= prod
    return tot


def run(n, rng):
    E = list(itertools.combinations(range(n), 2))
    idx = {e: i for i, e in enumerate(E)}
    N = len(E)
    pis = [p] * N
    U = set()
    hs = []
    for j in range(4):
        h = [0] * N
        for i in range(N):
            if i in U:
                h[i] = rng.random() < 0.5
            else:
                h[i] = rng.random() < 2 * pis[i] * (1 - pis[i])
        for i in range(N):
            if i not in U:
                if h[i]:
                    U.add(i)
                else:
                    pis[i] = pis[i] ** 2 / (pis[i] ** 2 + (1 - pis[i]) ** 2)
        hs.append(h)
    rows = [0] * N
    for Q in itertools.combinations(range(n), 4):
        es = [idx[e] for e in itertools.combinations(Q, 2)]
        for a, b in itertools.combinations(es, 2):
            rest = [e for e in es if e not in (a, b)]
            if det4([[hs[j][e] for j in range(4)] for e in rest]):
                rows[a] ^= 1 << b
                rows[b] ^= 1 << a
    Ul = sorted(U)
    sub = [sum(1 << t for t, j in enumerate(Ul) if rows[i] >> j & 1) for i in Ul]
    return len(U), rank_bits(sub), N


if __name__ == "__main__":
    rng = random.Random(1526)
    for n in (10, 14, 18):
        res = [run(n, rng) for _ in range(3)]
        print("n = %d (N = %d edges): (|U|, rank M[U,U]) = %s" % (n, res[0][2], [(u, r) for u, r, _ in res]), flush=True)
