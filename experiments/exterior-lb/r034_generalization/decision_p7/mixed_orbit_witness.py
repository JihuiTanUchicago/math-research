"""Audit the new relaxed assignment, independently expanding the three cubic slots."""
import json
from itertools import combinations
from pathlib import Path
from audit_sparse_pairs import indices
from compare_check import pairs
from mixed_joint import partners
from quotient_row import images, terms

model = json.loads(Path("leaf-10-00-120-retry.jsonl").read_text().splitlines()[0])
words = [int(model[i][s],16) for i,s in partners(10)]
blocks = [[(2+b,9+(r+b)%7,16+(r+3*b)%7) for b in range(7)] for r in range(2)]
for r in range(2):
    forms = [sum((w>>k&1)<<i for i,k in enumerate(indices[r])) for w in words]
    cols = images(forms)
    # Reindex the second target row to the first-row pattern for terms().
    arranged = cols[:7]+[cols[7+(r+j)%7] for j in range(7)]+[cols[14+(r+j)%7] for j in range(7)]
    print("row",r,"odd quotient cubic coefficients",len(terms(arranged,3)))
slots = [(r,q) for r in range(2) for q in combinations(range(2,23),3)]
cert = [slots[j] for j in (573,600,1929)]
rhs = sum(q in blocks[r] for r,q in cert)%2
lhs = set()
for r,q in cert:
    for v in q:
        for j,w in enumerate(words):
            if w>>pairs.index((r,v))&1:
                lhs.symmetric_difference_update([(j,tuple(t for t in q if t!=v))])
print("three equations",cert,"remaining pure unknowns",len(lhs),"target parity",rhs)
assert not lhs and rhs==1
