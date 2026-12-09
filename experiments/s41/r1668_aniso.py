"""Round 1668: C1496 (diagonal lemma) search. For a symmetric bilinear map B: F2^n x F2^n -> F2^m let D(x) = B(x,x) (linear over F2),
d = rank D, arank(B) = -log2 Pr_{x,z}[B(x,z) = 0]. Test d <= C arank(B) + C'. Families: random symmetric B; random B with D injective
(diagonal vectors independent); greedy hill climbing minimizing arank(B) subject to rank D = n (m = n)."""
import itertools, math, random
import numpy as np

def stats(Bt, n, m, X):
    # Bt[k] = symmetric n x n matrix of coordinate k
    M = np.einsum('xa,kab,zb->xzk', X, Bt, X) % 2
    ar = -math.log2(np.all(M == 0, axis=2).mean())
    Dm = np.array([[Bt[k][a][a] for a in range(n)] for k in range(m)])
    rows = [int(''.join(map(str, Dm[:, a])), 2) for a in range(n)]
    basis = []
    for x in rows:
        for b in basis: x = min(x, x ^ b)
        if x: basis.append(x)
    return len(basis), ar

def rand_B(n, m, rng, inj=False):
    Bt = np.zeros((m, n, n), dtype=np.int64)
    for k in range(m):
        for a in range(n):
            for b in range(a + 1, n):
                Bt[k, a, b] = Bt[k, b, a] = rng.randrange(2)
    for a in range(n):
        if inj:
            for k in range(m): Bt[k, a, a] = 1 if k == a else 0
        else:
            for k in range(m): Bt[k, a, a] = rng.randrange(2)
    return Bt

def main():
    rng = random.Random(1668)
    for n in (3, 4, 5, 6):
        X = np.array([[(h >> i) & 1 for i in range(n)] for h in range(2 ** n)], dtype=np.int64)
        best = 0; bestcase = None
        for m in range(1, n + 2):
            for _ in range(300):
                inj = m >= n and rng.random() < 0.5
                d, ar = stats(rand_B(n, m, rng, inj), n, m, X)
                if ar > 0 and d / ar > best: best = d / ar; bestcase = (n, m, d, round(ar, 3))
        # hill climbing: m = n, D = identity, minimize arank by flipping off-diagonal entries
        Bt = rand_B(n, n, rng, True); d, ar = stats(Bt, n, n, X)
        for _ in range(400):
            k = rng.randrange(n); a, b = rng.sample(range(n), 2)
            Bt[k, a, b] ^= 1; Bt[k, b, a] ^= 1
            d2, ar2 = stats(Bt, n, n, X)
            if ar2 <= ar: ar = ar2
            else: Bt[k, a, b] ^= 1; Bt[k, b, a] ^= 1
        print('n =', n, 'random max d/arank = %.3f' % best, bestcase, '; hill-climb with rank D = n: min arank %.3f, ratio %.3f' % (ar, n / ar), '; diagonal example ratio %.3f' % (1 / math.log2(4 / 3)))

if __name__ == '__main__':
    main()
