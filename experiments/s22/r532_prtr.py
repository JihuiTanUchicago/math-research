"""Round 532: search for pr(T) < tr(T) over F2 for n1 x n2 x n3 tensors (pr = Chow/product rank of the set-multilinear cubic as a formal
polynomial; tr = tensor rank). For each T: tr by SAT; then is there a Chow decomposition with tr - 1 products (budgeted)? SAT answers are
re-expanded and checked."""
import itertools, random, sys, time
from collections import Counter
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
def trank(A, dims, smax=9):
    n1, n2, n3 = dims
    for s in range(1, smax + 1):
        pool = IDPool(); cl = []
        a = [[pool.id(('a', i, x)) for x in range(n1)] for i in range(s)]
        b = [[pool.id(('b', i, x)) for x in range(n2)] for i in range(s)]
        c = [[pool.id(('c', i, x)) for x in range(n3)] for i in range(s)]
        for i0, j0, k0 in itertools.product(range(n1), range(n2), range(n3)):
            xor_eq(cl, pool, [AND(cl, pool, a[i][i0], b[i][j0], c[i][k0]) for i in range(s)], 1 if (i0, j0, k0) in A else 0)
        sv = Cadical153(bootstrap_with=cl); r = sv.solve(); sv.delete()
        if r: return s
def chow(f, N, s, budget):
    pool = IDPool(); cl = []
    L = [[[pool.id(('l', i, c, x)) for x in range(N)] for c in range(3)] for i in range(s)]
    for mono in itertools.combinations_with_replacement(range(N), 3):
        lits = []
        for i in range(s):
            for perm in set(itertools.permutations(mono)):
                lits.append(AND(cl, pool, L[i][0][perm[0]], L[i][1][perm[1]], L[i][2][perm[2]]))
        xor_eq(cl, pool, lits, 1 if mono in f else 0)
    sv = Cadical153(bootstrap_with=cl); sv.conf_budget(budget); r = sv.solve_limited()
    if r is None: sv.delete(); return 'UNK'
    if not r: sv.delete(); return 'UNSAT'
    M = set(x for x in sv.get_model() if x > 0); sv.delete()
    got = Counter()
    for i in range(s):
        forms = [[x for x in range(N) if L[i][c][x] in M] for c in range(3)]
        for x, y, z in itertools.product(*forms): got[tuple(sorted((x, y, z)))] ^= 1
    assert {m for m, v in got.items() if v} == set(f), 'Chow decomposition failed re-expansion'
    return 'SAT'
if __name__ == '__main__':
    dims = tuple(map(int, sys.argv[1].split('x'))); mode = sys.argv[2]; budget = int(float(sys.argv[3]))
    n1, n2, n3 = dims; N = n1 + n2 + n3
    cells = list(itertools.product(range(n1), range(n2), range(n3)))
    if mode == 'all': masks = range(1, 1 << len(cells))
    else:
        rng = random.Random(int(sys.argv[4])); masks = [rng.randrange(1, 1 << len(cells)) for _ in range(int(sys.argv[5]))]
    stat = Counter(); t0 = time.time(); found = []
    for mask in masks:
        A = {cells[i] for i in range(len(cells)) if mask >> i & 1}
        tr = trank(A, dims)
        if tr == 1: stat[(tr, 'trivial')] += 1; continue
        f = {tuple(sorted((i, n1 + j, n1 + n2 + k))) for i, j, k in A}
        r = chow(f, N, tr - 1, budget); stat[(tr, r)] += 1
        if r == 'SAT': found.append(sorted(A)); print('COUNTEREXAMPLE pr < tr:', sorted(A), 'tr =', tr, flush=True)
    print(f'{dims} {mode}: {len(masks)} tensors, (tr, result for tr-1 products): {dict(sorted(stat.items()))} ({time.time()-t0:.0f}s)', flush=True)
