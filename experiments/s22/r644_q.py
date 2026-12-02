# C642 on the smallest R136 gadget: single clause (x1 v x2 v x3). Q over F2 by SAT vs nu_ind = 6.
import sys
from r644_sat import build, support, opt
exec(open('r572_subrank.py').read().split('tests = {')[0])
V,E=build(3,[(1,2,3)]); cells=support(V,E)
maps=[{v:i for i,v in enumerate(sorted({c[f] for c in cells},key=str))} for f in range(3)]
H=[tuple(maps[f][c[f]] for f in range(3)) for c in cells]; dims=[len(m) for m in maps]
print("cells",len(H),"dims",dims,"nu_ind (graph form)",opt(V,E))
print("Q>=6:",subrank_ge(dims,H,6),flush=True)
print("Q>=7:",subrank_ge(dims,H,7),flush=True)
