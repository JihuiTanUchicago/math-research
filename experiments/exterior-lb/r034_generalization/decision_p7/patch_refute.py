"""Refute finite patches with Boolean ANF linear consequences and binary case splits."""
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from time import monotonic
from patch_coordinate_check import kernel_coordinates
from row_lift_walk import indices,target
from tangent_delta import witness

def equations(forms, K, core=None):
    mapping,n=kernel_coordinates(K,forms)
    variables=[[(a<<1)|int(p in forms[j]) for j,a in enumerate(lins)]
               for p,lins in mapping.items()]
    idx={p:i for i,p in enumerate(mapping)}
    wanted={1<<r|t for r in range(2) for t in target(3,r)}
    rules=[]
    for vs in combinations(indices(K),4):
        q=sum(1<<v for v in vs)
        if core is not None and q not in core: continue
        terms=[]
        for u,v in combinations(vs,2):
            p=(1<<u)|(1<<v)
            a,b=variables[idx[p]],variables[idx[q^p]]
            terms.extend((a[j],b[j+1]) for j in range(0,14,2) if a[j] and b[j+1])
        if terms or q in wanted: rules.append((int(q in wanted),terms))
    return n,rules

def reduce_system(n,rules,limit,history,depth=0):
    if monotonic()>=limit: return False
    offset=n+1
    @lru_cache(maxsize=None)
    def mul(a,b):
        res=(a&b) ^ ((b&~1) if a&1 else 0) ^ ((a&~1) if b&1 else 0)
        # For each higher variable j, store all cross terms with lower i>=1.
        for j in indices((a|b)&~1):
            low=(1<<j)-2
            cross=((b&low) if a>>j&1 else 0)^((a&low) if b>>j&1 else 0)
            res ^= (cross>>1) << (offset+(j-1)*(j-2)//2)
        return res
    pivots={}
    candidate=None
    candidate_key=None
    forced=[]
    import math
    def endpoints(bit):
        j=2+(math.isqrt(1+8*bit)-1)//2
        return 1+bit-(j-1)*(j-2)//2,j
    def factors(v):
        # Recover two candidate linear factors from one nonzero polar entry.
        high=v>>offset
        if not high or high.bit_count()>160: return
        i,j=endpoints(high.bit_length()-1)
        a=b=0
        for bit in indices(high):
            u,w=endpoints(bit)
            if u==i: a |= 1<<w
            if w==i: a |= 1<<u
            if u==j: b |= 1<<w
            if w==j: b |= 1<<u
        for x,y in ((a,b),(a^1,b),(a,b^1),(a^1,b^1)):
            if (v^mul(x,y))==1:
                forced.extend([x^1,y^1])
                return
    for rhs,terms in rules:
        v=rhs
        for a,b in terms:
            v ^= mul(min(a,b),max(a,b))
        if v>>offset:
            factors(v)
            key=(not(v&1), v.bit_count())
            if candidate_key is None or key<candidate_key:
                candidate,candidate_key=v,key
        while v:
            k=v.bit_length()-1
            if k==0:
                history['contradictions']+=1
                return True
            if k not in pivots:
                pivots[k]=v
                break
            v ^= pivots[k]
    for v in forced:
        while v:
            k=v.bit_length()-1
            if k==0:
                history['contradictions']+=1
                return True
            if k not in pivots:
                pivots[k]=v
                break
            v^=pivots[k]
    linear={j:v for j,v in pivots.items() if j<=n}
    def descend(relations):
        expr=[1]
        free=0
        for j in range(1,n+1):
            if j in relations:
                v=0
                for i in indices(relations[j]^(1<<j)): v^=expr[i]
                expr.append(v)
            else:
                free+=1
                expr.append(1<<free)
        @lru_cache(maxsize=None)
        def sub(val):
            res=0
            for i in indices(val): res ^= expr[i]
            return res
        next_rules=[]
        for rhs,terms in rules:
            new=[]
            for a,b in terms:
                a,b=sub(a),sub(b)
                if a and b: new.append((a,b))
            if rhs or new: next_rules.append((rhs,new))
        return reduce_system(free,next_rules,limit,history,depth+1)
    if linear:
        history['linear_steps']+=1
        return descend(linear)
    if candidate is None or depth>=128: return False
    # Branch on a variable occurring in a short nonlinear equation.
    import math
    bit=(candidate>>offset).bit_length()-1
    j=2+(math.isqrt(1+8*bit)-1)//2
    history['splits']+=1
    return all(descend({j:(1<<j)|val}) for val in (0,1))

if __name__=='__main__':
    import sys
    forms=witness()
    records=json.loads(Path('patch-scan-records.json').read_text())
    for g,n,zero in records:
        if len(g)!=2 or zero: continue
        K=1784894|sum(1<<i for i in g)
        if len(sys.argv)>2 and str(K)!=sys.argv[2]: continue
        path=Path(f'patch-cores/{K}.json')
        core=set(json.loads(path.read_text())) if path.exists() else None
        size,rules=equations(forms,K,core)
        h=dict(contradictions=0,linear_steps=0,splits=0)
        ok=reduce_system(size,rules,monotonic()+float(sys.argv[1]),h)
        print(g,'checked contradiction' if ok else 'unknown',h,flush=True)
