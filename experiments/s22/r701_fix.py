# Round 701b: in cases where the first restriction (A, B, C) has kerPsi = 0 (M_p independent), Lemma K needs a
# different (B, C). Test which factors must move: is there a restriction with some zero A-column and
# (i) B fixed, (ii) C fixed, (iii) both B, C fixed (impossible by R150 when kerPsi = 0; sanity check)?
import sys, random, time, itertools
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
from r698_pure import model
exec(open('r701_K.py').read().split('rng = random.Random')[0].split('from r698_pure import model')[1])  # rank2
def model_fix(dims, cells, r, fix, zp):
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    for f, F in fix.items():
        for i in range(r):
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
    r = R.nuind(H)
    if r < 1 or r >= dims[0]: continue
    out = model(dims, H, r)
    if out is None: continue
    A, B, C = out; d = dims[0]
    if any(not A[:, p].any() for p in range(d)): continue
    Ms = []
    for p in range(d):
        T = np.zeros((dims[1], dims[2]), dtype=int)
        for x in H:
            if x[0] == p: T[x[1], x[2]] = 1
        Ms.append(((B @ T @ C.T) % 2).flatten())
    if rank2(Ms) < d: continue
    res = tuple(any(model_fix(dims, H, r, fx, p) for p in range(d)) for fx in ({1: B}, {2: C}, {1: B, 2: C}))
    st[('B fixed ok, C fixed ok, both fixed ok', res)] += 1
    if not res[0] and not res[1]: st['both single fixes fail'] += 1
print('STATS', dict(sorted(st.items(), key=str)))
