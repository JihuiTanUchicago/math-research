"""Check the pairing convention directly on the saved LB39 witness and replay probe subsumption."""
from ast import literal_eval
from itertools import combinations, product
from pathlib import Path
from pure_probes import probes


def word(target, factors):
    digits=[]
    for x,y,z,w in sorted(target):
        values=[]
        for a,b,c in ((y,z,w),(z,y,w),(w,y,z)):
            left,right=(1<<x)|(1<<a),(1<<b)|(1<<c)
            values.append(sum((left in f and right in g)+(left in g and right in f)
                              for f,g in factors)%2)
        assert sum(values)%2
        digits.append(values[0]+2*values[1])
    return digits


if __name__=="__main__":
    for lam in (2,3):
        target={(r,2+i,9+(r+i)%7,16+(r+lam*i)%7) for i in range(7) for r in (0,1)}
        if lam==2:
            factors=literal_eval(Path("probe-full-control2.log").read_text().split("Verified SAT witness: ")[1])
            digits=word(target,factors)
            print("LB39 word","".join(map(str,digits)))
        pairs={tuple(sorted((v,w))) for q in target for v,w in combinations(q[1:],2)}
        boxes=probes(target)
        assert len(pairs)==42
        assert all(any((a[0],b[0]) in pairs for a,b in combinations(box,2) if len(a)==len(b)==1) for box in boxes)
        print("lambda",lam,"all-threes subsumed boxes",len(boxes))
