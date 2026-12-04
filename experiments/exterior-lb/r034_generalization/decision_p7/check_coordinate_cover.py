"""Independent expansion of the negative cover and positive projected completions."""
import json
from itertools import combinations
from pathlib import Path
from mixed_joint import slots,partners
from compare_check import pairs
from decide import code_target


def input_forms():
    model=json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
    return [[{v for v in range(2,23) if int(model[i][s],16)>>pairs.index((r,v))&1}
             for r in range(2)] for i,s in partners(10)]


def solve_projection(forms,target,deleted,return_pure=False):
    vs=sorted(set(range(2,23))-set(deleted))
    edges=list(combinations(vs,2))
    edge_id={e:k for k,e in enumerate(edges)}
    pivots={}
    for q in combinations(vs,3):
        for r in range(2):
            lhs=sum(1<<(i*len(edges)+edge_id[q[:k]+q[k+1:]]) for i,ls in enumerate(forms)
                    for k,v in enumerate(q) if v in ls[r])
            rhs=int((r,*q) in target)
            while lhs:
                h=lhs.bit_length()-1
                if h not in pivots:
                    pivots[h]=lhs,rhs
                    break
                other,b=pivots[h]
                lhs^=other
                rhs^=b
            else:
                assert rhs==0
    solution=0
    for h,(lhs,rhs) in sorted(pivots.items()):
        if rhs^((lhs&solution).bit_count()%2):
            solution|=1<<h
    product=set()
    for i,ls in enumerate(forms):
        for j,(a,b) in enumerate(edges):
            if solution>>(i*len(edges)+j)&1:
                for r in range(2):
                    for v in ls[r].intersection(vs)-{a,b}:
                        product.symmetric_difference_update([(r,*sorted((a,b,v)))])
    retained={q for q in target if set(q[1:]).isdisjoint(deleted)}
    assert retained==product
    if return_pure:
        return [{e for j,e in enumerate(edges) if solution>>(i*len(edges)+j)&1} for i in range(len(forms))]
    return len(retained),solution.bit_count()


if __name__=='__main__':
    forms=input_forms()
    target=code_target(7,3)
    certs=json.loads(Path('coordinate-cover-seed.json').read_text())
    masks=[]
    for cert in certs:
        unknowns=set()
        used=set()
        parity=0
        for k in cert:
            r,m=slots[k]
            q=tuple(j for j in range(2,23) if m>>j&1)
            used.update(q)
            parity^=(r,*q) in target
            for i,fs in enumerate(forms):
                for v in fs[r].intersection(q):
                    unknowns.symmetric_difference_update([(i,tuple(j for j in q if j!=v))])
        assert parity and not unknowns
        masks.append(used)
    print('checked odd identities',len(masks))
    for size in range(4):
        survivors=[s for s in combinations(range(2,23),size) if all(not m.isdisjoint(s) for m in masks)]
        print('size',size,'uncovered',len(survivors))
        for s in survivors:
            print('projected completion multiplied',s,'target terms, pure coefficients',solve_projection(forms,target,s))
