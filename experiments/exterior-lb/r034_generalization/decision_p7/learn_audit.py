"""Independently verify every logged lazy image test, its retained cuts and rank."""
import json
from itertools import combinations
from pathlib import Path
from core_check import pairs

pure=[1<<v for v in range(2,23)]
quads=[sum(q) for q in combinations(pure,3)]
idx={q:i for i,q in enumerate(quads)}

def packed(support):
    return sum(1<<idx[q] for q in set(support))

def audit(log,samples,lam,initial=()):
    targets=[packed([sum(1<<v for v in (2+j,9+(r+j)%7,16+(r+lam*j)%7))
                     for j in range(7)]) for r in (0,1)]
    checks=[l.split() for l in Path(log).read_text().splitlines() if l.startswith("image_rank ")]
    assignments=[json.loads(l) for l in Path(samples).read_text().splitlines()]
    assert len(checks)==len(assignments)
    passed=0
    prior=[packed(f) for f in initial]
    learned=[]
    planes=0
    for record,model in zip(checks,assignments):
        basis={}
        def reduce(col):
            while col:
                pivot=(col&-col).bit_length()-1
                if pivot not in basis: break
                col^=basis[pivot]
            return col
        columns=[]
        for pair in model:
            for entry in pair:
                form=[m for i,m in enumerate(pairs) if not m&3 and int(entry,16)>>i&1]
                for v in pure:
                    col=packed([v|m for m in form if not v&m])
                    columns.append(col)
                    row=reduce(col)
                    if row: basis[(row&-row).bit_length()-1]=row
        assert int(record[1])==len(basis)
        for f in prior+learned: assert any((f&c).bit_count()%2 for c in columns)
        inside=[reduce(t)==0 for t in targets]
        if record[-1]=="pass":
            assert all(inside)
            passed+=1
            continue
        assert not all(inside)
        new=[packed(list(map(int,part.split(",")))) for part in record[-1].split(";")]
        for f in new:
            assert all((f&c).bit_count()%2==0 for c in columns)
            assert any((f&t).bit_count()%2 for t in targets)
        if len(new)==3:
            assert new[2]==new[0]^new[1]
            assert len({tuple((f&t).bit_count()%2 for t in targets) for f in new})==3
            planes+=1
        learned.extend(new)
    print(log,"candidates",len(checks),"both rows in image",passed,
          "failed image",len(checks)-passed,"learned functionals",len(learned),"planes",planes)
    return [[quads[i] for i in range(len(quads)) if f>>i&1] for f in learned]

if __name__=="__main__":
    for rho in (10,14):
        retained=[]
        for name,samples in [(f"learn-leaf{rho}",f"learn-models{rho}"),(f"learn-plane{rho}",f"learn-plane{rho}")]:
            data=audit(name+".log",samples+".jsonl",3)
            for f in data:
                if f not in retained: retained.append(f)
        Path(f"learn-cuts{rho}.json").write_text(json.dumps(retained)+"\n")
    for lam in (2,3):
        audit(f"learn-control{lam}.log",f"learn-control{lam}.jsonl",lam)
    old=json.loads(Path("learn-cuts10.json").read_text())
    new=audit("learn-replay10.log","learn-replay10.jsonl",3,old)
    Path("learn-restart10.json").write_text(json.dumps(old+[f for f in new if f not in old])+"\n")
