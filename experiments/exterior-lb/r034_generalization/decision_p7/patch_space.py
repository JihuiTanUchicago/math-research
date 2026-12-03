"""Exact outside equations, followed by the degree-two span test inside a coordinate space."""
from itertools import combinations
from pathlib import Path
from row_lift_walk import check, column, indices, masks, reduce_vector, target
from tangent_delta import witness

QUARTS = masks(range(23),4)
IDX = {m:i for i,m in enumerate(QUARTS)}

def run(forms, K, delta, certificate=None):
    pairs=masks(list(indices(K)),2)
    width=len(pairs)
    inside={q:i for i,q in enumerate(masks(list(indices(K)),4))}
    keep=sum(1<<IDX[q] for q in inside)
    outside={}
    kernel=[]
    for j in range(14):
        for k,m in enumerate(pairs):
            col=column(forms[j^1],m,IDX) & ~keep
            val,src=reduce_vector(col,1<<(width*j+k),outside)
            if val:
                outside[val.bit_length()-1]=val,src
            else:
                kernel.append(src)
    def decode(s):
        edits=[[] for _ in range(14)]
        for k in indices(s):
            edits[k//width].append(pairs[k%width])
        return edits
    def wedge(a,b):
        val=0
        for m in a:
            for n in b:
                if not m&n:
                    val ^= 1<<inside[m|n]
        return val
    cols=[decode(s) for s in kernel]
    restricted=[[m for m in f if not m & ~K] for f in forms]
    rhs=sum(1<<inside[2|t] for i,t in enumerate(target(3,1)) if delta>>i&1)
    span={}
    def add(v):
        while v:
            k=v.bit_length()-1
            if k not in span:
                span[k]=v
                return
            v ^= span[k]
    def validate(s):
        changes=decode(s)
        result=[f.symmetric_difference(ed) for f,ed in zip(forms,changes)]
        check(result,3,112^delta)
        return result
    linear=[]
    for i,col in enumerate(cols):
        v=0
        for j in range(14):
            v ^= wedge(col[j],restricted[j^1])
            if j%2==0:
                v ^= wedge(col[j],col[j+1])
        if v==rhs: return len(kernel),len(span),'witness',validate(kernel[i])
        linear.append(v)
        add(v)
    for i,j in combinations(range(len(cols)),2):
        v=0
        for k in range(14):
            v ^= wedge(cols[i][k],cols[j][k^1])
        if (v^linear[i]^linear[j])==rhs:
            return len(kernel),len(span),'witness',validate(kernel[i]^kernel[j])
        add(v)
    rem=rhs
    while rem and rem.bit_length()-1 in span:
        rem ^= span[rem.bit_length()-1]
    if rem and certificate is not None:
        bit=1 << (rem.bit_length()-1)
        for q,j in inside.items():
            v=1<<j
            for pivot in sorted(span,reverse=True):
                if v>>pivot&1: v ^= span[pivot]
            if v & bit: certificate.append(q)
    return len(kernel),len(span),'outside-span' if rem else 'undecided',None

if __name__=='__main__':
    forms=witness()
    for delta in (1,2,4,8,3,5,6,9,10,12,7,11,13,14,15):
        K=2
        for i,t in enumerate(target(3,1)):
            if delta>>i&1: K|=t
        n,rank,state,sol=run(forms,K,delta)
        print('add',delta,'space',K,'dimension',K.bit_count(),'kernel',n,'span',rank,state,flush=True)
        if sol:
            print('partial target mask',112^delta,'verified products',[(sorted(a),sorted(b)) for a,b in zip(sol[::2],sol[1::2])],flush=True)
            if delta==15:
                from verify import verify
                path=Path('patch-full.log')
                path.write_text('Verified SAT witness: '+repr([(sorted(a),sorted(b)) for a,b in zip(sol[::2],sol[1::2])])+'\n')
                verify(path,3)
                break
