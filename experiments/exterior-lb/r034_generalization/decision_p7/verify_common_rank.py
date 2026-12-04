"""Verify ten independent dual equations against explicit contraction coefficients."""
from itertools import combinations
import json
from pathlib import Path
from audit_block_lines import basis
from compare_check import pairs
from compare_isotropic import kernel
from mixed_joint import partners
from decide import code_target


def compute():
    model=json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
    words=[int(model[i][s],16) for i,s in partners(10)]
    forms=[[sum(1<<v for v in range(2,23) if w>>pairs.index((r,v))&1)
            for r in range(2)] for w in words]
    xs=kernel([f for pair in forms for f in pair])
    assert all((x&f).bit_count()%2==0 for x in xs for pair in forms for f in pair)
    assert len(xs)==len(basis(xs))==21-len(basis(f for pair in forms for f in pair))
    target=code_target(7,3)
    equations=[]
    for r in (0,1):
        for a,b in combinations(range(2,23),2):
            coefficients=0
            for i,pair in enumerate(forms):
                for v,w in ((a,b),(b,a)):
                    if pair[r]>>v&1:
                        coefficients |= 1<<(21*i+w-2)
            mask=sum(1<<v for v in range(2,23) if (r,*sorted((a,b,v))) in target)
            rhs=sum(((x&mask).bit_count()%2)<<j for j,x in enumerate(xs))
            equations.append((coefficients,rhs))
    return xs,equations


if __name__=='__main__':
    xs,eq=compute()
    pivots={}
    dual=[]
    signatures=[]
    for i,(lhs,rhs) in enumerate(eq):
        trace=1<<i
        while lhs:
            p=lhs.bit_length()
            if p not in pivots:
                pivots[p]=lhs,rhs,trace
                break
            t,u,v=pivots[p]
            lhs^=t
            rhs^=u
            trace^=v
        else:
            if len(basis(signatures+[rhs]))>len(signatures):
                signatures.append(rhs)
                dual.append(trace)
    print('common kernel basis',xs)
    for trace,b in zip(dual,signatures):
        selected=[i for i in range(len(eq)) if trace>>i&1]
        lhs=rhs=0
        for i in selected:
            lhs^=eq[i][0]
            rhs^=eq[i][1]
        assert not lhs and rhs==b
        print('equation indices',selected,'signature',rhs)
    print('directly checked independent signatures',len(basis(signatures)))
    assert len(basis(signatures))==len(xs)==10
