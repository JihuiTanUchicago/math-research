# Round 681: for a support where one full restriction violates the pattern version, enumerate all full F2
# restrictions (B, C) and count how many satisfy it (does a 'clean' restriction always exist?).
import itertools, io, contextlib, sys
from pysat.solvers import Cadical153
import r676_model as M
from r679_f3 import pattern_ok
src = open('r676_model.py').read()
# build the CNF by re-running the model code, but keep the solver to enumerate
def enum(H0, limit=20000):
    import r663_claw as R
    ns = {}
    code = src.split('def Q_format_model(H0):')[1]
    body = '\n'.join(l[4:] for l in code.splitlines() if l.startswith('    '))
    body = body.split('    if not res: return None')[0] if '    if not res' in body else body
    body = body.split('S = Cadical153(bootstrap_with=cl)')[0]
    ns.update(dict(R=R, H0=H0, itertools=itertools, IDPool=M.IDPool, Cadical153=Cadical153, time=M.time))
    exec(body, ns)
    S = Cadical153(bootstrap_with=ns['cl']); B, C, H = ns['B'], ns['C'], ns['H']; r, n1, n2 = ns['r'], ns['n1'], ns['n2']
    tot = good = 0; byw = {}
    while S.solve() and tot < limit:
        m = set(l for l in S.get_model() if l > 0)
        Bm = [[int(B[i][b] in m) for b in range(n1)] for i in range(r)]
        Cm = [[int(C[i][c] in m) for c in range(n2)] for i in range(r)]
        ok = pattern_ok(H, Bm, Cm); tot += 1; good += ok
        w = sum(map(sum, Bm)) + sum(map(sum, Cm)); byw.setdefault(w, [0, 0]); byw[w][0] += 1; byw[w][1] += ok
        S.add_clause([-B[i][b] if Bm[i][b] else B[i][b] for i in range(r) for b in range(n1)] + [-C[i][c] if Cm[i][c] else C[i][c] for i in range(r) for c in range(n2)])
    return H, tot, good, dict(sorted(byw.items()))
for H0 in [[(0,1,4),(0,3,1),(1,3,0),(2,2,1),(1,2,2),(2,0,3)], [(1,1,3),(2,1,2),(0,0,4),(0,2,2),(2,3,0),(1,2,1)], [(0,3,1),(1,1,2),(2,0,3),(2,2,0),(0,1,3),(1,0,4)]]:
    H, tot, good, byw = enum(H0)
    print('support', H, 'full restrictions', tot, 'pattern ok', good, 'by weight [count, ok]:', byw, flush=True)

# local descent test: every non-minimal full restriction has a full neighbour (Hamming distance <= 2 in (B, C))
# of smaller weight?
def descent(H0):
    import r663_claw as R
    ns = {}
    code = src.split('def Q_format_model(H0):')[1]
    body = '\n'.join(l[4:] for l in code.splitlines() if l.startswith('    '))
    body = body.split('S = Cadical153(bootstrap_with=cl)')[0]
    ns.update(dict(R=R, H0=H0, itertools=itertools, IDPool=M.IDPool, Cadical153=Cadical153, time=M.time))
    exec(body, ns)
    S = Cadical153(bootstrap_with=ns['cl']); B, C = ns['B'], ns['C']; r, n1, n2 = ns['r'], ns['n1'], ns['n2']
    sols = set()
    while S.solve():
        m = set(l for l in S.get_model() if l > 0)
        v = tuple(int(B[i][b] in m) for i in range(r) for b in range(n1)) + tuple(int(C[i][c] in m) for i in range(r) for c in range(n2))
        sols.add(v); S.add_clause([-(B[i][b]) if v[i * n1 + b] else B[i][b] for i in range(r) for b in range(n1)] + [-(C[i][c]) if v[r * n1 + i * n2 + c] else C[i][c] for i in range(r) for c in range(n2)])
    wmin = min(map(sum, sols)); stuck = 0
    for v in sols:
        if sum(v) == wmin: continue
        ok = False
        for k in range(1, 3):
            for pos in itertools.combinations(range(len(v)), k):
                u = list(v)
                for q in pos: u[q] ^= 1
                if tuple(u) in sols and sum(u) < sum(v): ok = True; break
            if ok: break
        stuck += (not ok)
    return len(sols), wmin, stuck
for H0 in [[(0,1,4),(0,3,1),(1,3,0),(2,2,1),(1,2,2),(2,0,3)], [(0,0,0),(1,1,1),(2,2,2),(0,1,3)], [(0,2,4),(3,4,0),(3,3,1),(1,2,3),(2,4,1),(1,3,2),(0,0,5),(2,1,3)]]:
    print('descent test', H0, '-> (#full restrictions, min weight, #non-minimal without a lighter neighbour at distance <= 2):', descent(H0), flush=True)
