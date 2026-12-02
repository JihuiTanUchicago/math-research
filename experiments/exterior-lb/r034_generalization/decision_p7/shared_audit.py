"""Check ranks by columns and cut truth tables by symbolic parity supports."""
from itertools import combinations
import json
from pathlib import Path
import re
from core_check import pairs,targets
from shared_cubic import emit

def rank(columns):
    basis={}
    for col in columns:
        while col:
            pivot=(col&-col).bit_length()-1
            if pivot not in basis:
                basis[pivot]=col
                break
            col ^= basis[pivot]
    return len(basis)

paths=["core-models.jsonl","core-more.jsonl","core-probe-models.jsonl",
       "core-triple-models.jsonl","core-union-models.jsonl"]
pure=[p for p in pairs if not p&3]
vectors=[1<<v for v in range(2,23)]
basis=[sum(t) for t in combinations(vectors,3)]
ids={q:i for i,q in enumerate(basis)}
columns=[]
for path in paths:
    model=json.loads(Path(path).read_text().splitlines()[0])
    block=[]
    for pair in model:
        for word in pair:
            form=[m for j,m in enumerate(pairs) if int(word,16)>>j&1 and not m&3]
            for v in vectors:
                block.append(sum(1<<ids[m|v] for m in form if not m&v))
    columns.append(block)
ranks=[rank(sum(columns[:k],[])) for k in range(1,6)]
print("independent image ranks",ranks)
assert ranks==[294,588,882,1176,1330]
pindex={pair:i for i,pair in enumerate(combinations(range(23),2))}
names={side:[[f"{side}{i}_{j}" for j in range(253)] for i in range(7)] for side in "ab"}
for filename in ["shared-four.json","shared-portfolio.json"]:
    covered=set()
    for f in json.loads(Path(filename).read_text()):
        mask=sum(1<<ids[q] for q in set(f))
        kills={i for i,col in enumerate(columns) if all((v&mask).bit_count()%2==0 for v in col)}
        covered|=kills
        assert any(sum(sum(1<<v for v in q[1:]) in f for q in targets if q[0]==r)%2 for r in (0,1))
        expr=next(emit([f],targets,pindex,names))
        groups=re.findall(r"\(xor ([^()]*)\)|([ab]\d+_\d+)",expr)
        actual=sorted(tuple(sorted((multi or single).split())) for multi,single in groups)
        expected=[]
        for v in vectors:
            idx=[j for j,m in enumerate(pairs) if not m&v and m|v in f]
            if idx:
                expected.extend(tuple(sorted(row[j] for j in idx)) for rows in names.values() for row in rows)
        assert actual==sorted(expected)
        print(filename,"support",len(f),"killed lists",sorted(kills),"linear parities",len(actual))
    assert len(covered)>= (4 if filename=="shared-four.json" else 5)
