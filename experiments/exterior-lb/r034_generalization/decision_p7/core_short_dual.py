"""Find exact duals of small support by row collisions for fixed left factors."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json
from core_check import pairs,target

def search(model,side):
    rows=defaultdict(int)
    for i,pair in enumerate(model):
        bits=int(pair[side],16)
        for k,a in enumerate(pairs):
            if bits>>k&1:
                for j,b in enumerate(pairs):
                    if not a&b:
                        rows[a|b] ^= 1<<(i*len(pairs)+j)
    quads=[sum(1<<v for v in q) for q in combinations(range(23),4)]
    # For f(Q)=1 with support <=3: one target and zero, one or two
    # nontargets, or three targets.
    zero={}
    for q in quads:
        if q not in target: zero.setdefault(rows[q],q)
    for q in sorted(target):
        if not rows[q]: return [q]
    for q in sorted(target):
        if rows[q] in zero: return [q,zero[rows[q]]]
    for q in sorted(target):
        for row,u in zero.items():
            if row^rows[q] in zero: return [q,u,zero[row^rows[q]]]
    for triple in combinations(sorted(target),3):
        if not rows[triple[0]]^rows[triple[1]]^rows[triple[2]]: return list(triple)
    # Fall back to elimination, processing sparse coordinate rows first.
    # The trace records the actual quartet equations used in each XOR.
    basis={}
    best=[]
    for j,q in sorted(enumerate(quads),key=lambda item:(rows[item[1]].bit_count(),item[1])):
        row=rows[q]
        rhs=int(q in target)
        trace=1<<j
        while row:
            k=row.bit_length()-1
            if k not in basis:
                basis[k]=(row,rhs,trace)
                break
            other,value,history=basis[k]
            row^=other
            rhs^=value
            trace^=history
        if not row and rhs and (not best or trace.bit_count()<len(best)):
            best=[m for h,m in enumerate(quads) if trace>>h&1]
    return best

if __name__=="__main__":
    import sys
    duals=[]
    for path in sys.argv[1:]:
        for idx,line in enumerate(Path(path).read_text().splitlines()):
            model=json.loads(line)
            for side in (0,1):
                support=search(model,side)
                print(path,idx,side,"certificate terms",len(support),flush=True)
                if support:
                    assert len(set(support))==len(support) and len(set(support)&target)%2==1
                    for pair in model:
                        form=[a for k,a in enumerate(pairs) if int(pair[side],16)>>k&1]
                        for b in pairs:
                            assert sum((a|b) in support for a in form if not a&b)%2==0
                    duals.append(support)
    Path("core-short-duals.json").write_text(json.dumps(duals)+"\n")
