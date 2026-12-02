"""Choose lower-cost representatives modulo already asserted zero coordinates."""
from itertools import combinations
from pathlib import Path
import json


def cost(support):
    rows={}
    for q in support:
        bits=[1<<k for k in range(q.bit_length()) if q>>k&1]
        for x,y in combinations(bits,2):
            a=x|y
            rows.setdefault(a,set()).symmetric_difference_update([q^a])
    ids={a:i for i,a in enumerate(sorted(rows))}
    basis={}
    for a in sorted(rows):
        row=sum(1<<ids[b] for b in rows[a])
        while row:
            k=row.bit_length()-1
            if k not in basis:
                basis[k]=row
                break
            row^=basis[k]
    return len(basis),len(support)


if __name__=="__main__":
    seed=set(json.loads(Path("representative-final.json").read_text()))
    target={sum(1<<v for v in (r,2+i,9+(r+i)%7,16+(r+3*i)%7)) for r in (0,1) for i in range(7)}
    assert not seed & target
    result=[]
    for original in json.loads(Path("projected-all.json").read_text()):
        start=set(original)
        current=start-seed
        vertices=0
        for q in start: vertices |= q
        choices=sorted(m for m in seed if m & vertices == m)
        # Evaluate the original as well, since deleting terms can increase rank.
        current=min((start,current),key=cost)
        while True:
            before=cost(current)
            neighbors=[current^{m} for m in choices]
            best=min([current]+neighbors,key=cost)
            if cost(best)==before: break
            current=best
        assert (current ^ start)<=seed and len(current & target)%2==1
        print("before",cost(start),"after",cost(current),"toggled",len(start^current),
              "eligible",len(choices),flush=True)
        result.append(sorted(current))
    Path("quotient-duals.json").write_text(json.dumps(result)+"\n")
