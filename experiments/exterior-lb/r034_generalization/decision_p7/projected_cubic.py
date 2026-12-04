"""Exact shared cubic completion under coordinate deletion, with original slot traces."""
from itertools import combinations
from mixed_joint import slots,edges,edge_index
from projected_repairs import reference,project,vertices
from common_contraction import dimensions


def obstruction(forms,target,deleted):
    # Unknowns: the projected pure coefficients of each active partner.
    pivots={}
    for k,(r,q) in enumerate(slots):
        if q&deleted:
            continue
        row=0
        for j,(a,b) in enumerate(forms):
            support=(a,b)[r]&q
            while support:
                bit=support&-support
                row |= 1<<(len(edges)*j+edge_index[q^bit])
                support^=bit
        trace=1<<k
        rhs=int(q in target[r])
        while row:
            h=row.bit_length()
            if h not in pivots:
                pivots[h]=row,rhs,trace
                break
            other,parity,earlier=pivots[h]
            row^=other
            rhs^=parity
            trace^=earlier
        else:
            if rhs:
                return [i for i in range(len(slots)) if trace>>i&1]
    return None


if __name__=='__main__':
    forms,targets=reference()
    for subset in combinations(vertices,3):
        mask=sum(1<<v for v in subset)
        if dimensions(*project(forms,targets,mask))[1]:
            continue
        cert=obstruction(forms,targets,mask)
        print(subset,'projected joint cubic', 'consistent' if cert is None else cert)
