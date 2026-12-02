"""Empirical quotient-rank distribution for the fixed, certified H in each rank."""
from collections import Counter
import json
from pathlib import Path
from extension_two_audit import load_record
from extension_audit import low_insert,distance

for rho,names in [(10,["common","separate","triple","contracted","extension10","rank310"]),
                   (14,["extension14","rank314"])]:
    indices,r,words,_,_=load_record(f"compare-two{rho}.log")
    h={}
    for w in words:
        low_insert(h,w)
    for name in names:
        hist=Counter(distance(json.loads(line),indices,h)
                     for line in Path(f"compare-{name}.jsonl").read_text().splitlines())
        print(rho,name,"candidates",sum(hist.values()),"excluded by fixed rank-three cut",
              sum(hist[i] for i in range(3)),"histogram",dict(sorted(hist.items())))
