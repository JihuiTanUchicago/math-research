"""Independently decode the partial-product logs into square-free exponent tuples."""
import ast
from collections import Counter
from itertools import combinations
from pathlib import Path

pairs = {2**a + 2**b: (a,b) for a,b in combinations(range(23),2)}
for line in Path('row-lift-align.log').read_text().splitlines():
    if not line.startswith('partial target mask '):
        continue
    desc, raw = line.split(' verified products ')
    mask = int(desc.split()[-1])
    products = ast.literal_eval(raw)
    assert len(products) == 7
    coeff = Counter()
    pivots = {}
    for left,right in products:
        for side in (left,right):
            assert len(side) == len(set(side))
            pure = {pairs[x] for x in side if pairs[x][0] >= 2}
            while pure and max(pure) in pivots:
                pure ^= pivots[max(pure)]
            if pure:
                pivots[max(pure)] = pure
        for x in left:
            for y in right:
                vs = pairs[x] + pairs[y]
                if len(set(vs)) == 4:
                    coeff[tuple(sorted(vs))] += 1
    expected = {(r,b+2,9+(b+r)%7,16+(3*b+r)%7) for b in range(7)
                for r in (0,1) if r==0 or mask >> b & 1}
    actual = {vs for vs,n in coeff.items() if n % 2}
    assert actual == expected
    print('mask',mask,'second-row indices',[b for b in range(7) if mask >> b & 1],
          'products',len(products),'nonzero quartics',len(actual),'pure rank',len(pivots))
