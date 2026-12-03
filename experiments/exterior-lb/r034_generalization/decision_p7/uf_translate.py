"""Translate one necessary quartet equation and check the joint filters against logs."""
from pathlib import Path
from itertools import combinations
import json
from compare_check import expand
from jm_fiber import shift

def generate():
    base=json.loads(Path("uf-cert1.json").read_text())
    return [sorted(shift(m,b,3) for m in base) for b in range(7)]

if __name__=="__main__":
    supports=generate()
    free={}
    for q in supports:
        w=set(q)
        while w:
            pivot=max(w)
            if pivot not in free:
                free[pivot]=w
                break
            w^=free[pivot]
    assert len(free)==7
    Path("uf-seven.json").write_text(json.dumps(supports)+"\n")
    print("seven projected equations, coefficient functional rank",len(free))
    for name in ("leaf-10-02-180","leaf-10-02-150","leaf-14-33333333333333-135","leaf-14-33333333333333-160"):
        outcomes=[]
        for line in Path(name+".jsonl").read_text().splitlines():
            _,p=expand(json.loads(line))
            outcomes.append([len(p.intersection(q))%2 for q in supports])
        if name.endswith("-160"): assert all(not any(v) for v in outcomes)
        if name.endswith("-150"): assert all(not v[0] for v in outcomes)
        print(name,"sample records",len(outcomes),"pass original",sum(not v[0] for v in outcomes),
              "pass all",sum(not any(v) for v in outcomes))
