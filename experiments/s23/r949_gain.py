# Round 949 (item 26): the subrank gain g(A) = sup_R [Q(A (+) R) - Q(R)] over F2.
# Lower bounds via R = <n> + phi(A) (phi a restriction F2^{dims} -> F2^n), since A (+) R >= <n>.
# Upper bound g(A) <= sr(A) (R220). Prints Q(A), sr(A), best lower bound for g(A).
import sys, itertools, random, time, threading
import numpy as np
from pysat.formula import IDPool
from pysat.solvers import Glucose4
def Qge(T, r, tl=60):
    # T: 0/1 numpy array n1 x n2 x n3 over F2; is there a restriction to <r>?
    if r <= 0: return True
    cells = [tuple(c) for c in np.argwhere(T % 2 == 1)]
    if len(cells) < r: return False
    dims = T.shape; pool = IDPool(); cl = []
    M = [[[pool.id((f, i, v)) for v in range(dims[f])] for i in range(r)] for f in range(3)]
    def AND3(x, y, z):
        v = pool.id(('and', x, y, z)); cl.extend([[-v, x], [-v, y], [-v, z], [v, -x, -y, -z]]); return v
    for i, j, k in itertools.product(range(r), repeat=3):
        lits = [AND3(M[0][i][a], M[1][j][b], M[2][k][c]) for a, b, c in cells]; cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if i == j == k else [-cur])
    for i in range(r - 1):  # strict lex on rows of the first map (S_r symmetry)
        X, Y = M[0][i], M[0][i + 1]; eq = None; lts = []
        for idx, (x, y) in enumerate(zip(X, Y)):
            lt = pool.id(('lt', i, idx)); cl += [[-lt, -x], [-lt, y]] + ([[-lt, eq]] if eq else []); lts.append(lt)
            e = pool.id(('eq', i, idx)); cl += [[-e, -x, y], [-e, x, -y]] + ([[-e, eq]] if eq else []); eq = e
        cl.append(lts)
    S = Glucose4(bootstrap_with=cl); tm = threading.Timer(tl, S.interrupt); tm.start()
    ok = S.solve_limited(expect_interrupt=True); tm.cancel(); S.delete(); return ok
def Q(T, tl=60):
    q = 0
    while q < min(T.shape):
        ok = Qge(T, q + 1, tl)
        if ok is None: return None
        if not ok: break
        q += 1
    return q
def subspaces(n):
    vecs = [np.array(v) for v in itertools.product([0, 1], repeat=n)]
    seen = {}
    for k in range(n + 1):
        for basis in itertools.combinations(vecs[1:], k):
            span = set()
            for coeffs in itertools.product([0, 1], repeat=k):
                v = sum((c * b for c, b in zip(coeffs, basis)), np.zeros(n, int)) % 2; span.add(tuple(v))
            if len(span) == 2 ** k: seen[frozenset(span)] = k
    return seen
SUB = {}
def sr(T):
    # sr = min dim U1+dim U2+dim U3 with T(U1perp, U2perp, U3perp) = 0
    n = T.shape; best = sum(n)
    for f in range(3):
        if n[f] not in SUB: SUB[n[f]] = subspaces(n[f])
    def perp(U, m):
        return [np.array(v) for v in itertools.product([0, 1], repeat=m) if all(np.dot(v, u) % 2 == 0 for u in U)]
    P = [{U: perp(U, n[f]) for U in SUB[n[f]]} for f in range(3)]
    for U1, d1 in SUB[n[0]].items():
        for U2, d2 in SUB[n[1]].items():
            if d1 + d2 >= best: continue
            for U3, d3 in SUB[n[2]].items():
                if d1 + d2 + d3 >= best: continue
                if all(np.einsum('abc,a,b,c->', T, x, y, z) % 2 == 0 for x in P[0][U1] for y in P[1][U2] for z in P[2][U3]):
                    best = d1 + d2 + d3
    return best
def apply(T, A, B, C):
    return np.einsum('abc,ia,jb,kc->ijk', T, A, B, C) % 2
def unit(n):
    U = np.zeros((n, n, n), int)
    for i in range(n): U[i, i, i] = 1
    return U
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); NA = int(sys.argv[2]); NPHI = int(sys.argv[3]); TL = float(sys.argv[4])
    m = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    W = np.zeros((2, 2, 2), int); W[0, 0, 1] = W[0, 1, 0] = W[1, 0, 0] = 1
    tests = [('W', W)]
    while len(tests) < NA + 1:
        T = rng.integers(0, 2, (m, m, m))
        tests.append(('rand', T))
    T0 = time.time()
    for name, A in tests:
        qa = Q(A, TL); sa = sr(A)
        if qa is None or qa == sa:
            print(name, 'Q', qa, 'sr', sa, 'skip', flush=True); continue
        best = qa; bestR = None
        for n in range(sa, sa + 3):
            for _ in range(NPHI):
                maps = [rng.integers(0, 2, (n, A.shape[f])) for f in range(3)]
                R = (unit(n) + apply(A, *maps)) % 2
                qr = Q(R, TL)
                if qr is None: continue
                if n - qr > best: best = n - qr; bestR = (n, qr)
                if best == sa: break
            if best == sa: break
        print(name, 'Q', qa, 'sr', sa, 'gain lower bound', best, 'witness (n,Q(R))', bestR, round(time.time() - T0), flush=True)
