"""Minimum support sum over the computed separating functionals for five anchors."""
from itertools import combinations
from pathlib import Path
import json
from shared_cubic import certificates,load_forms

paths=["core-models.jsonl","core-more.jsonl","core-probe-models.jsonl",
       "core-triple-models.jsonl","core-union-models.jsonl"]
groups=[load_forms(p) for p in paths]
pool=[]
for size in range(1,5):
    for ids in combinations(range(5),size):
        rank,f=certificates([form for i in ids for form in groups[i]])
        if f: pool.append((sum(1<<i for i in ids),f))
best={0:(0,[])}
for idx,(mask,f) in enumerate(pool):
    for old,(cost,indices) in list(best.items()):
        new=mask|old
        if new not in best or cost+len(f)<best[new][0]:
            best[new]=cost+len(f),indices+[idx]
cost,ids=best[31]
print("candidate subsets with separator",len(pool),"selected support sum",cost)
for i in ids: print("fixed lists",pool[i][0],"terms",len(pool[i][1]))
Path("shared-portfolio.json").write_text(json.dumps([pool[i][1] for i in ids])+"\n")
