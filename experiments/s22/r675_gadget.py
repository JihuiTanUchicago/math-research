# Round 675: is Q_F2(one-clause R136 gadget) = 6 = nu_ind?  The gadget has format 7 x 8 x 9, so Q >= 7 iff there are
# B (7x8), C (7x9) with B T_p C^T diagonal for every a-slice T_p (7 slices) and the 7x7 matrix D of diagonals
# invertible (then A = D^{-1}-type change of basis finishes). Encoded with an inverse E: D E = I.
import io, contextlib, itertools, time, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, support
import r663_claw as R
def Q_format(H0):
    H, dims = R.relabel(H0)
    # order factors so that the smallest dimension is the slicing factor
    perm = sorted(range(3), key=lambda f: dims[f]); H = [tuple(c[f] for f in perm) for c in H]; dims = [dims[f] for f in perm]
    r = dims[0]; n1, n2 = dims[1], dims[2]
    pool = IDPool(); cl = []
    B = [[pool.id(('B', i, b)) for b in range(n1)] for i in range(r)]
    C = [[pool.id(('C', i, c)) for c in range(n2)] for i in range(r)]
    def AND(*xs):
        v = pool.id(('and',) + xs); cl.extend([[-v, x] for x in xs]); cl.append([v] + [-x for x in xs]); return v
    def XOR(lits, val):
        if not lits:
            if val: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if val else [-cur])
    def xorvar(lits):
        if not lits:
            v = pool.id(('zero',)); cl.append([-v]); return v
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        return cur
    D = {}
    for p in range(r):
        cells = [(b, c) for (a, b, c) in H if a == p]
        for i in range(r):
            for j in range(r):
                lits = [AND(B[i][b], C[j][c]) for b, c in cells]
                if i != j: XOR(lits, 0)
                else: D[(p, i)] = xorvar(lits)
    Einv = [[pool.id(('E', i, j)) for j in range(r)] for i in range(r)]
    for p in range(r):
        for q in range(r):
            XOR([AND(D[(p, i)], Einv[i][q]) for i in range(r)], 1 if p == q else 0)
    t = time.time(); S = Cadical153(bootstrap_with=cl); res = S.solve()
    return res

if __name__ == '__main__':
    tests = {'<3>': [(0,0,0),(1,1,1),(2,2,2)], 'claw (Q=2)': [(0,0,0),(0,1,1),(1,0,2),(2,2,0)],
             'triangular <3> + e012 (Q=3? format)': [(0,0,0),(1,1,1),(2,2,2),(0,1,2)],
             'W (3 cells, 2x2x2, Q=1)': [(0,0,1),(0,1,0),(1,0,0)]}
    for k, H0 in tests.items(): print(k, '-> Q >= min dim:', Q_format(H0))
    V, E = build(3, [(1, 2, 3)]); H0 = support(V, E)
    t = time.time(); print('one-clause gadget: Q >= 7 over F2:', Q_format(H0), 'time %.1fs' % (time.time() - t))
    V, E = build(3, [(1, -2, 3)]); print('one-clause gadget (mixed signs): Q >= min dim:', Q_format(support(V, E)), R.relabel(support(V, E))[1])
