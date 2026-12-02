# Round 671: explicit F2 restriction of <r> - C to <r-2> for a certificate-free claw image.
import numpy as np, itertools
from pysat.solvers import Cadical153
from pysat.formula import IDPool
from r670_claw import rk1
from r670_cert import CELLS
V = {'a': [0,0,1,0,0], 'b': [0,0,0,0,1], 'g': [0,0,0,1,0], 'b2': [0,0,1,0,0], 'g2': [0,0,1,0,0], 'd': [0,0,0,0,1], 'e': [0,0,0,0,1], 'z': [0,1,0,0,0], 'h': [1,0,0,0,0]}
V = {k: np.array(v) for k, v in V.items()}; r = 5; s = 3
T = sum(rk1(*[V[x] for x in c]) for c in CELLS) % 2
for i in range(r): T[i, i, i] ^= 1
print('cells of <5> - C:', [tuple(int(t) for t in x) for x in zip(*np.nonzero(T))])
pool = IDPool(); cl = []
M = {f: [[pool.id((f, i, a)) for a in range(r)] for i in range(s)] for f in 'ABC'}
cells = list(zip(*np.nonzero(T)))
def AND3(x, y, z):
    v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
for i, j, k in itertools.product(range(s), repeat=3):
    lits = [AND3(M['A'][i][a], M['B'][j][b], M['C'][k][c]) for a, b, c in cells]; cur = lits[0]
    for x in lits[1:]:
        y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
    cl.append([cur] if i == j == k else [-cur])
S = Cadical153(bootstrap_with=cl); print('SAT', S.solve()); m = set(l for l in S.get_model() if l > 0)
for f in 'ABC': print(f, [[int(M[f][i][a] in m) for a in range(r)] for i in range(s)])
