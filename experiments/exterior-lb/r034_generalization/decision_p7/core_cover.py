"""Certify pair coverage by multiplying explicit assignments. No symbolic rank test."""
import hashlib
import json
import random
from itertools import combinations
from pathlib import Path
from core_check import residual,target
from core_fiber import analyze

seed=set(json.loads(Path("paired-next.json").read_text()))
quads=sorted({sum(1<<i for i in q) for q in combinations(range(23),4)}-seed-target)
covered=[0]*len(quads)
digest=hashlib.sha256()
rng=random.Random(34133)
count=0
for path in ["core-models.jsonl","core-more.jsonl","core-probe-models.jsonl"]:
    anchor=json.loads(Path(path).read_text().splitlines()[0])
    for model in [anchor]+analyze(anchor,seed,(100,rng)):
        errors=residual(model,seed)
        assert errors
        digest.update((json.dumps(model,separators=(",",":"))+"\n").encode())
        bit=1<<count
        for j,q in enumerate(quads):
            if q not in errors:
                covered[j] |= bit
        count+=1
    print("models multiplied",count,flush=True)
from collections import Counter
classes=Counter(covered)
masks=list(classes)
missing=sum(classes[m]*(classes[m]-1)//2 for m in masks if not m)
for j,a in enumerate(masks):
    missing+=sum(classes[a]*classes[b] for b in masks[:j] if not a&b)
print("model digest",digest.hexdigest(),"distinct coverage profiles",len(classes))
print("uncovered singletons",classes[0],"uncovered unordered pairs",missing,
      "of",len(quads)*(len(quads)-1)//2)
assert missing==0

# Search for a small set hitting the residuals of every saved model.
# Prefer pairs for which few saved models satisfy both coordinates.
ordered=sorted(zip(covered,quads),key=lambda x:(x[0].bit_count(),x[1]))
from heapq import nsmallest
promising=nsmallest(64,((int.bit_count(a&b),q,r,a&b) for a,q in ordered[:48]
                         for b,r in ordered if q<r))
triple=next(((q,r,s) for _,q,r,common in promising for c,s in ordered
             if s not in (q,r) and not c&common),None)
print("three-coordinate hitting set for the archived models",triple)
if triple:
    Path("core-triple.json").write_text(json.dumps(sorted(seed|set(triple)))+"\n")
