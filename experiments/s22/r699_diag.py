# Round 699: 'diagonal restrictions'. Does T_Z (tight, value degree 2) with Q = r always have B (r x n_b),
# C (r x n_c) such that every a-group matrix B T_p C^T is diagonal and the d x r matrix of diagonals has rank r?
# (Then Lemma K' applies: a zero column of A can be created; iterating reduces to the full case.)
import sys, random, time, itertools
from collections import Counter
from pysat.solvers import Cadical153
from pysat.formula import IDPool
import r663_claw as R
from r666_lin import tight_lp
def diag_restriction(H, dims, r):
    d, nb, nc = dims
    pool = IDPool(); cl = []
    B = [[pool.id(('B', i, b)) for b in range(nb)] for i in range(r)]; C = [[pool.id(('C', i, c)) for c in range(nc)] for i in range(r)]
    def AND(*xs):
        v = pool.id(('and',) + xs); cl.extend([[-v, x] for x in xs]); cl.append([v] + [-x for x in xs]); return v
    def xorv(lits):
        if not lits:
            z = pool.id(('zero',)); cl.append([-z]); return z
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        return cur
    D = {}
    for p in range(d):
        cells = [x for x in H if x[0] == p]
        for i in range(r):
            for j in range(r):
                s = xorv([AND(B[i][x[1]], C[j][x[2]]) for x in cells])
                if i != j: cl.append([-s])
                else: D[(p, i)] = s
    E = [[pool.id(('E', i, p)) for p in range(d)] for i in range(r)]   # E (r x d) with E D = I_r  => rank D = r
    for i in range(r):
        for j in range(r):
            s = xorv([AND(E[i][p], D[(p, j)]) for p in range(d)]); cl.append([s] if i == j else [-s])
    S = Cadical153(bootstrap_with=cl); res = S.solve(); S.delete(); return res
if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1])); t0 = time.time(); st = Counter()
    while time.time() - t0 < float(sys.argv[2]):
        n = rng.randint(3, 6); m = rng.randint(4, min(10, n * n)); H = set()
        while len(H) < m:
            a, b = rng.randrange(n), rng.randrange(n); H.add((a, b, 3 * n - a - b))
        H = list(H)
        if max(max(Counter(e[f] for e in H).values()) for f in range(3)) > 2: continue
        H, dims = R.relabel(H)
        if not tight_lp(H): continue
        r = R.nuind(H)   # = Q on these supports (C642 data)
        if r < 1: continue
        ok = diag_restriction(H, dims, r); st[('full' if r == dims[0] else 'non-full', 'diagonal restriction of rank Q', ok)] += 1
        if not ok: print('NO DIAGONAL RESTRICTION', H, r, flush=True)
    print('STATS', dict(sorted(st.items(), key=str)))
