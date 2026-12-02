# Round 698: pure cells in non-full restrictions. For random tight value-degree-2 supports Z, take an F2 restriction
# (A, B, C) of T_Z to <r>, r = nu_ind(Z) (= Q). A cell x is pure at index i if its b- and c-vectors are both e_i.
# Questions: (1) does some pure cell exist?  (2) Z'' = Z minus cells with a b- or c-vector equal to e_i (index i of a
# pure cell) satisfies Q(Z'') >= r - 1; is nu_ind(Z'') <= nu_ind(Z) - 1 for some pure cell ('good')?
import sys, random, time, itertools
from collections import Counter
import numpy as np
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
def model(dims, cells, r):
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    S = Cadical153(bootstrap_with=cl)
    if not S.solve(): return None
    m = set(l for l in S.get_model() if l > 0)
    return [np.array([[int(M[f][i][v] in m) for v in range(dims[f])] for i in range(r)]) for f in range(3)]
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 6); m = rng.randint(4, min(9, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        if not tight_lp(H): continue
        nu = R.nuind(H)
        if nu < 2: continue
        out = model(dims, H, nu)
        if out is None: st['no restriction at nu (C642 fail?)'] += 1; continue
        A, B, C = out; r = nu
        full = (nu == min(dims))
        pures = []
        for x in H:
            bx, cx = B[:, x[1]], C[:, x[2]]
            if bx.sum() == 1 and cx.sum() == 1 and (bx == cx).all() and A[:, x[0]].any():
                pures.append((x, int(np.nonzero(bx)[0][0])))
        st[('full' if full else 'non-full', 'pure cell exists', bool(pures))] += 1
        good = False
        for x, i in pures:
            e = np.zeros(r, dtype=int); e[i] = 1
            Z2 = [y for y in H if not ((B[:, y[1]] == e).all() or (C[:, y[2]] == e).all())]
            nu2 = R.nuind(Z2) if Z2 else 0
            if nu2 <= nu - 1: good = True
        if pures: st[('full' if full else 'non-full', 'some pure cell good', good)] += 1
    print('STATS', dict(sorted(st.items(), key=str)))
