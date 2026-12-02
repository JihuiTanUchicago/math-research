"""Exact one- and two-coordinate extension tests in a gauge-preserving affine fiber."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path
import json
from core_check import pairs,pure,targets,target,residual

def analyze(encoded,seed,draw=None):
    errors=residual(encoded,seed)
    left=[int(p[0],16) for p in encoded]
    right=[int(p[1],16) for p in encoded]
    index={m:j for j,m in enumerate(pairs)}
    rows=defaultdict(int)
    splits=defaultdict(int)
    variables=[]
    previous=set()
    for i,(a,b) in enumerate(zip(left,right)):
        pivot=max(j for j,m in enumerate(pairs) if m in pure and b>>j&1)
        for j,m in enumerate(pairs):
            if m in pure and (j>=pivot or j in previous):
                continue
            col=1<<len(variables)
            variables.append((i,j))
            for k,t in enumerate(pairs):
                if a>>k&1 and not t&m:
                    q=t|m
                    rows[q] ^= col
                    if q in target:
                        row_pair=m if m&3 else t
                        splits[q,row_pair] ^= col
        previous.add(pivot)

    base={}
    def reduce(row):
        for k in sorted_pivots:
            if row>>k&1: row^=base[k]
        return row
    eqs=[rows[m] for m in sorted(seed)]
    for q in targets:
        mask=sum(1<<x for x in q)
        eqs.extend(splits[mask,(1<<q[0])|(1<<v)] for v in q[1:])
    for row in eqs:
        while row:
            k=row.bit_length()-1
            if k not in base:
                base[k]=row
                break
            row ^= base[k]
    sorted_pivots=sorted(base,reverse=True)
    if draw is not None:
        count,rng=draw
        witnesses=[]
        for sample in range(count):
            move=rng.getrandbits(len(variables))
            for k in reversed(sorted_pivots):
                if (move & base[k]).bit_count()%2:
                    move ^= 1<<k
            updated=right.copy()
            while move:
                bit=move & -move
                i,j=variables[bit.bit_length()-1]
                updated[i]^=1<<j
                move^=bit
            witnesses.append([[format(a,"x"),format(b,"x")] for a,b in zip(left,updated)])
        return witnesses
    buckets=defaultdict(Counter)
    signatures={}
    missing=[sum(1<<i for i in q) for q in combinations(range(23),4)]
    for m in missing:
        if m in seed or m in target: continue
        key=(reduce(rows[m]),int(m in errors))
        buckets[key[0]][key[1]]+=1
        signatures[m]=key
    singleton=buckets[0][1]
    bad_pairs=sum(group[0]*group[1] for r,group in buckets.items() if r)
    remaining=len(missing)-len(seed)-len(target)
    bad_pairs+=singleton*(remaining-singleton)+singleton*(singleton-1)//2
    print("free entries before homogeneous equations",len(variables),"equation rank",len(base),
          "affine dimension",len(variables)-len(base))
    print("deferred coordinates",remaining,"inconsistent singletons",singleton,
          "inconsistent unordered pairs",bad_pairs,"total pairs",remaining*(remaining-1)//2)
    return signatures


if __name__=="__main__":
    seed=set(json.loads(Path("paired-next.json").read_text()))
    survivors=None
    singles=None
    files=["core-models.jsonl","core-more.jsonl"]
    import sys
    files.extend(sys.argv[1:])
    for path in files:
        for line in Path(path).read_text().splitlines():
            sig=analyze(json.loads(line),seed)
            fixed={q for q,key in sig.items() if key==(0,1)}
            if survivors is None:
                survivors={(min(a,b),max(a,b)) for a in fixed for b in sig if a!=b}
                sides=defaultdict(lambda:[[],[]])
                for q,(r,e) in sig.items():
                    if r: sides[r][e].append(q)
                for zero,one in sides.values():
                    survivors.update((min(a,b),max(a,b)) for a in zero for b in one)
                singles=fixed
            else:
                singles &= fixed
                def incompatible(a,b):
                    u,x=sig[a]
                    v,y=sig[b]
                    return a in fixed or b in fixed or (u==v and x!=y)
                survivors={pair for pair in survivors if incompatible(*pair)}
            print("still uncovered by union: singles",len(singles),"pairs",len(survivors),flush=True)
            if not survivors:
                break
        if not survivors: break
    coordinates=sorted({v for pair in survivors for v in pair})
    Path("core-pair-probe.json").write_text(json.dumps(sorted(seed|set(coordinates)))+"\n")
    print("uncovered pair endpoints",len(coordinates))
