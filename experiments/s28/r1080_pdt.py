# Round 1080 (item 41, Res(+)): exact parity-decision-tree depth (= depth of tree-like Res(+) refutations, Itsykson-Sokolov)
# versus ordinary decision-tree depth (= tree-like resolution depth) for the falsified-clause search problem of small CNFs.
# States: affine subspaces of F_2^n given as bitmasks of their points. depth(V) = 0 if some clause is falsified on all of V.
import random, sys
from functools import lru_cache
def run(n, clauses, parity=True):
    N = 1 << n
    def pts_mask(pred): 
        m = 0
        for x in range(N):
            if pred(x): m |= 1 << x
        return m
    # falsifying set of a clause: all literals false
    fals = []
    for cl in clauses:
        fals.append(pts_mask(lambda x, cl=cl: all(((x >> (abs(l)-1)) & 1) == (0 if l > 0 else 1) for l in cl)))
    forms = list(range(1, N)) if parity else [1 << i for i in range(n)]
    half = [(pts_mask(lambda x, f=f: bin(x & f).count("1") % 2 == 0)) for f in forms]
    full = (1 << N) - 1
    sys.setrecursionlimit(10000)
    @lru_cache(maxsize=None)
    def depth(V):
        for F in fals:
            if V & ~F == 0: return 0
        best = 10**9
        for H in half:
            a, b = V & H, V & ~H & full
            if a == 0 or b == 0: continue
            d = 1 + max(depth(a), depth(b))
            if d < best: best = d
        return best
    return depth(full)
def random_unsat_3cnf(n, m, seed):
    rng = random.Random(seed)
    while True:
        cls = [tuple(v * rng.choice([1, -1]) for v in rng.sample(range(1, n+1), 3)) for _ in range(m)]
        # unsat check
        falsifies = lambda x, c: all(((x >> (abs(l)-1)) & 1) == (0 if l > 0 else 1) for l in c)
        if all(any(falsifies(x, c) for c in cls) for x in range(1 << n)):
            return cls
        m += 1
def php(m, h):
    # pigeons m, holes h, var p_{i,j} index i*h + j + 1
    v = lambda i, j: i*h + j + 1
    cls = [tuple(v(i, j) for j in range(h)) for i in range(m)]
    cls += [(-v(i, j), -v(k, j)) for j in range(h) for i in range(m) for k in range(i+1, m)]
    return m*h, cls
if __name__ == "__main__":
    n, cls = php(3, 2)
    print(f"PHP 3->2 (n={n}): DT depth {run(n, cls, False)}, PDT depth {run(n, cls, True)}", flush=True)
    for seed in range(5):
        cls = random_unsat_3cnf(6, 30, seed)
        print(f"random 3-CNF n=6 m={len(cls)} seed {seed}: DT {run(6, cls, False)}, PDT {run(6, cls, True)}", flush=True)
    for seed in range(3):
        cls = random_unsat_3cnf(7, 40, seed)
        print(f"random 3-CNF n=7 m={len(cls)} seed {seed}: DT {run(7, cls, False)}, PDT {run(7, cls, True)}", flush=True)
