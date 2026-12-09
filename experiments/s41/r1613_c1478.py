"""Round 1613 (R655): targeted search for counterexamples to C1478 at N = 7, 8:
Delta(T) = sum over v of (a([N]) - a([N] - {v})) / a([N]) <= 3 ?
Starts: random sums of K monomials x_a y_b z_c (monomial-dense forms, K in 2..10), sums of disjoint and
overlapping monomial blocks, and random dense forms; hill climbing by single-entry flips maximizing Delta."""
import random, math, sys
sys.path.insert(0, '.')
from r1601_bootstrap import arank_S

def delta(T, N):
    A = arank_S(T, N, range(N))
    if A < 1e-9: return None
    return sum(A - arank_S(T, N, [u for u in range(N) if u != v]) for v in range(N)) / A

def monos(N, K, rng, distinct):
    T = [[[0] * N for _ in range(N)] for _ in range(N)]
    for _ in range(K):
        if distinct: a, b, c = rng.sample(range(N), 3)
        else: a, b, c = rng.randrange(N), rng.randrange(N), rng.randrange(N)
        T[a][b][c] ^= 1
    return T

def climb(T, N, rng, iters):
    r = delta(T, N) or 0
    for _ in range(iters):
        a, b, c = rng.randrange(N), rng.randrange(N), rng.randrange(N)
        T[a][b][c] ^= 1
        r2 = delta(T, N)
        if r2 is not None and r2 >= r: r = r2
        else: T[a][b][c] ^= 1
    return r

def _main():
    rng = random.Random(1613)
    for N, starts, iters in ((7, 30, 60), (8, 8, 25)):
        best = 0; worst_start = 0; n = 0
        for st in range(starts):
            K = rng.randint(1, 10); T = monos(N, K, rng, st % 2 == 0)
            d0 = delta(T, N)
            if d0 is None: continue
            n += 1; worst_start = max(worst_start, d0)
            best = max(best, climb(T, N, rng, iters))
        print('N', N, 'starts', n, 'max Delta at start', round(worst_start, 4), 'max Delta after climbing', round(best, 4))

if __name__ == '__main__':
    _main()
