import sys, itertools, random, time, threading
import numpy as np
sys.path.insert(0, '/home/claude/math-research/experiments/s24'); sys.path.insert(0, '/home/claude/math-research/experiments/s23')
import r963_gfp as G
import r949_gain as H
from pysat.formula import IDPool
from pysat.solvers import Cadical153, Glucose4

def tensor(colours, edges):
    # parts: index lists
    parts = {1: [], 2: [], 3: []}
    for w in sorted(colours): parts[colours[w]].append(('v', w))
    for e, (u, v) in enumerate(edges):
        assert colours[u] != colours[v]
        parts[6 - colours[u] - colours[v]].append(('e', e))
    idx = {c: {x: i for i, x in enumerate(parts[c])} for c in parts}
    cells = []
    for e, (u, v) in enumerate(edges):
        cell = [None] * 3
        cell[colours[u] - 1] = idx[colours[u]][('v', u)]; cell[colours[v] - 1] = idx[colours[v]][('v', v)]
        h = 6 - colours[u] - colours[v]; cell[h - 1] = idx[h][('e', e)]
        cells.append(tuple(cell))
    dims = tuple(max(1, len(parts[c])) for c in (1, 2, 3))
    return dims, cells

def generic(p, q, dims, cells, coefs=None, tl=300):
    # no symmetry breaking at all: A_f in F_p^{q x n_f}, sum_cells coef * prod = delta
    pool = IDPool(); cl = []
    def elem(name):
        lits = [pool.id((name, a)) for a in range(p)]
        cl.append(lits); cl.extend([[-x, -y] for x, y in itertools.combinations(lits, 2)]); return name
    v = lambda n, a: pool.id((n, a))
    A = [[[elem(('A', f, i, a)) for a in range(dims[f])] for i in range(q)] for f in range(3)]
    def mul(n1, n2, tag, c2=None):
        out = elem(tag)
        for a, b in itertools.product(range(p), repeat=2):
            cl.append([-v(n1, a), -v(n2, b), v(out, (a * b) % p)])
        return out
    cnt = 0
    for i, j, k in itertools.product(range(q), repeat=3):
        terms = []
        for ci, (a, b, c) in enumerate(cells):
            t1 = mul(A[0][i][a], A[1][j][b], ('t1', ci, i, j, k)); t = mul(t1, A[2][k][c], ('t', ci, i, j, k))
            if coefs and coefs[ci] != 1:
                s = elem(('cf', ci, i, j, k))
                for x in range(p): cl.append([-v(t, x), v(s, (x * coefs[ci]) % p)])
                t = s
            terms.append(t)
        cur = terms[0]
        for n, t in enumerate(terms[1:]):
            s = elem(('s', i, j, k, n))
            for a, b in itertools.product(range(p), repeat=2):
                cl.append([-v(cur, a), -v(t, b), v(s, (a + b) % p)])
            cur = s
        cl.append([v(cur, 1 if i == j == k else 0)])
    S = Cadical153(bootstrap_with=cl); T0 = time.time()
    ok = S.solve()
    S.delete(); return ok, time.time() - T0

def r963(p, q, col, E, sym=True, tl=300):
    cl, pool = G.model(p, q, col, E, sym=sym)
    S = Cadical153(bootstrap_with=cl); ok = S.solve(); S.delete(); return ok

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'prismv0':
        col = {1: 2, 2: 3, 3: 2, 4: 3, 5: 1}; E = [(1, 2), (3, 4), (4, 5), (3, 5), (1, 4), (2, 5)]
        dims, cells = tensor(col, E); print('dims', dims, 'cells', cells)
        for p, q in [(3, 2), (3, 3), (2, 3)]:
            print('generic', p, q, generic(p, q, dims, cells), flush=True)
        print('r963 sym=False F3 q=3', r963(3, 3, col, E, sym=False), flush=True)
        # coefficients 2 (nonunit coefficient sanity)
        print('generic F3 q=3 coef 2 on edges 0,3', generic(3, 3, dims, cells, coefs=[2, 1, 1, 2, 1, 1]), flush=True)
    if mode == 'random':
        rng = random.Random(int(sys.argv[2])); N = int(sys.argv[3]); p = int(sys.argv[4])
        stats = {}
        for t in range(N):
            n = rng.randint(3, 6)
            col = {w: rng.randint(1, 3) for w in range(n)}
            E = [(u, w) for u, w in itertools.combinations(range(n), 2) if col[u] != col[w] and rng.random() < 0.6]
            if not E: continue
            dims, cells = tensor(col, E)
            maxq = min(dims)
            for q in range(1, min(maxq, 4) + 1):
                a = r963(p, q, col, E, sym=True); b = r963(p, q, col, E, sym=False)
                c = generic(p, q, dims, cells)[0]
                res = [a, b, c]
                if p == 2:
                    T = np.zeros(dims, int)
                    for cc in cells: T[cc] = 1
                    res.append(H.Qge(T, q, 120))
                if len(set(res)) != 1: print('MISMATCH', col, E, q, res, flush=True)
                stats[tuple(res)] = stats.get(tuple(res), 0) + 1
                if not a: break
        print('p', p, 'stats', stats, flush=True)
