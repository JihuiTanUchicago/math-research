"""Activate both complete one-row-variable slices before coefficient refinement."""
import json
from itertools import combinations
from pathlib import Path
from decide import code_target

target={sum(1<<v for v in q) for q in code_target(7,3)}
cubics={(1<<r)|sum(1<<v for v in q) for r in (0,1) for q in combinations(range(2,23),3)}
zero=cubics-target
assert target<=cubics and len(zero)==2646
for rho in (10,14):
    old=set(json.loads(Path(f"joint-next{rho}.json").read_text()))
    seed=sorted(old|zero)
    Path(f"learn-row-seed{rho}.json").write_text(json.dumps(seed)+"\n")
    print(rho,"cubic zeros",len(zero),"old overlap",len(old & zero),"union",len(seed))
