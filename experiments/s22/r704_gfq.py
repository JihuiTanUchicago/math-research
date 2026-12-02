# Round 704b: fullness of the 19 d = 3 obstructions over GF(q), q prime, by SAT (one-hot field elements).
# Variables A (3x3), B (3 x d2), C (3 x d3); constraints sum_{x} A[i,a] B[j,b] C[k,c] = delta_ijk.
import sys, ast, itertools, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from pysat.card import CardEnc
def full_over(H, q, r=3):
    d = [1 + max(x[f] for x in H) for f in range(3)]
    pool = IDPool(); cl = []
    def elem(name):
        vs = [pool.id((name, a)) for a in range(q)]
        cl.extend(CardEnc.equals(lits=vs, bound=1, vpool=pool).clauses); return vs
    X = [[[elem((f, i, v)) for v in range(d[f])] for i in range(r)] for f in range(3)]
    cnt = [0]
    def op(u, w, fn):
        cnt[0] += 1; z = elem(('op', cnt[0]))
        for a in range(q):
            for b in range(q): cl.append([-u[a], -w[b], z[fn(a, b)]])
        return z
    for i, j, k in itertools.product(range(r), repeat=3):
        acc = None
        for a, b, c in H:
            prod = op(op(X[0][i][a], X[1][j][b], lambda s, t: s * t % q), X[2][k][c], lambda s, t: s * t % q)
            acc = prod if acc is None else op(acc, prod, lambda s, t: (s + t) % q)
        cl.append([acc[1 if i == j == k else 0]])
    S = Cadical153(bootstrap_with=cl); ok = S.solve(); S.delete(); return ok
lines = open('r694_d3.txt').read().splitlines()[2:]
for q in map(int, sys.argv[1:]):
    t0 = time.time(); res = [full_over(ast.literal_eval(l), q) for l in lines]
    print('q', q, 'full count', sum(res), 'of', len(res), 'time %.0f' % (time.time() - t0), flush=True)
