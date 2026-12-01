"""Round 535: partition rank of set-multilinear 4-tensors over F2 (exact, SAT over all multisets of term types) versus the slice-cover bound
(least number of slices (group i, index a) covering the support; Sawin-Tao type lower bound for slice rank on antichain supports).
Term types: (1,3) with the linear factor in group i (4 types), (2,2) with split {1,2}|{3,4}, {1,3}|{2,4}, {1,4}|{2,3} (3 types)."""
import itertools, random, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
SPLITS = [((0,), (1, 2, 3)), ((1,), (0, 2, 3)), ((2,), (0, 1, 3)), ((3,), (0, 1, 2)), ((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
def ok(T, n, types):
    pool = IDPool(); cl = []
    cells = list(itertools.product(range(n), repeat=4))
    P = []
    for t, (S1, S2) in enumerate(types):
        A = {idx: pool.id(('A', t, idx)) for idx in itertools.product(range(n), repeat=len(S1))}
        B = {idx: pool.id(('B', t, idx)) for idx in itertools.product(range(n), repeat=len(S2))}
        P.append((S1, S2, A, B))
    def AND(x, y):
        v = pool.id(('and', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); return v
    for c in cells:
        lits = [AND(A[tuple(c[i] for i in S1)], B[tuple(c[i] for i in S2)]) for S1, S2, A, B in P]
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if c in T else [-cur])
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
def prk(T, n, smax=4):
    for s in range(1, smax + 1):
        for types in itertools.combinations_with_replacement(range(7), s):
            if ok(T, n, [SPLITS[t] for t in types]): return s, types
    return None, None
def slice_cover(T, n):
    slices = [(i, a) for i in range(4) for a in range(n)]
    for k in range(0, 9):
        for C in itertools.combinations(slices, k):
            if all(any(c[i] == a for i, a in C) for c in T): return k
def antichain(T): return all(not (b != a and all(x <= y for x, y in zip(b, a))) for a in T for b in T)
rng = random.Random(int(sys.argv[1])); n = int(sys.argv[2]); trials = int(sys.argv[3])
t0 = time.time(); done = 0
while done < trials:
    T = {c for c in itertools.product(range(n), repeat=4) if rng.random() < float(sys.argv[4])}
    if not T or not antichain(T): continue
    done += 1
    p, ty = prk(T, n); sc = slice_cover(T, n)
    print(f'n={n} |T|={len(T)} antichain: partition rank {p} (types {ty}), slice cover {sc} {"(2,2) HELPS" if p is not None and p < sc else ""} ({time.time()-t0:.0f}s)', flush=True)
