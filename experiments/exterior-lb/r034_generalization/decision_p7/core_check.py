"""Multiply and audit sampled rank-14 all-threes assignments, then find shared errors."""
import argparse
import json
from collections import Counter
from itertools import combinations
from pathlib import Path


pairs = [sum(1 << u for u in pair) for pair in combinations(range(23),2)]
pure = [p for p in pairs if p & 3 == 0]
targets = [(r,2+i,9+(r+i)%7,16+(r+3*i)%7) for r in range(2) for i in range(7)]
target = {sum(1 << u for u in q) for q in targets}


def residual(encoded, seed):
    assert len(encoded)==7 and all(len(pair)==2 for pair in encoded)
    products=[]
    pivots=[]
    for pair in encoded:
        factors=[]
        packed=[]
        for word in pair:
            bits=int(word,16)
            assert 0 <= bits < (1 << len(pairs))
            factor={m for j,m in enumerate(pairs) if bits >> j & 1}
            factors.append(factor)
            packed.append(sum(1 << j for j,m in enumerate(reversed(pure)) if m in factor))
        a,b=packed
        pa,pb=a & -a,b & -b
        assert 0 < pa < pb and a & pb == 0
        for x,y in pivots:
            assert x < pa and x < pb and not (a|b) & y
        pivots.append((pa,pb))
        products.append(factors)
    # Also check independence explicitly, irrespective of the gauge implementation.
    basis={}
    for pair in products:
        for form in pair:
            row=set(form).intersection(pure)
            while row and max(row) in basis: row ^= basis[max(row)]
            assert row
            basis[max(row)]=row
    assert len(basis)==14
    for q in targets:
        for j in range(1,4):
            left=(1<<q[0])|(1<<q[j])
            right=sum(1<<v for v in q)^left
            parity=sum((left in a and right in b)+(left in b and right in a) for a,b in products)%2
            assert parity==1
    coeff=Counter(a|b for left,right in products for a in left for b in right if not a&b)
    actual={m for m,v in coeff.items() if v%2}
    errors=actual ^ target
    assert not errors.intersection(seed | target)
    return errors


def main():
    p=argparse.ArgumentParser()
    p.add_argument("seed",type=Path)
    p.add_argument("samples",type=Path)
    p.add_argument("output",type=Path)
    args=p.parse_args()
    seed=set(json.loads(args.seed.read_text()))
    rows=[json.loads(line) for line in args.samples.read_text().splitlines()]
    assert rows
    errors=[residual(row,seed) for row in rows]
    common=set.intersection(*errors)
    counts=Counter(m for row in errors for m in row)
    # Choose up to sixteen highest-frequency necessary equations, spreading ties
    # across different quartets by deterministic numeric order.
    top=sorted(counts,key=lambda m:(-counts[m],m))[:16]
    args.output.write_text(json.dumps(sorted(seed|set(top)))+"\n")
    print("models",len(rows),"checked seed",len(seed),"target coordinates",len(target))
    print("full residual size range",min(map(len,errors)),max(map(len,errors)))
    print("errors shared by every model",len(common),"added equations",len(top))
    print("occurrences of selected errors",[counts[m] for m in top])


if __name__=="__main__":
    main()
