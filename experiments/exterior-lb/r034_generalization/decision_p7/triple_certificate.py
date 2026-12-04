"""Compress the exact affine forms used by a quartet core, then replay Boolean elimination."""
import json
from pathlib import Path
from time import monotonic
from patch_refute import equations, reduce_system
from transfer_triples import FORMS

def compact(rules):
    basis = {}
    images = {0:0,1:1}
    uses = {}
    for _,terms in rules:
        for pair in terms:
            for a in pair: uses[a//2]=uses.get(a//2,0)+1
    for linear in sorted(uses,key=lambda a:(-uses[a],a)):
        val=linear
        expr=0
        while val:
            pivot=val.bit_length()-1
            if pivot not in basis:
                new=2<<len(basis)
                basis[pivot]=val,expr^new
                expr=new
                break
            v,s=basis[pivot]
            val^=v
            expr^=s
        images[linear*2]=expr
        images[linear*2+1]=expr|1
    return len(basis),[(rhs,[(images[a],images[b]) for a,b in terms]) for rhs,terms in rules]

def run(path,budget):
    K=int(path.stem)
    n,rules=equations(FORMS,K,set(json.loads(path.read_text())))
    rank,reduced=compact(rules)
    stats=dict(contradictions=0,linear_steps=0,splits=0)
    ok=reduce_system(rank,reduced,monotonic()+budget,stats)
    return K,n,rank,ok,stats

if __name__=='__main__':
    import sys
    for path in sorted(Path('triple-cores').glob('*.json')):
        print(*run(path,float(sys.argv[1])),flush=True)
