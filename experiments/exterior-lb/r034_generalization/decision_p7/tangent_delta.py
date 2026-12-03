"""Find sparse quartet tests orthogonal to all single-factor changes at a given witness."""
import ast
import json
from itertools import combinations
from pathlib import Path

from row_lift_walk import indices, masks, target

def witness():
    line = next(s for s in Path('row-lift-align.log').read_text().splitlines()
                if s.startswith('partial target mask 112 '))
    return [set(f) for pair in ast.literal_eval(line.split(' verified products ')[1]) for f in pair]

def main():
    forms = witness()
    pairs = masks(range(23),2)
    quartets = masks(range(23),4)
    pos = {m:j for j,m in enumerate(pairs)}
    rhs = [2 | t for t in target(3,1)[:4]]
    # A row is the linear functional on the 14 arbitrary quadratic increments.
    # Primary rows first in support-size order, then output relations.
    rows = []
    for k,q in enumerate(quartets):
        coeff = 0
        for j,f in enumerate(forms):
            for m in f:
                if m & q == m:
                    coeff |= 1 << ((j^1)*len(pairs)+pos[q ^ m])
        rows.append((coeff,k))
    basis = {}
    duals = {}
    for coeff,k in sorted(rows,key=lambda t:(t[0].bit_count(),t[1])):
        label = 1 << k
        while coeff:
            p = coeff.bit_length()-1
            if p not in basis:
                basis[p] = coeff,label
                break
            coeff ^= basis[p][0]
            label ^= basis[p][1]
        if coeff:
            continue
        support = [quartets[j] for j in indices(label)]
        sig = sum(1 << i for i,q in enumerate(rhs) if q in support)
        if sig and (sig not in duals or len(support)<len(duals[sig])):
            duals[sig] = support
    print('derivative rank',len(basis),'ambient',len(quartets))
    print('signatures and support sizes',sorted((s,len(c)) for s,c in duals.items()))
    Path('tangent-duals.json').write_text(json.dumps(duals,indent=2)+'\n')

if __name__=='__main__':
    main()
