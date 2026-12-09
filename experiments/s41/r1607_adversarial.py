"""Round 1607 (R649): adversarial search for min arank^(q0)(T) / arank(T) at q0 = 0.9 over trilinear forms on F2^N,
N = 4, 5, 6 (hill climbing by single-entry flips from random and structured starts), compared with the
single-monomial and diagonal values (the C1459 constant refers to the symmetric cubic normalization and is not comparable)."""
import random, math, sys
sys.path.insert(0, '.')
from r1601_bootstrap import table, f

def ratio(T, N, q):
    tab = table(T, N); A = tab[(1 << N) - 1]
    if A < 0.5: return None
    return -math.log2(f(tab, N, q)) / A

def search(N, q, rng, iters):
    best = None; bestT = None
    for start in range(4):
        if start == 0:  # disjoint monomials x_i y_i z_i
            T = [[[1 if (a == i and i == j) else 0 for j in range(N)] for i in range(N)] for a in range(N)]
        else:
            T = [[[1 if rng.random() < rng.choice([0.1, 0.2, 0.4]) else 0 for _ in range(N)] for _ in range(N)] for _ in range(N)]
        r = ratio(T, N, q)
        if r is None: continue
        for _ in range(iters):
            a, i, j = rng.randrange(N), rng.randrange(N), rng.randrange(N)
            T[a][i][j] ^= 1
            r2 = ratio(T, N, q)
            if r2 is not None and r2 <= r: r = r2
            else: T[a][i][j] ^= 1
        if best is None or r < best: best = r; bestT = [[row[:] for row in sl] for sl in T]
    return best, bestT

def _main():
    rng = random.Random(1607); q = 0.9
    print('reference: single trilinear monomial x1 y2 z3: log2(1/(1 - q^3/4))/log2(4/3) =', round(math.log2(1 / (1 - q ** 3 / 4)) / math.log2(4 / 3), 4))
    print('reference: diagonal sum x_i y_i z_i: log2(1/(1 - q/4))/log2(4/3) =', round(math.log2(1 / (1 - q / 4)) / math.log2(4 / 3), 4))
    for N, iters in ((4, 400), (5, 250), (6, 60)):
        b, T = search(N, q, rng, iters)
        tab = table(T, N)
        print('N', N, 'min ratio found', round(b, 4), 'arank', round(tab[(1 << N) - 1], 3),
              'support', sum(T[a][i][j] for a in range(N) for i in range(N) for j in range(N)))

if __name__ == '__main__':
    _main()
