"""Round 1703 (R743): level split of the planted difference at p = 1/2, n = 6, k = 3.
planted - null = sum over nonempty S of hat F(S) (-1)^abs(S) Pr[S subset E(K)] (R732). Level 1 = -rho sum_e hat F(e) (coin-problem term).
Level 2: abs(level-2 part) <= M_2 L_(1,2), M_2 = max over pairs of Pr[pair subset E(K)]: adjacent C(n-3,k-3)/C(n,k), disjoint C(n-4,k-4)/C(n,k).
Checks for MAJ3 on a triangle, MAJ3 on a matching and the D = 4 square wave 1[(w + c) mod 8 >= 4] on 6-edge sets (all c)."""
import itertools
import numpy as np
from math import comb

def wht(a):
    a = a.copy(); h = 1
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            x = a[i:i + h].copy(); y = a[i + h:i + 2 * h].copy(); a[i:i + h] = x + y; a[i + h:i + 2 * h] = x - y
        h *= 2
    return a / len(a)

def main():
    n, k = 6, 3
    edges = list(itertools.combinations(range(n), 2)); m = len(edges); eid = {e: i for i, e in enumerate(edges)}
    Ks = [sum(1 << eid[e] for e in itertools.combinations(K, 2)) for K in itertools.combinations(range(n), k)]
    g = np.arange(2 ** m, dtype=np.int64)
    pc = np.array([bin(s).count('1') for s in range(2 ** m)])
    prS = np.zeros(2 ** m)
    for K in Ks: prS[(g & K) == g] += 1.0 / len(Ks)
    rho = comb(k, 2) / comb(n, 2)
    adj = comb(n - 3, k - 3) / comb(n, k); dis = comb(n - 4, k - 4) / comb(n, k) if k >= 4 else 0.0
    M2 = max(adj, dis)
    # check pair probabilities
    pairs = [(1 << a) | (1 << b) for a, b in itertools.combinations(range(m), 2)]
    print('rho = %.4f, M2 adjacent = %.4f, disjoint = %.4f, observed max pair probability = %.4f' % (rho, adj, dis, max(prS[p] for p in pairs)))
    def countfun(J, table):
        w = sum(((g >> eid[e]) & 1) for e in J)
        return 1.0 - 2.0 * np.array(table)[w]
    cases = [('MAJ3 triangle', [(0, 1), (0, 2), (1, 2)], [0, 0, 1, 1]), ('MAJ3 matching', [(0, 1), (2, 3), (4, 5)], [0, 0, 1, 1])]
    for J in ([(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [(0, 1), (2, 3), (4, 5), (0, 2), (1, 4), (3, 5)]):
        for c in range(8):
            cases.append(('square wave c=%d on %s' % (c, 'K4' if J[1] == (0, 2) else 'matching+3'), J, [1 if (w + c) % 8 >= 4 else 0 for w in range(7)]))
    worst = 0.0
    for name, J, table in cases:
        F = countfun(J, table)
        Fh = wht(F)
        null = F.mean(); planted = np.mean([F[g | K].mean() for K in Ks])
        terms = Fh * ((-1.0) ** pc) * prS; terms[0] = 0
        worst = max(worst, abs((planted - null) - terms.sum()))
        l1 = terms[pc == 1].sum(); coin = -rho * Fh[pc == 1].sum()
        l2 = terms[pc == 2].sum(); L12 = np.abs(Fh[pc == 2]).sum(); rest = terms[pc >= 3].sum()
        print('%-34s diff %+.5f | level1 %+.5f (coin -rho sum %+.5f) | level2 %+.5f bound M2 L12 = %.5f | levels>=3 %+.5f' % (name, planted - null, l1, coin, l2, M2 * L12, rest))
        assert abs(l1 - coin) < 1e-12 and abs(l2) <= M2 * L12 + 1e-12
    print('identity error %.2e' % worst)

if __name__ == '__main__':
    main()
