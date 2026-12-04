"""Rank of the obstruction map from simultaneous mixed annihilators."""
from functools import lru_cache
from itertools import combinations
from audit_block_lines import basis
from compare_isotropic import kernel
from mixed_joint import edges,edge_index

units = [1<<i for i in range(2,23)]
insertion = {b:{a:1<<edge_index[a|b] for a in units if a!=b} for b in units}


@lru_cache(maxsize=8192)
def wedge_column(form):
    bits = [b for b in units if b&form]
    return tuple(sum(insertion[a][b] for b in bits if b!=a) for a in units)


def dimensions(linears,targets):
    annihilator = kernel([f for pair in linears for f in pair])
    if not annihilator:
        return 0,0
    columns=[]
    for a,b in linears:
        columns.extend(x | (y<<len(edges)) for x,y in zip(wedge_column(a),wedge_column(b)))
    span=basis(columns)
    before=len(span)
    for x in annihilator:
        rhs=0
        for r,row in enumerate(targets):
            for q in row:
                support=q&x
                while support:
                    v=support&-support
                    support^=v
                    rhs^=1<<(len(edges)*r+edge_index[q^v])
        while rhs:
            p=rhs.bit_length()
            if p not in span:
                span[p]=rhs
                break
            rhs^=span[p]
    return len(annihilator),len(span)-before
