# Round 819: simulated annealing for min over cell-to-slice assignments of B = sum over legs of nu_ind(part) (r819_split.py).
import sys, random, math, itertools, time
from r814_ess import nu_ind
from r644_sat import build, support
from r819_split import B
def anneal(cells, steps, rng, T0=1.0):
    a = [rng.randrange(3) for _ in cells]; cur = B(cells, a); best = cur
    for t in range(steps):
        T = T0 * (1 - t / steps) + 0.01
        i = rng.randrange(len(cells)); l = rng.randrange(3)
        if l == a[i]: continue
        old = a[i]; a[i] = l; v = B(cells, a)
        if v <= cur or rng.random() < math.exp((cur - v) / T): cur = v; best = min(best, cur)
        else: a[i] = old
    return best
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
V, E = build(3, [(1, 2, 3), (-1, -2, -3)]); cells = support(V, E)
res = [anneal(cells, int(sys.argv[1]), rng) for _ in range(4)]
print('2 clauses nu_ind', nu_ind(cells), 'annealing minima', res, flush=True)
