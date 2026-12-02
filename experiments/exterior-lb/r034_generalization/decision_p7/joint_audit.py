"""Audit generated gates and all projected RHS vectors on six actual pure spans."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import re
from core_check import pairs
from decide import code_target
from joint_image import coupled

fs=[set(f) for f in json.loads(Path("joint-basis.json").read_text())]
extended=[set(f) for f in json.loads(Path("joint-extended.json").read_text())]
assert extended[:-1]==fs
index={p:j for j,p in enumerate(combinations(range(23),2))}
names={s:[[f"{s}{i}_{j}" for j in range(253)] for i in range(7)] for s in "ab"}
for lam in (2,3):
    target=code_target(7,lam)
    scripts=list(coupled([sorted(f) for f in extended],target,index,names))
    for k,script in enumerate(scripts):
        r=k%2
        f=extended[k//2]
        odd=sum(sum(1<<v for v in q[1:]) in f for q in target if q[0]==r)%2
        assert script.startswith("(assert (xor " if odd else "(assert (not (xor ")
        terms=Counter()
        for pure,mixed in re.findall(r"\(and (\(xor [^()]*\)|[ab]\d+_\d+) ([ab]\d+_\d+)\)",script):
            for atom in re.findall(r"[ab]\d+_\d+",pure):
                terms[atom,mixed]+=1
        expected=Counter()
        for q in f:
            for j,m in enumerate(pairs):
                if m&q!=m: continue
                v=(q^m).bit_length()-1
                for i in range(7):
                    for s,t in (("a","b"),("b","a")):
                        expected[names[s][i][j],names[t][i][index[r,v]]]+=1
        assert terms==expected
    print("lambda",lam,"expanded projected equations verified",len(scripts))

normals=[]
for file in ("core-models","core-more","core-probe-models","core-triple-models","core-union-models","shared-models","joint-models"):
    model=json.loads(Path(file+".jsonl").read_text().splitlines()[0])
    columns=[]
    for sides in model:
        for word in sides:
            pure=[m for j,m in enumerate(pairs) if not m&3 and int(word,16)>>j&1]
            for v in range(2,23):
                cubic={m|(1<<v) for m in pure if not m&(1<<v)}
                columns.append(sum((len(f&cubic)%2)<<i for i,f in enumerate(fs)))
    image={0}
    for col in columns: image.update([a^col for a in image])
    annihilator=[u for u in range(64) if all((u&col).bit_count()%2==0 for col in columns)]
    for rhs in range(64):
        assert (rhs in image)==all((u&rhs).bit_count()%2==0 for u in annihilator)
    rhs=[sum((sum(sum(1<<v for v in q[1:]) in f for q in code_target(7,3) if q[0]==r)%2)<<i
             for i,f in enumerate(fs)) for r in (0,1)]
    print(file,"dimension",len(image).bit_length()-1,"nonzero normals",annihilator[1:],
          "row membership",[y in image for y in rhs],"all 64 rhs verified")
    if file!="joint-models":
        assert len(annihilator)==2 and any(y not in image for y in rhs)
        normals.append(annihilator[1])
span={0}
for u in normals: span.update([v^u for v in span])
print("dimension of required normal span",len(span).bit_length()-1)
assert len(span)==64

from joint_image import image,target_rows
from shared_cubic import load_forms
im=image(load_forms("joint-extra-models.jsonl"),extended)
ts=[sum((len(t&f)%2)<<i for i,f in enumerate(extended)) for t in target_rows(3)]
print("second fresh model: projected dimension",len(im).bit_length()-1,"row membership",[t in im for t in ts])
assert len(im)==128
