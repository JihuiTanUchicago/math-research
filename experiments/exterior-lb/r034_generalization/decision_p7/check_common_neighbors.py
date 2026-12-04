"""Independent row-wise elimination of the contraction test on representative neighbors."""
import json
from itertools import combinations
from pathlib import Path
from random import Random
from audit_block_lines import basis
from audit_sparse_pairs import indices
from common_contraction import dimensions
from compare_isotropic import kernel
from decide import code_target
from mixed_joint import partners


def direct(ls,tr):
    xs = kernel([l for pair in ls for l in pair])
    # One packed row has the full coefficient part above the target signatures.
    eq=[]
    for r in range(2):
        for a,b in combinations(range(2,23),2):
            col_a = [j for j,pair in enumerate(ls) if pair[r]>>a&1]
            col_b = [j for j,pair in enumerate(ls) if pair[r]>>b&1]
            row = sum(1<<(21*j+b-2) for j in col_a) | sum(1<<(21*j+a-2) for j in col_b)
            ab=(1<<a)|(1<<b)
            third=sum(q^ab for q in tr[r] if q&ab==ab)
            sig=sum(((x&third).bit_count()%2)<<j for j,x in enumerate(xs))
            eq.append((row<<len(xs))|sig)
    return len(xs),len(basis(eq))-len(basis(e>>len(xs) for e in eq))


if __name__=='__main__':
    m=json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
    words=[int(m[i][s],16) for i,s in partners(10)]
    ls=[[sum((w>>k&1)<<(2+j) for j,k in enumerate(ix)) for ix in indices] for w in words]
    tr=[{sum(1<<v for v in q[1:]) for q in code_target(7,3) if q[0]==r} for r in (0,1)]
    rng=Random(833)
    for distance in (0,1,2,3,8):
        trials=1 if distance==0 else 30
        for _ in range(trials):
            changed=[p.copy() for p in ls]
            for pos in rng.sample(range(420),distance):
                i,k=divmod(pos,42)
                r,v=divmod(k,21)
                changed[i][r]^=1<<(2+v)
            assert dimensions(changed,tr)==direct(changed,tr)
        print('distance',distance,'independent row/column rank matches',trials)
