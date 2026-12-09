"""Round 1691 (R731): exact GF(2) degree of clique detection on small graphs, versus the clique-count parity.
f_{n,k}(G) = 1 if G (on n vertices, edge variables in lexicographic order) contains a k-clique. ANF by the GF(2) Moebius transform;
degree = max weight of a monomial with coefficient 1. Also the number of monomials and the degree of the clique-count parity (C(k,2))."""
import itertools, math
import numpy as np

def anf(vals):
    a = vals.copy(); n = int(math.log2(len(a)))
    for i in range(n):
        step = 1 << i
        for start in range(0, len(a), step << 1):
            a[start + step:start + 2 * step] ^= a[start:start + step]
    return a

def main():
    for n, k in ((4, 3), (5, 3), (6, 3), (5, 4), (6, 4)):
        edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
        cl = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
        g = np.arange(2 ** m, dtype=np.int64)
        f = np.zeros(2 ** m, dtype=np.uint8); par = np.zeros(2 ** m, dtype=np.uint8)
        for c in cl:
            hit = ((g & c) == c).astype(np.uint8)
            f |= hit; par ^= hit
        A = anf(f); P = anf(par)
        pop = np.array([bin(i).count('1') for i in range(2 ** m)])
        degf = int(pop[A == 1].max()); degp = int(pop[P == 1].max())
        print('n = %d k = %d: edges %d; deg_GF2(k-clique exists) = %d, monomials %d; deg(clique-count parity) = %d, monomials %d' % (n, k, m, degf, int(A.sum()), degp, int(P.sum())))

if __name__ == '__main__':
    main()
