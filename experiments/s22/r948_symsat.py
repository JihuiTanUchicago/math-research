# Round 948: restriction SAT model for Q >= r with S_r symmetry breaking (strict lex order on the rows of A).
# Usage: python3 r948_symsat.py "<formula>" r TLIM
import sys, itertools, time, threading
from pysat.formula import IDPool
from pysat.solvers import Glucose4
exec(open('r947_branch.py').read().split("if __name__=='__main__':")[0])
def lex_less(pool, cl, X, Y):
    # strict lexicographic X < Y (bit vectors, most significant first)
    eq_prev = None
    lt_terms = []
    for idx,(x,y) in enumerate(zip(X,Y)):
        # lt at position idx: eq so far, x=0, y=1
        lt = pool.id(('lt', id(X), idx)); cl.append([-lt, -x]); cl.append([-lt, y])
        if eq_prev is not None: cl.append([-lt, eq_prev])
        lt_terms.append(lt)
        e = pool.id(('eq', id(X), idx))   # e -> (x == y) and eq_prev
        cl.append([-e, -x, y]); cl.append([-e, x, -y])
        if eq_prev is not None: cl.append([-e, eq_prev])
        eq_prev = e
    cl.append(lt_terms)
def model(dims, cells, r, sym=True):
    pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    if sym:
        for i in range(r-1): lex_less(pool, cl, M[0][i], M[0][i+1])
    return cl
if __name__=='__main__':
    CL=parse(sys.argv[1]); r=int(sys.argv[2]); TL=float(sys.argv[3]); sym=len(sys.argv)<5
    nv=1+max(v for c in CL for v,_ in c); cells=build(nv,len(CL)); H,dims=relabel(cells)
    cl=model(dims,H,r,sym); S=Glucose4(bootstrap_with=cl)
    timer=threading.Timer(TL, lambda: S.interrupt()); timer.start(); T0=time.time()
    ok=S.solve_limited(expect_interrupt=True); timer.cancel()
    print('formula',sys.argv[1],'cells',len(H),'dims',dims,'r',r,'sym',sym,'result',ok,'time',round(time.time()-T0,1),flush=True)
