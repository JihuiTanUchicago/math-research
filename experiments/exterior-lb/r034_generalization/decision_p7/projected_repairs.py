"""Test coordinate repair sets by deleting them before simultaneous contraction."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import json
from mixed_joint import partners
from audit_sparse_pairs import indices
from common_contraction import dimensions
from decide import code_target

vertices=range(2,23)


def reference():
    raw=Path("leaf-10-00-120-retry.jsonl").read_text().splitlines()[0]
    model=json.loads(raw)
    words=[int(model[i][s],16) for i,s in partners(10)]
    forms=[tuple(sum((w>>k&1)<<(j+2) for j,k in enumerate(ix)) for ix in indices) for w in words]
    target=[{sum(1<<v for v in q[1:]) for q in code_target(7,3) if q[0]==r} for r in (0,1)]
    return forms,target


def project(forms,target,deleted):
    return ([(a&~deleted,b&~deleted) for a,b in forms],
            [{q for q in row if not q&deleted} for row in target])


if __name__=='__main__':
    forms,target=reference()
    for size in range(22):
        ranks=Counter()
        first=None
        for subset in combinations(vertices,size):
            deleted=sum(1<<v for v in subset)
            _,d=dimensions(*project(forms,target,deleted))
            ranks[d]+=1
            if d==0 and first is None:
                first=subset
        print("deleted",size,"ranks",sorted(ranks.items()),"first zero",first,flush=True)
        if first is not None:
            break
