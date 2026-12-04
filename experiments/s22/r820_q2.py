# Round 820: Q_F2 of the two-clause R136 instance (x1 v x2 v x3) and (-x1 v -x2 v -x3): test Q >= 12 (nu_ind) and Q >= 13.
import sys
from r644_sat import build, support
exec(open('r572_subrank.py').read().split('tests = {')[0])
V, E = build(3, [(1, 2, 3), (-1, -2, -3)]); cells = support(V, E)
maps = [{v: i for i, v in enumerate(sorted({c[f] for c in cells}, key=str))} for f in range(3)]
H = [tuple(maps[f][c[f]] for f in range(3)) for c in cells]; dims = [len(m) for m in maps]
print('cells', len(H), 'dims', dims, flush=True)
print('Q>=13:', subrank_ge(dims, H, 13), flush=True)
