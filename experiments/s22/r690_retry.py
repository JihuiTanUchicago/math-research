# Round 690: for supports where the first full restriction gets stuck under torus degeneration, do other full
# restrictions (next SAT solutions, blocking previous ones) degenerate to a monomial one?
import sys, re, ast, itertools
import numpy as np
from pysat.solvers import Cadical153
import r663_claw as R, r676_model as M
from r690_lp import shrink
from r689_moves import analyse
src = open('r676_model.py').read()
def solutions(H0, limit):
    ns = {}
    code = src.split('def Q_format_model(H0):')[1]
    body = '\n'.join(l[4:] for l in code.splitlines() if l.startswith('    ')).split('S = Cadical153(bootstrap_with=cl)')[0]
    ns.update(dict(R=R, H0=H0, itertools=itertools, IDPool=M.IDPool, Cadical153=Cadical153, time=M.time)); exec(body, ns)
    S = Cadical153(bootstrap_with=ns['cl']); B, C, H = ns['B'], ns['C'], ns['H']; r, n1, n2 = ns['r'], ns['n1'], ns['n2']
    k = 0
    while k < limit and S.solve():
        m = set(l for l in S.get_model() if l > 0)
        Bm = np.array([[int(B[i][b] in m) for b in range(n1)] for i in range(r)]); Cm = np.array([[int(C[i][c] in m) for c in range(n2)] for i in range(r)])
        yield H, Bm, Cm; k += 1
        S.add_clause([-B[i][b] if Bm[i][b] else B[i][b] for i in range(r) for b in range(n1)] + [-C[i][c] if Cm[i][c] else C[i][c] for i in range(r) for c in range(n2)])
def degenerates(H, B, C, d):
    for _ in range(20):
        if B.sum() + C.sum() == 2 * d: return True
        nxt = shrink(H, B, C, d)
        if nxt is None: return False
        B, C = nxt
    return False
if __name__ == '__main__':
    stats = {'stuck supports': 0, 'rescued by another restriction': 0, 'never rescued (of 40 solutions)': 0}
    for line in open(sys.argv[1]):
        if not line.startswith('stuck'): continue
        H0 = ast.literal_eval(re.match(r'stuck (\[.*?\]) \[\[', line).group(1))
        stats['stuck supports'] += 1
        ok = any(degenerates(H, B, C, len(B)) for H, B, C in solutions(H0, 40))
        stats['rescued by another restriction' if ok else 'never rescued (of 40 solutions)'] += 1
        if not ok: print('UNRESCUED', H0, flush=True)
        if stats['stuck supports'] >= int(sys.argv[2]): break
    print(stats)
