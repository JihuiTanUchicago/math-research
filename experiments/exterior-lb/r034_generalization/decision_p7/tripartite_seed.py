"""Generate every off-target coefficient with one variable from each of X,Y,Z,W."""
from itertools import product
from pathlib import Path
import json
import sys

def seed(lam):
    rows=set()
    for r,i,j,k in product(range(2),range(7),range(7),range(7)):
        if j==(i+r)%7 and k==(lam*i+r)%7: continue
        rows.add((1<<r)|(1<<(2+i))|(1<<(9+j))|(1<<(16+k)))
    assert len(rows)==672
    return rows

if __name__=="__main__":
    lam=int(sys.argv[1])
    out=seed(lam)
    for path in sys.argv[3:]: out.update(json.loads(Path(path).read_text()))
    Path(sys.argv[2]).write_text(json.dumps(sorted(out))+"\n")
