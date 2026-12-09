"""Round 1694 (R734): exact maximum planted advantage (p = 1/2) over ALL GF(2) polynomials of degree <= 2 in 6 chosen edge variables,
n = 5, k = 2 and k = 3, for two edge sets: the 6 edges of K4 on {0,1,2,3}, and a mixed set (triangle 012 plus edges 03, 34, 14).
Advantage = |sum_y (P(y) - U(y)) (-1)^f(y)| over the 64 patterns of the chosen edges (only their marginal matters).
2^21 coefficient vectors (6 linear + 15 quadratic monomials), exhaustive in chunks."""
import itertools, math
import numpy as np

def run(n, k, chosen):
    c = len(chosen)
    Ks = list(itertools.combinations(range(n), k))
    P = np.zeros(2 ** c)
    for K in Ks:
        forced = [i for i, (a, b) in enumerate(chosen) if a in K and b in K]
        free = [i for i in range(c) if i not in forced]
        base = sum(1 << i for i in forced)
        for bits in range(2 ** len(free)):
            y = base
            for t, i in enumerate(free):
                if bits >> t & 1: y |= 1 << i
            P[y] += 1 / (len(Ks) * 2 ** len(free))
    diff = P - 1 / 2 ** c
    monos = [(i,) for i in range(c)] + list(itertools.combinations(range(c), 2))
    Mv = np.array([[1 if all(y >> i & 1 for i in mo) else 0 for y in range(2 ** c)] for mo in monos], dtype=np.int64)
    best = 0.0; bestc = None; nm = len(monos)
    for start in range(0, 2 ** nm, 1 << 16):
        cs = np.arange(start, start + (1 << 16), dtype=np.int64)
        C = ((cs[:, None] >> np.arange(nm)) & 1).astype(np.int64)
        f = (C @ Mv) % 2
        adv = np.abs(((1 - 2 * f) * diff).sum(axis=1))
        i = int(np.argmax(adv))
        if adv[i] > best: best = float(adv[i]); bestc = int(cs[i])
    lin = max(abs(((1 - 2 * ((np.arange(2 ** c) >> i) & 1)) * diff).sum()) for i in range(c))
    used = [monos[j] for j in range(nm) if bestc >> j & 1]
    return best, lin, used

def main():
    sets = {'K4 edges': [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 'triangle + 03, 34, 14': [(0, 1), (0, 2), (1, 2), (0, 3), (3, 4), (1, 4)]}
    for k in (2, 3):
        single = math.comb(k, 2) / math.comb(5, 2)
        for name, ch in sets.items():
            best, lin, used = run(5, k, ch)
            print('n = 5 k = %d %-22s exact max over degree <= 2: %.4f; best single edge %.4f; ratio to C(k,2)/C(n,2) = %.3f; optimal monomials %s' % (k, name, best, lin, best / single, used))

if __name__ == '__main__':
    main()
