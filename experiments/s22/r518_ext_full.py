"""Round 518: exact exterior strengths of a quartic Q in Lambda^4 F2^n by SAT (own encoder; every SAT answer re-expanded):
  S22(Q)  = least b with Q = sum_{j<=b} A_j ^ B_j  (A_j, B_j 2-forms)
  full(Q) = least a + b with Q = sum_{i<=a} l_i ^ C_i + sum_{j<=b} A_j ^ B_j  (l_i linear, C_i 3-forms)
Infrastructure for testing restriction robustness (R084/R085) on small gadgets."""
import itertools, sys, time
from pysat.solvers import Cadical153
from pysat.formula import IDPool
def encode(Q, n, a, b):
    pool = IDPool(); cl = []
    P2 = list(itertools.combinations(range(n), 2)); P3 = list(itertools.combinations(range(n), 3))
    L = [[pool.id(('l', i, x)) for x in range(n)] for i in range(a)]
    C = [{c: pool.id(('C', i, c)) for c in P3} for i in range(a)]
    A = [{p: pool.id(('A', j, p)) for p in P2} for j in range(b)]
    B = [{p: pool.id(('B', j, p)) for p in P2} for j in range(b)]
    def AND(x, y):
        v = pool.id(('and', x, y)); cl.extend([[-v, x], [-v, y], [v, -x, -y]]); return v
    def XOR_EQ(lits, rhs):
        if not lits:
            if rhs: cl.append([])
            return
        cur = lits[0]
        for x in lits[1:]:
            y = pool.id(('x', cur, x)); cl.extend([[-y, cur, x], [-y, -cur, -x], [y, -cur, x], [y, cur, -x]]); cur = y
        cl.append([cur] if rhs else [-cur])
    for q in itertools.combinations(range(n), 4):
        lits = []
        for i in range(a):
            for x in q: lits.append(AND(L[i][x], C[i][tuple(y for y in q if y != x)]))
        for j in range(b):
            for p in itertools.combinations(q, 2):
                r = tuple(y for y in q if y not in p); lits.append(AND(A[j][p], B[j][r]))
        XOR_EQ(lits, 1 if frozenset(q) in Q else 0)
    return cl, pool, L, C, A, B
def solve(Q, n, a, b, budget=None):
    cl, pool, L, C, A, B = encode(Q, n, a, b)
    s = Cadical153(bootstrap_with=cl)
    if budget: s.conf_budget(budget); ok = s.solve_limited()
    else: ok = s.solve()
    if ok is None: s.delete(); return 'UNK'
    if not ok: s.delete(); return False
    M = set(x for x in s.get_model() if x > 0); s.delete()
    got = {}
    for i in range(a):
        for x in range(n):
            if L[i][x] in M:
                for c, v in C[i].items():
                    if v in M and x not in c: got[frozenset((x,) + c)] = got.get(frozenset((x,) + c), 0) ^ 1
    for j in range(b):
        for p, v in A[j].items():
            if v not in M: continue
            for r, w in B[j].items():
                if w in M and not set(p) & set(r): got[frozenset(p + r)] = got.get(frozenset(p + r), 0) ^ 1
    assert {k for k, v in got.items() if v} == set(Q), 'decomposition failed re-expansion'
    return True
def s22(Q, n, tmax=4, budget=None):
    for b in range(0, tmax + 1):
        if b == 0:
            if not Q: return 0
            continue
        r = solve(Q, n, 0, b, budget)
        if r == 'UNK': return f'>={b} (UNK at {b})'
        if r: return b
    return f'>{tmax}'
def full(Q, n, tmax=4, budget=None):
    for t in range(1, tmax + 1):
        for a in range(0, t + 1):
            r = solve(Q, n, a, t - a, budget)
            if r == 'UNK': return f'UNK at {t}'
            if r: return t
    return f'>{tmax}'
if __name__ == '__main__':
    F = lambda *ms: {frozenset(m) for m in ms}
    tests = [('e0123', F((0,1,2,3)), 4, 1, 1), ('e0123+e4567', F((0,1,2,3), (4,5,6,7)), 8, 2, 2),
             ('e01^(e23+e45)', F((0,1,2,3), (0,1,4,5)), 6, 1, 1),
             ('w2^2 (e0123+e0145+e2345)', F((0,1,2,3), (0,1,4,5), (2,3,4,5)), 6, None, None)]
    for name, Q, n, want22, wantf in tests:
        t0 = time.time(); a = s22(Q, n); b = full(Q, n)
        print(f'{name}: S22 = {a} (expected {want22}), full = {b} (expected {wantf}) ({time.time()-t0:.1f}s)', flush=True)
