"""Count actual frontier candidates accepted by the predecessor's two cubic equations systems."""
from collections import Counter
import json
from pathlib import Path
from mixed_joint import solve,linear_parts
from compare_check import pair_masks,target

goal=target(3)
rows=[{q^(1<<r) for q in goal if q&(1<<r)} for r in (0,1)]
leaves=json.loads(Path("row-batch/leaves.json").read_text())
totals=Counter()
for j,leaf in enumerate(leaves):
    stem=Path("row-batch")/f"job{j:02}"
    certs=[json.loads(s.split(" ",1)[1]) for s in stem.with_suffix(".log").read_text().splitlines()
           if s.startswith("row_completion_cut ")]
    for line,cert in zip(stem.with_suffix(".jsonl").read_text().splitlines(),certs,strict=True):
        if not any(q&3==3 for q in cert):
            totals["already fails cubic test"]+=1
            continue
        model=json.loads(line)
        factors=[[{m for i,m in enumerate(pair_masks) if int(w,16)>>i&1} for w in pair] for pair in model]
        old,_,_=solve(linear_parts(factors,leaf["rho"]),rows)
        totals["passes cubic test" if old is None else "already fails cubic test"]+=1
print(dict(totals))
