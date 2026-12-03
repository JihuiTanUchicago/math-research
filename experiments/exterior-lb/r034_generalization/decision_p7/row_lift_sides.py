"""Try all 128 choices of fixed sides through each recorded partial witness."""
import ast
from collections import Counter
from pathlib import Path

from row_lift_walk import check, column, indices, masks, reduce_vector, target
from verify import verify


def run(forms, prior):
    pairs = masks(range(23), 2)
    idx = {q:i for i,q in enumerate(masks(range(23),4))}
    check(forms, 3, prior)
    columns = [[column(f, m, idx) for m in pairs] for f in forms]
    slopes = [1 << idx[2 | t] for t in target(3, 1)]
    seen = Counter()
    record = prior.bit_count()
    def visit(i, basis, sides):
        nonlocal record
        if i < 7:
            for side in (2*i,2*i+1):
                new = basis.copy()
                for j, col in enumerate(columns[side ^ 1]):
                    col, label = reduce_vector(col, 1 << (i*len(pairs)+j), new)
                    if col:
                        new[col.bit_length()-1] = col, label
                visit(i+1,new,sides+[side])
            return
        residues = []
        for v in slopes:
            lab = 0
            for p in sorted(basis,reverse=True):
                if v >> p & 1:
                    v ^= basis[p][0]
                    lab ^= basis[p][1]
            residues.append((v,lab))
        hi = prior.bit_count()
        for delta in range(1,128):
            size = (prior ^ delta).bit_count()
            if size <= hi:
                continue
            v = lab = 0
            for b in indices(delta):
                v ^= residues[b][0]
                lab ^= residues[b][1]
            if v:
                continue
            out = [f.copy() for f in forms]
            for j in indices(lab):
                k, idx_pair = divmod(j,len(pairs))
                out[sides[k]].symmetric_difference_update([pairs[idx_pair]])
            check(out,3,prior ^ delta)
            hi = size
            if hi > record:
                record = hi
                products = [(sorted(a),sorted(b)) for a,b in zip(out[::2],out[1::2])]
                print('improved mask',prior ^ delta,'verified products',products,flush=True)
                if hi == 7:
                    path = Path('row-side-witness3.log')
                    path.write_text('Verified SAT witness: ' + repr(products) + '\n')
                    verify(path,3)
                    raise SystemExit
        seen[hi] += 1
    visit(0,{},[])
    print('starting mask',prior,'fixed-side choices by largest liftable size',sorted(seen.items()))

if __name__ == '__main__':
    for line in Path('row-lift-align.log').read_text().splitlines():
        if line.startswith('partial target mask'):
            desc, raw = line.split(' verified products ')
            run([set(f) for pair in ast.literal_eval(raw) for f in pair],int(desc.split()[-1]))
