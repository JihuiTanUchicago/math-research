"""Round 1699 (R739): the restriction form of the planted difference at p = 1/2.
For each k-set K let G_K(z) = E over the edges outside E(K) of F(z on E(K), y elsewhere) and Delta_K = G_K(all ones) - E_z G_K(z).
Identity: E_planted F - E_null F = E_K Delta_K. Checks at n = 6, k = 3 for random degree <= 3 f, random quadratics, the triangle parity and MAJ of 3
edges; statistics: |E_K Delta_K| (= Adv), E_K |Delta_K|, max_K |Delta_K|, and the fraction of K with Delta_K != 0."""
import itertools, random
import numpy as np

def main():
    rng = random.Random(1699); n, k = 6, 3
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    g = np.arange(2 ** m, dtype=np.int64)
    def poly(monos):
        f = np.zeros(2 ** m, dtype=np.int64)
        for mo in monos: f ^= ((g & mo) == mo).astype(np.int64)
        return 1.0 - 2.0 * f
    cases = [('MAJ3 on edges 01,02,12', [(1 << eid[(0, 1)]) | (1 << eid[(0, 2)]), (1 << eid[(0, 1)]) | (1 << eid[(1, 2)]), (1 << eid[(0, 2)]) | (1 << eid[(1, 2)])]),
             ('MAJ3 on a matching 01,23,45', [(1 << eid[(0, 1)]) | (1 << eid[(2, 3)]), (1 << eid[(0, 1)]) | (1 << eid[(4, 5)]), (1 << eid[(2, 3)]) | (1 << eid[(4, 5)])]),
             ('triangle parity', [sum(1 << eid[e] for e in itertools.combinations(T, 2)) for T in itertools.combinations(range(n), 3)])]
    for t in range(3):
        cases.append(('random quadratic #%d' % t, [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2) if rng.random() < 0.5] + [1 << a for a in range(m) if rng.random() < 0.5]))
    worst = 0.0
    for name, monos in cases:
        F = poly(monos)
        null = F.mean(); planted = np.mean([F[g | K].mean() for K in Ks])
        deltas = []
        for K in Ks:
            # G_K(1) = mean of F over graphs containing E(K); E_z G_K(z) = overall mean
            deltas.append(F[(g & K) == K].mean() - null)
        deltas = np.array(deltas)
        worst = max(worst, abs((planted - null) - deltas.mean()))
        print('%-30s Adv %.4f  E_K|Delta_K| %.4f  max|Delta_K| %.4f  fraction of K with Delta != 0: %.3f' % (name, abs(planted - null), np.abs(deltas).mean(), np.abs(deltas).max(), (np.abs(deltas) > 1e-12).mean()))
    print('identity error (planted - null versus E_K Delta_K): %.2e' % worst)

if __name__ == '__main__':
    main()
