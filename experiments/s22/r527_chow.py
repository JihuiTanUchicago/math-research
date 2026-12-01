"""Round 527: commutative Chow rank of set-multilinear cubics f = sum A_ijk x_i y_j z_k over F2 (formal polynomials) versus tensor rank of A.
Chow rank by SAT: f = sum_{s} l1 l2 l3 with l's arbitrary linear forms in all 3n variables. Tensor rank by SAT (rank-one terms a x b x c)."""
import itertools, random, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def xor_eq(cl, pool, lits, rhs):
    if not lits:
        if rhs: cl.append([])
        return
    cur = lits[0]
    for x in lits[1:]:
        y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
    cl.append([cur] if rhs else [-cur])
def AND(cl, pool, *xs):
    v = pool.id(('and',) + xs); cl.append([v] + [-x for x in xs]); cl.extend([[-v, x] for x in xs]); return v
def chow_ok(f, N, s):
    pool = IDPool(); cl = []
    L = [[[pool.id(('l', i, c, x)) for x in range(N)] for c in range(3)] for i in range(s)]
    for mono in itertools.combinations_with_replacement(range(N), 3):
        lits = []
        for i in range(s):
            for perm in set(itertools.permutations(mono)):
                lits.append(AND(cl, pool, L[i][0][perm[0]], L[i][1][perm[1]], L[i][2][perm[2]]))
        xor_eq(cl, pool, lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
def trank_ok(A, n, s):
    pool = IDPool(); cl = []
    a = [[pool.id(('a', i, x)) for x in range(n)] for i in range(s)]
    b = [[pool.id(('b', i, x)) for x in range(n)] for i in range(s)]
    c = [[pool.id(('c', i, x)) for x in range(n)] for i in range(s)]
    for i0, j0, k0 in itertools.product(range(n), repeat=3):
        lits = [AND(cl, pool, a[i][i0], b[i][j0], c[i][k0]) for i in range(s)]
        xor_eq(cl, pool, lits, 1 if (i0, j0, k0) in A else 0)
    sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete(); return r
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 2
for t in range(int(sys.argv[3]) if len(sys.argv) > 3 else 8):
    A = {(i, j, k) for i, j, k in itertools.product(range(n), repeat=3) if rng.random() < 0.5}
    if not A: continue
    f = {tuple(sorted((i, n + j, 2 * n + k))) for i, j, k in A}
    t0 = time.time()
    tr = next(s for s in range(1, n * n + 1) if trank_ok(A, n, s))
    ch = next(s for s in range(1, tr + 1) if chow_ok(f, 3 * n, s))
    print(f'n={n} trial {t}: |A|={len(A)} tensor rank {tr}, Chow rank {ch} {"EQUAL" if ch == tr else "CHOW SMALLER"} ({time.time()-t0:.1f}s)', flush=True)
