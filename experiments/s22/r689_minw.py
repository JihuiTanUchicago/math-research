# Round 675: is Q_F2(one-clause R136 gadget) = 6 = nu_ind?  The gadget has format 7 x 8 x 9, so Q >= 7 iff there are
# B (7x8), C (7x9) with B T_p C^T diagonal for every a-slice T_p (7 slices) and the 7x7 matrix D of diagonals
# invertible (then A = D^{-1}-type change of basis finishes). Encoded with an inverse E: D E = I.
import io, contextlib, itertools, time, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
with contextlib.redirect_stdout(io.StringIO()):
    from r644_sat import build, support
import r663_claw as R
def Q_format_minweight(H0):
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
    from pysat.card import CardEnc
    from pysat.solvers import Cadical153 as Cad
    lits = [v for row in B for v in row] + [v for row in C for v in row]
    S = Cad(bootstrap_with=cl)
    if not S.solve(): return None
    best = None
    while True:
        mdl = set(l for l in S.get_model() if l > 0)
        Bm = [[int(B[i][b] in mdl) for b in range(n1)] for i in range(r)]
        Cm = [[int(C[i][c] in mdl) for c in range(n2)] for i in range(r)]
        w = sum(map(sum, Bm)) + sum(map(sum, Cm)); best = (H, Bm, Cm, w)
        if w <= 2 * r: break
        enc = CardEnc.atmost(lits, w - 1, vpool=pool)
        S = Cad(bootstrap_with=cl + enc.clauses)
        if not S.solve(): break
    return best
