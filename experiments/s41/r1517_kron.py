"""Round 1517: lower bound for rank(D_h t) via the principal submatrix on the bipartite edges A x B (A, B a partition of
   the vertices): (M_h)_((a,b),(a,b')) = h_bb', (M_h)_((a,b),(a',b)) = h_aa', i.e. the Kronecker sum H_A (x) I + I (x) H_B of
   the h-adjacency matrices of A and B. Reports its rank against |A||B| for random h ~ Bernoulli(s)."""
import math, random, sys
sys.path.insert(0, 'experiments/s41')
from r1516_trirank import rank_bits


def kron_rank(n, s, rng):
    A = list(range(n // 2))
    B = list(range(n // 2, n))
    hA = {(x, y): rng.random() < s for x in A for y in A if x < y}
    hB = {(x, y): rng.random() < s for x in B for y in B if x < y}
    hh = lambda d, x, y: d[(min(x, y), max(x, y))]
    idx = {(a, b): i for i, (a, b) in enumerate((a, b) for a in A for b in B)}
    rows = [0] * len(idx)
    for (a, b), i in idx.items():
        r = 0
        for b2 in B:
            if b2 != b and hh(hB, b, b2):
                r |= 1 << idx[(a, b2)]
        for a2 in A:
            if a2 != a and hh(hA, a, a2):
                r |= 1 << idx[(a2, b)]
        rows[i] = r
    return rank_bits(rows), len(idx)


if __name__ == "__main__":
    p = math.exp(-2)
    s = 2 * p * (1 - p)
    rng = random.Random(1517)
    for n in (20, 40, 60, 80):
        res = [kron_rank(n, s, rng) for _ in range(3)]
        print("n = %d: rank of Kronecker sum / |A||B|: %s" % (n, ", ".join("%d/%d" % r for r in res)), flush=True)
