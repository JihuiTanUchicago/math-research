# Round 985: KMW for k = 2 over F_2. Given N_1, N_2 (n3 x n2), a pair (y_1, y_2) is good iff N_1 y_1, N_2 y_2 are
# linearly independent modulo span{N_1 y_2, N_2 y_1}. Measure the density of good pairs among all pairs when some exist,
# for random and sparse matrices, as n grows (a density bounded below by c(q, k) would give a randomised FPT algorithm).
import itertools, random, sys
import numpy as np
def rank2(vecs):
    rows = [int(''.join(map(str, v)), 2) for v in vecs]; r = 0
    rows = [x for x in rows if x]
    while rows:
        p = max(rows); rows = [min(x, x ^ p) for x in rows if x != p]; rows = [x for x in rows if x]; r += 1
    return r
def good(N1, N2, y1, y2):
    a = N1 @ y1 % 2; b = N2 @ y2 % 2; c = N1 @ y2 % 2; d = N2 @ y1 % 2
    return rank2([a, b, c, d]) - rank2([c, d]) == 2
def density(N1, N2, n2):
    ys = [np.array(v) for v in itertools.product([0, 1], repeat=n2)]
    g = sum(good(N1, N2, y1, y2) for y1 in ys for y2 in ys)
    return g / len(ys) ** 2
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
for n in (2, 3, 4, 5, 6):
    mins = {}
    for kind, p in (('random', 0.5), ('sparse', 0.2)):
        dens = []
        for _ in range(30 if n < 6 else 8):
            N1 = np.array([[int(rng.random() < p) for _ in range(n)] for _ in range(n)])
            N2 = np.array([[int(rng.random() < p) for _ in range(n)] for _ in range(n)])
            d = density(N1, N2, n)
            if d > 0: dens.append(d)
        mins[kind] = (round(min(dens), 4) if dens else None, len(dens))
    print('n', n, 'min positive density (value, #instances with a witness):', mins, flush=True)
# structured family: N_1 = E_{11} (one entry), N_2 = E_{nn}: witnesses need y_1 with y_1[0] = 1 and y_2 with y_2[n-1] = 1 and
# off-diagonal N_1 y_2 = y_2[0] e_1, N_2 y_1 = y_1[n-1] e_n must not kill independence -> density ~ 1/4 * const.
for n in (3, 5, 7, 9):
    N1 = np.zeros((n, n), int); N1[0, 0] = 1; N2 = np.zeros((n, n), int); N2[n-1, n-1] = 1
    if n <= 7: print('E11/Enn n', n, 'density', round(density(N1, N2, n), 4), flush=True)
