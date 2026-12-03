"""Exact linear feasibility of all row-containing coefficients for fixed mixed data."""
from itertools import combinations
from mixed_joint import edges, partners


def products(left,right):
    out=set()
    for m in left:
        for n in right:
            if not m&n:
                out.symmetric_difference_update((m|n,))
    return out


def obstruction(factors,rho,target):
    fixed=[[{m for m in side if m&3} for side in pair] for pair in factors]
    rhs=set(target)
    for a,b in fixed:
        rhs ^= products(a,b)
    rows={q:0 for q in rhs}
    for slot,(i,mate) in enumerate(partners(rho)):
        for k,e in enumerate(edges):
            bit=1<<(slot*len(edges)+k)
            for m in fixed[i][mate]:
                if not m&e:
                    q=e|m
                    rows[q]=rows.get(q,0)|bit
    coords=sorted(rows,key=lambda q:(rows[q].bit_count(),q))
    basis={}
    for j,q in enumerate(coords):
        x,y,t=rows[q],int(q in rhs),1<<j
        while x:
            p=x.bit_length()-1
            if p not in basis:
                basis[p]=(x,y,t)
                break
            a,b,c=basis[p]
            x,y,t=x^a,y^b,t^c
        if not x and y:
            return [v for k,v in enumerate(coords[:j+1]) if t>>k&1],None
    return [],rho*len(edges)-len(basis)
