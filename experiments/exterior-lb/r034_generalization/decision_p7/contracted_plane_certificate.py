"""Extract and check three explicit ambient covectors certifying a row failure."""
import json
import sys
from itertools import combinations, permutations
from pathlib import Path

from audit_contracted_planes import rank_probe
from compare_check import pairs
from mixed_joint import partners
from quotient_row import images


def extract(model,rho,lam):
    words = [int(model[i][m],16) for i,m in partners(rho)]
    for row in range(2):
        blocks = [(b,7+(row+b)%7,14+(row+lam*b)%7) for b in range(7)]
        ix = [pairs.index((row,2+j)) for j in range(21)]
        forms = [sum((w>>k&1)<<j for j,k in enumerate(ix)) for w in words]
        cols = images(forms)
        dual = [sum((c>>k&1)<<j for j,c in enumerate(cols)) for k in range(21)]
        for k in range(21):
            rank,active = rank_probe(cols,blocks,1<<k)
            if rank <= active:
                continue
            for i,j in combinations(range(21),2):
                x,y,z = dual[k],dual[i],dual[j]
                value = sum((x>>p & y>>q & z>>r & 1) for B in blocks for p,q,r in permutations(B)) % 2
                if value:
                    assert all((u&l).bit_count()%2==0 for u in (x,y,z) for l in forms)
                    return dict(row=row,rank=rank,active=active,covectors=[x,y,z],target_value=value)
            raise AssertionError("strict rank violation without a bivector coefficient")
    return None


if __name__ == '__main__':
    for n,line in enumerate(Path(sys.argv[1]).read_text().splitlines()):
        print(n,json.dumps(extract(json.loads(line),int(sys.argv[2]),int(sys.argv[3]))))
