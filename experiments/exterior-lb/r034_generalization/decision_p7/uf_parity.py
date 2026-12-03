"""Exact constant-membership test for unrestricted pure coefficients in a fixed mixed fiber."""
from itertools import combinations
from pathlib import Path
import json
from jm_unfold import affine_system
from jm_fiber import edges
from jm_residual import bits


def affine(d,individual=False):
    _,_,basis=affine_system(d,individual)
    expr=[]
    free=0
    for j in range(2940):
        if j in basis:
            x,y=basis[j]
            for i in bits(x^(1<<j)):
                y^=expr[i]
            expr.append(y)
        else:
            free+=1
            expr.append(1<<free)
    assert free==819
    return [list(bits(e)) for e in expr]


def residuals(d,individual=False):
    expr=affine(d,individual)
    index={e:i for i,e in enumerate(edges)}
    for vs in combinations(range(2,23),4):
        q=sum(1<<v for v in vs)
        coeff=set()
        for u,v in combinations(vs,2):
            edge=1<<u|1<<v
            j,k=index[edge],index[q^edge]
            for b in range(7):
                for a in expr[420*b+j]:
                    for c in expr[420*b+210+k]:
                        # constant is 0; diagonal terms reduce to linear bits.
                        t=max(a,c) if (a==c or not a or not c) else 820+820*max(a,c)+min(a,c)
                        if t in coeff: coeff.remove(t)
                        else: coeff.add(t)
        yield q,coeff


def run(d,individual=False):
    tag=("single" if individual else "")+str(d)
    pivots={}
    coords=[]
    for q,coeff in residuals(d,individual):
        trace=1<<len(coords)
        coords.append(q)
        while coeff:
            p=max(coeff)
            if p==0:
                cert=[coords[i] for i in bits(trace)]
                Path(f"uf-cert{tag}.json").write_text(json.dumps(cert)+"\n")
                print("mask",tag,"constant one; certificate length",len(cert),"processed",len(coords),flush=True)
                return
            if p not in pivots:
                pivots[p]=coeff,trace
                break
            row,t=pivots[p]
            coeff ^= row
            trace ^= t
    # A dual verifies nonmembership by giving 1 to the constant and zero to every row.
    ones={0}
    for p,(row,_) in sorted(pivots.items()):
        if len(ones&row)%2: ones.add(p)
    Path(f"uf-dual{tag}.json").write_text(json.dumps(sorted(ones))+"\n")
    print("mask",tag,"quartets",len(coords),"residual rank",len(pivots),"dual weight",len(ones),flush=True)


if __name__=="__main__":
    run(1)
    run(2)
