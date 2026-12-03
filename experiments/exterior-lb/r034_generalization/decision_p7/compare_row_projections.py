"""Compare three projections retaining the coefficient of exactly one selected color."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import json
from zipfile import ZipFile
from compare_check import target,pairs
from mixed_joint import partners

triples=list(combinations(range(2,23),3))
pure_index={e:j for j,e in enumerate(combinations(range(2,23),2))}
mixed_index={e:j for j,e in enumerate(pairs)}
goal=target(3)

def group(v): return (v-2)//7

def rowset(g):
    return sorted((r,vs) for r in range(2) for vs in triples
                  if sum(group(v)==g for v in vs)==1)

def build(rows):
    return [(int((1<<r|sum(1<<v for v in vs)) in goal),
             [(r,v,pure_index[tuple(u for u in vs if u!=v)]) for v in vs])
            for r,vs in rows]

def impossible(cols,rows):
    pivots={}
    for rhs,terms in rows:
        x=0
        for r,v,e in terms: x^=cols[r,v]<<e
        while x:
            pivot=x.bit_length()-1
            if pivot not in pivots:
                pivots[pivot]=x,rhs
                break
            y,b=pivots[pivot]
            x^=y
            rhs^=b
        if not x and rhs: return True
    return False

if __name__=="__main__":
    prefix=Path('staged47063107401')
    tri=build([(r,vs) for r in range(2) for vs in triples if len({group(v) for v in vs})==3])
    systems=[build(rowset(g)) for g in range(3)]
    union_rows=sorted(set().union(*(rowset(g) for g in range(3))))
    common=build(union_rows)
    total=Counter()
    for a in sorted(json.loads((prefix/'manifest.json').read_text()),key=lambda x:x['index']):
        with ZipFile(prefix/f"{a['index']}.zip") as z:
            rho=json.loads(z.read('job.json'))['leaf']['rho']
            for raw in z.read('models.jsonl').splitlines()[:8]:
                model=json.loads(raw)
                linears=[int(model[i][mate],16) for i,mate in partners(rho)]
                cols={(r,v):sum(((w>>mixed_index[r,v])&1)<<(210*j) for j,w in enumerate(linears))
                      for r,v in product(range(2),range(2,23))}
                base=impossible(cols,tri)
                flags=[impossible(cols,rows) for rows in systems]
                assert not base or all(flags)
                joint=any(flags) or impossible(cols,common)
                total.update(shared=int(joint),shared_only=int(joint and not any(flags)),models=1,tripartite=int(base),Y=int(flags[0]),Z=int(flags[1]),W=int(flags[2]),any_color=int(any(flags)))
    print("rows per system",len(tri),*[len(s) for s in systems],len(common))
    print(dict(total))
