"""Separate a target cubic from the exterior ideal of the mixed linear forms."""
from itertools import combinations
from compare_isotropic import kernel, exterior, triple


def separate(model,rows,rho):
    # The first 14-rho left pure factors vanish in the unrestricted gauge.
    result=[]
    for r,row in enumerate(rows):
        forms=[]
        for i,pair in enumerate(model):
            for side in (0,1):
                if side==0 and i<14-rho:
                    continue
                mate=pair[1-side]
                forms.append(sum(m^(1<<r) for m in mate if m&3==1<<r))
        k=sorted(kernel(forms),key=lambda w:(w.bit_count(),w))
        answer=None
        # Extract the seven 3x3 determinants directly from target triples.
        # Contract a,b first, reuse the resulting linear form for every c.
        for i,a in enumerate(k):
            for j in range(i+1,len(k)):
                b=k[j]
                ab=exterior(a,b)
                t=0
                for q in row:
                    for e in ab:
                        if e&q==e:
                            t^=q^e
                for c in k[j+1:]:
                    if (c&t).bit_count()%2:
                        score=a.bit_count()+b.bit_count()+c.bit_count()
                        if answer is None or score<answer[0]:
                            answer=(score,[a,b,c])
        if answer:
            result.append([r,answer[1]])
    return result


def emit(r,directions,row,rho,names,pair_index,zeros):
    if r not in (0,1) or len(directions)!=3 or any(
            v<=0 or v>=1<<23 or v&3 for v in directions):
        raise ValueError("invalid target row probe")
    f=triple(exterior(*directions[:2]),directions[2])
    if not len(f&row)%2:
        raise ValueError("target row vanishes on probe")
    clauses=[]
    for side,mate in (("a","b"),("b","a")):
        for i,factor in enumerate(names[mate]):
            if side=="a" and i<14-rho:
                continue
            for d in directions:
                bits=[factor[pair_index[r,v]] for v in range(2,23) if d>>v&1]
                bits=[x for x in bits if x not in zeros]
                if bits:
                    clauses.append(bits[0] if len(bits)==1 else "(xor "+" ".join(bits)+")")
    return "(assert (or "+" ".join(clauses)+"))" if clauses else "(assert false)"
