# Round 670: C669 <=> for every claw-patterned C in (F^r)^{(x)3}, Q(<r> - C) >= r - 2.
# C = a(x)b(x)g + a(x)b2(x)g2 + d(x)b(x)e + z(x)h(x)g  (centre a b g; leaves share a, b, g).
# F2 random test, preferring the hard case (centre covers no diagonal index, no cheap kill).
import sys, random, itertools, time
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool

def Qge_dense(T, r, s):
    pool = IDPool(); cl = []
    A = [[pool.id(('A', i, a)) for a in range(r)] for i in range(s)]
    B = [[pool.id(('B', i, a)) for a in range(r)] for i in range(s)]
    C = [[pool.id(('C', i, a)) for a in range(r)] for i in range(s)]
    cells = [(a, b, c) for a in range(r) for b in range(r) for c in range(r) if T[a, b, c]]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i in range(s):
        for j in range(s):
            for k in range(s):
                lits = [AND3(A[i][a], B[j][b], C[k][c]) for (a, b, c) in cells]
                if not lits:
                    if i == j == k: return False
                    continue
                cur = lits[0]
                for x in lits[1:]:
                    y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
                cl.append([cur] if i == j == k else [-cur])
    S = Cadical153(bootstrap_with=cl); res = S.solve(); S.delete(); return res

def rk1(u, v, w): return np.einsum('i,j,k->ijk', u, v, w) % 2

if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); r = int(sys.argv[2]); T0 = float(sys.argv[3]); t0 = time.time()
    tests = hard = fails = 0
    I = np.zeros((r, r, r), dtype=int)
    for i in range(r): I[i, i, i] = 1
    while time.time() - t0 < T0:
        a, b, g, b2, g2, d, e, z, h = [rng.integers(0, 2, r) for _ in range(9)]
        if not (a.any() and b.any() and g.any()): continue
        cov = any(a[i] and b[i] and g[i] for i in range(r))
        C = (rk1(a, b, g) + rk1(a, b2, g2) + rk1(d, b, e) + rk1(z, h, g)) % 2
        T = (I + C) % 2
        if cov and rng.random() < 0.8: continue  # covered case is proved; sample mostly the open case
        ok = Qge_dense(T, r, r - 2); tests += 1; hard += (not cov)
        if not ok:
            fails += 1; print('FAIL', [list(x) for x in (a, b, g, b2, g2, d, e, z, h)], flush=True)
    print('r', r, 'tests', tests, 'centre-uncovered', hard, 'fails', fails)
