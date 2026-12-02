# Round 703: single-entry case of R151 (L = E_jk). Does a zero-column restriction exist (column p in supp kappa)
# when only few rows of B, C may change? Variants: (a) row j of B free; (b) row k of C free; (c) both;
# (d) some single row of B or C free (any index); (e) row j of B and row k of C free, any p.
import sys, random, time, itertools
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
def model_rows(dims, cells, r, fix, zp):
    # fix: dict f -> (matrix, set of free rows)
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    for f, (F, free) in fix.items():
        for i in range(r):
            if i in free: continue
            for v in range(dims[f]): cl.append([M[f][i][v]] if F[i, v] else [-M[f][i][v]])
    for i in range(r): cl.append([-M[0][i][zp]])
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    S = Cadical153(bootstrap_with=cl); ok = S.solve(); S.delete(); return ok
rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
while time.time() - t0 < float(sys.argv[2]):
    n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); H = set()
    while len(H) < m:
        a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
    H = list(H)
    if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
    H, dims = R.relabel(H)
    if not tight_lp(H): continue
    r = R.nuind(H); d = dims[0]
    if r < 2 or r != d - 1 or r > 4: continue
    out = model(dims, H, r)
    if out is None: continue
    A, B, C = out
    if any(not A[:, p].any() for p in range(d)): continue
    Ms = []
    for p in range(d):
        T = np.zeros((dims[1], dims[2]), dtype=int)
        for x in H:
            if x[0] == p: T[x[1], x[2]] = 1
        Ms.append((B @ T @ C.T) % 2)
    if rank2([M.flatten() for M in Ms]) < d: continue
    offs = [(j, k) for j in range(r) for k in range(r) if j != k and any(M[j, k] for M in Ms)]
    if len(offs) != 1: continue
    j, k = offs[0]
    kap = [p for p in range(d) if Ms[p][j, k]]
    a = any(model_rows(dims, H, r, {1: (B, {j}), 2: (C, set())}, p) for p in kap)
    b = any(model_rows(dims, H, r, {1: (B, set()), 2: (C, {k})}, p) for p in kap)
    c = a or b or any(model_rows(dims, H, r, {1: (B, {j}), 2: (C, {k})}, p) for p in kap)
    e = c or any(model_rows(dims, H, r, {1: (B, {j}), 2: (C, {k})}, p) for p in range(d))
    dd = a or b or any(model_rows(dims, H, r, {1: (B, {i}), 2: (C, set())}, p) or model_rows(dims, H, r, {1: (B, set()), 2: (C, {i})}, p) for i in range(r) for p in range(d))
    st[('a Bj', a, 'b Ck', b, 'c both', c, 'e both any p', e, 'd one row any', dd)] += 1
    if sum(st.values()) % 100 == 0: print('PARTIAL', dict(sorted(st.items(), key=str)), flush=True)
print('STATS', dict(sorted(st.items(), key=str)))
