"""Enumerate the radius-two mixed-bit neighborhood of the saved rank-ten candidate."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from audit_sparse_pairs import indices
from common_contraction import dimensions
from decide import code_target
from mixed_joint import partners

if __name__=='__main__':
    raw=Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0]
    model=json.loads(raw)
    words=[int(model[i][s],16) for i,s in partners(10)]
    ls=[[sum((w>>k&1)<<(j+2) for j,k in enumerate(ix)) for ix in indices] for w in words]
    target=code_target(7,3)
    tr=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in (0,1)]
    bits=[(i,r,1<<v) for i in range(10) for r in range(2) for v in range(2,23)]
    for distance in range(3):
        counts=Counter()
        for flips in combinations(bits,distance):
            for i,r,b in flips:
                ls[i][r]^=b
            k,d=dimensions(ls,tr)
            counts[d]+=1
            for i,r,b in flips:
                ls[i][r]^=b
        print('distance',distance,'tested',sum(counts.values()),'obstruction ranks',sorted(counts.items()),flush=True)
