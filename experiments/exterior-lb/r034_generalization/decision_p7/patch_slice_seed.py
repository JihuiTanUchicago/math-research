"""Add the x1 cubic equations on the twelve repair variables to the existing exact seed."""
import json
from itertools import combinations
from pathlib import Path
from row_lift_walk import indices, target
K=0
for t in target(3,1)[:4]:
    K |= t
seed=json.loads(Path('uf-seven.json').read_text())
targets=set(target(3,1))
for vs in combinations(indices(K),3):
    t=sum(1<<v for v in vs)
    if t not in targets:
        seed.append([2|t])
Path('patch-slice.json').write_text(json.dumps(seed)+'\n')
print('added true off-target coefficient equations',len(seed)-7)
