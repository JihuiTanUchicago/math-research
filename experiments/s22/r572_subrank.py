"""Round 572: subrank over F_2 (and F_3 via direct search for tiny cases) of graph tensors T_G (R100 construction).
Q_F >= r iff there are linear maps A (r x n1), B (r x n2), C (r x n3) with (A x B x C) T = unit tensor <r>. SAT over F_2.
Compare with matching number nu(G) <= Q <= GR = VC(G)."""
import itertools, sys
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def graph_tensor(G3, E):
    coords = [[], [], []]; cells = []
    def idx(c, key):
        if key not in coords[c]: coords[c].append(key)
        return coords[c].index(key)
    for (u, v) in E:
        k = 3 - u[0] - v[0]; e = [None] * 3
        e[u[0]] = idx(u[0], ('v', u)); e[v[0]] = idx(v[0], ('v', v)); e[k] = idx(k, ('p', u, v)); cells.append(tuple(e))
    return [len(c) for c in coords], cells
def subrank_ge(dims, cells, r):
    pool = IDPool(); cl = []
    A = [[pool.id(('A', i, a)) for a in range(dims[0])] for i in range(r)]
    B = [[pool.id(('B', j, b)) for b in range(dims[1])] for j in range(r)]
    C = [[pool.id(('C', k, c)) for c in range(dims[2])] for k in range(r)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i in range(r):
        for j in range(r):
            for k in range(r):
                lits = [AND3(A[i][a], B[j][b], C[k][c]) for (a, b, c) in cells]
                cur = lits[0]
                for x in lits[1:]:
                    y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
                cl.append([cur] if (i == j == k) else [-cur])
    s = Cadical153(bootstrap_with=cl); res = s.solve(); s.delete(); return res
def vc(E, V):
    for k in range(len(V) + 1):
        for Cc in itertools.combinations(V, k):
            if all(u in Cc or v in Cc for u, v in E): return k
def nu(E):
    for k in range(len(E), 0, -1):
        for M in itertools.combinations(E, k):
            vs = [x for e in M for x in e]
            if len(vs) == len(set(vs)): return k
    return 0
tests = {
 'triangle': [((0,0),(1,0)), ((1,0),(2,0)), ((0,0),(2,0))],
 'C5': [((0,0),(1,0)), ((1,0),(0,1)), ((0,1),(1,1)), ((1,1),(2,0)), ((2,0),(0,0))],
 'path3': [((0,0),(1,0)), ((1,0),(2,0))],
 'K3+pendant': [((0,0),(1,0)), ((1,0),(2,0)), ((0,0),(2,0)), ((2,0),(0,1))],
 'two triangles': [((0,0),(1,0)), ((1,0),(2,0)), ((0,0),(2,0)), ((0,1),(1,1)), ((1,1),(2,1)), ((0,1),(2,1))],
}
for name, E in tests.items():
    V = sorted({x for e in E for x in e}); dims, cells = graph_tensor(V, E)
    q = 0
    for r in range(1, vc(E, V) + 1):
        if subrank_ge(dims, cells, r): q = r
        else: break
    print(f'{name}: nu={nu(E)} VC={vc(E, V)} Q_F2={q}', flush=True)
