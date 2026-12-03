"""Independent row elimination for a displayed missing coefficient; no search-module import."""
import ast
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

def kernel_coordinates(K, forms):
    pairs=[(1<<i)|(1<<j) for i,j in combinations(range(23),2) if K>>i & K>>j & 1]
    n=len(pairs)
    rows={}
    for i,f in enumerate(forms):
        for m in f:
            if not m & ~K:
                continue
            for j,p in enumerate(pairs):
                if not m&p:
                    q=m|p
                    rows[q]=rows.get(q,0)^(1<<((i^1)*n+j))
    pivots={}
    for v in rows.values():
        while v:
            k=v.bit_length()-1
            if k not in pivots:
                pivots[k]=v
                break
            v^=pivots[k]
    expr=[]
    free=0
    for k in range(14*n):
        if k not in pivots:
            expr.append(1<<free)
            free+=1
            continue
        v=pivots[k]^(1<<k)
        val=0
        while v:
            lo=v&-v
            val ^= expr[lo.bit_length()-1]
            v-=lo
        expr.append(val)
    return {p:[expr[j*n+k] for j in range(14)] for k,p in enumerate(pairs)},free

def vanishes(q, mapping, forms):
    # With all six input pair coefficients zero at the starting point,
    # the coefficient change is a sum of products of two free linear forms.
    pairs=[p for p in mapping if p&q==p]
    assert len(pairs)==6 and all(p not in f for p in pairs for f in forms)
    rows={}
    for p in pairs:
        for j in range(0,14,2):
            a,b=mapping[p][j],mapping[p^q][j+1]
            while a:
                bit=a&-a
                k=bit.bit_length()-1
                rows[k]=rows.get(k,0)^b
                a-=bit
    # Boolean ANF is zero iff all diagonal coefficients are zero and the
    # off-diagonal matrix is symmetric.
    for i,v in rows.items():
        if v>>i&1: return False
        while v:
            bit=v&-v
            if not rows.get(bit.bit_length()-1,0)>>i&1: return False
            v-=bit
    return True

def main():
    line=next(line for line in Path('row-lift-align.log').read_text().splitlines() if line.startswith('partial target mask 112 '))
    forms=[set(f) for ab in ast.literal_eval(line.split(' verified products ')[1]) for f in ab]
    qs=[2|(1<<(2+b))|(1<<(9+(b+1)%7))|(1<<(16+(3*b+1)%7)) for b in range(4)]
    core=0
    for q in qs: core |= q
    extra=[i for i in range(23) if not core>>i&1]
    certs=json.loads(Path('patch-full-certs.json').read_text())
    for c in certs:
        mp,n=kernel_coordinates(c['K'],forms)
        q,=c['dual']
        assert n==c['nullity'] and q in qs and vanishes(q,mp,forms)
    print('independently checked duals',len(certs),flush=True)
    records=[]
    for size in range(int(sys.argv[1])+1):
        counts=Counter()
        for group in combinations(extra,size):
            K=core | sum(1<<i for i in group)
            mp,n=kernel_coordinates(K,forms)
            zero=[b for b,q in enumerate(qs) if vanishes(q,mp,forms)]
            counts[len(zero)] +=1
            records.append([list(group),n,zero])
        print('extra variables',size,'number of identically zero missing coordinates -> spaces',sorted(counts.items()),flush=True)
    Path('patch-scan-records.json').write_text(json.dumps(records,separators=(',',':'))+'\n')

if __name__=='__main__':
    main()
