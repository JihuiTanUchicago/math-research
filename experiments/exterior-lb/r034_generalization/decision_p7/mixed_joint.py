"""Solve both cubic rows in the same pure quadratic unknowns over F2."""
from itertools import combinations

units=[1<<v for v in range(2,23)]
edges=[a|b for a,b in combinations(units,2)]
triples=[a|b|c for a,b,c in combinations(units,3)]
color_masks=[127 << (2+7*g) for g in range(3)]
edge_index={m:i for i,m in enumerate(edges)}
slots=[(r,q) for r in range(2) for q in triples]


def partners(rho):
    for i in range(7):
        if i>=14-rho:
            yield i,1
        yield i,0


def linear_parts(factors,rho):
    return [tuple(sum(m^(1<<r) for m in factors[i][mate] if m&3==1<<r)
                  for r in range(2)) for i,mate in partners(rho)]


def solve(linears,targets,*,color_first=False):
    """Return an inconsistent row combination or one solution and its nullity."""
    rows=[0]*len(slots)
    for j,ls in enumerate(linears):
        for k,(r,q) in enumerate(slots):
            choices=q&ls[r]
            while choices:
                b=choices & -choices
                rows[k]|=1<<(len(edges)*j+edge_index[q^b])
                choices^=b
    basis={}
    order=sorted(range(len(rows)),key=lambda i:rows[i].bit_count())
    if color_first:
        # Stable partition: eliminate all nonmonochromatic equations on the
        # same basis, then add monochromatic equations with their full traces.
        order.sort(key=lambda i:any(slots[i][1] & m == slots[i][1] for m in color_masks))
    for k in order:
        x=rows[k]
        r,q=slots[k]
        y=int(q in targets[r])
        trace=1<<k
        while x:
            p=x.bit_length()-1
            if p not in basis:
                basis[p]=(x,y,trace)
                break
            v,t,h=basis[p]
            x^=v
            y^=t
            trace^=h
        if not x and y:
            return [i for i in range(len(rows)) if trace>>i&1],None,None
    solution=0
    for p,(x,y,_) in sorted(basis.items()):
        if ((x&solution).bit_count()%2)^y:
            solution|=1<<p
    forms=[{m for e,m in enumerate(edges) if solution>>(j*len(edges)+e)&1}
           for j in range(len(linears))]
    return None,forms,len(linears)*len(edges)-len(basis)


def emit(cert,targets,rho,names,pair_index,zeros):
    if len(set(cert))!=len(cert) or any(type(k)!=int or not 0<=k<len(slots) for k in cert):
        raise ValueError("invalid cubic equation index")
    if sum(slots[k][1] in targets[slots[k][0]] for k in cert)%2!=1:
        raise ValueError("invisible cubic certificate")
    groups={}
    for k in cert:
        r,q=slots[k]
        for v in range(2,23):
            if q>>v&1:
                groups.setdefault(q^(1<<v),[]).append(pair_index[r,v])
    # All partners use the same 42 mixed coordinates before forced zeros.
    # A generating basis has the same common kernel as the original probes.
    basis={}
    for indices in groups.values():
        w=sum(1<<k for k in indices)
        while w:
            pivot=w.bit_length()-1
            if pivot not in basis:
                basis[pivot]=w
                break
            w^=basis[pivot]
    for p in sorted(basis):
        for q in basis:
            if q>p and basis[q]>>p&1:
                basis[q]^=basis[p]
    probes=[]
    for mask in basis.values():
        probes.append([k for k in range(mask.bit_length()) if mask>>k&1])
    tests=[]
    for i,mate in partners(rho):
        row=names["ab"[mate]][i]
        for indices in probes:
            bits=[row[k] for k in indices if row[k] not in zeros]
            if bits:
                tests.append(bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")")
    return "(assert (or "+" ".join(tests)+"))" if tests else "(assert false)"
