# Round 668: explicit F2 restriction of the Wagner support tensor (F061) to <3>.
import io, contextlib, itertools
from pysat.solvers import Cadical153
from pysat.formula import IDPool
H = [(3,1,3),(0,0,0),(1,3,1),(0,2,3),(1,2,2),(2,1,2),(3,0,1),(2,3,0)]; dims = [4,4,4]; r = 3
pool = IDPool(); cl = []
A = [[pool.id(('A',i,a)) for a in range(4)] for i in range(r)]
B = [[pool.id(('B',i,a)) for a in range(4)] for i in range(r)]
C = [[pool.id(('C',i,a)) for a in range(4)] for i in range(r)]
def AND3(x,y,z):
    v = pool.id(('and',x,y,z)); cl.extend([[-v,x],[-v,y],[-v,z],[v,-x,-y,-z]]); return v
for i in range(r):
    for j in range(r):
        for k in range(r):
            lits = [AND3(A[i][a],B[j][b],C[k][c]) for (a,b,c) in H]; cur = lits[0]
            for x in lits[1:]:
                y = pool.id(('x',cur,x)); cl.extend([[-y,cur,x],[-y,-cur,-x],[y,-cur,x],[y,cur,-x]]); cur = y
            cl.append([cur] if i==j==k else [-cur])
s = Cadical153(bootstrap_with=cl); assert s.solve(); m = set(l for l in s.get_model() if l > 0)
M = lambda X: [[int(X[i][a] in m) for a in range(4)] for i in range(r)]
Am, Bm, Cm = M(A), M(B), M(C)
print('A =', Am); print('B =', Bm); print('C =', Cm)
# per-cell rank-one terms: cell (a,b,c) contributes A[:,a] x B[:,b] x C[:,c]
for (a,b,c) in H:
    print('cell', (a,b,c), 'a-vec', [Am[i][a] for i in range(r)], 'b-vec', [Bm[i][b] for i in range(r)], 'c-vec', [Cm[i][c] for i in range(r)])
# verify
T = [[[0]*r for _ in range(r)] for _ in range(r)]
for (a,b,c) in H:
    for i,j,k in itertools.product(range(r),repeat=3): T[i][j][k] ^= Am[i][a]&Bm[j][b]&Cm[k][c]
print('equals <3>:', all(T[i][j][k] == (i==j==k) for i,j,k in itertools.product(range(r),repeat=3)))
# mechanism: the restriction identifies a-values 2 ~ 3 and b-values 0 ~ 2 (equal image vectors)
import r663_claw as R
Hm = sorted({(2 if a == 3 else a, 0 if b == 2 else b, c) for (a, b, c) in H})
print('merged support', Hm, 'cells', len(Hm), 'nu_ind(merged) =', R.nuind(Hm), 'nu_ind(original) =', R.nuind(H))
