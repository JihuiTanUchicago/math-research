"""Compute the degree-two annihilator modulo an archived quadratic span."""
from itertools import combinations
from time import monotonic
from shared_cubic import load_forms,target_rows
from extension_probe import insert
import json


def contains_decomposable(h,edges,d):
    # Evaluate the Pluecker quadrics on every nonzero combination in H.
    # A nonzero alternating form has rank two iff all four-index Pfaffians vanish.
    basis=list(h.values())
    index={e:i for i,e in enumerate(edges)}
    tests=[tuple(index[(1<<u)|(1<<v)] for u,v in ((a,b),(c,e),(a,c),(b,e),(a,e),(b,c)))
           for a,b,c,e in combinations(range(d),4)]
    w=0
    for i in range(1,1<<len(basis)):
        w^=basis[(i&-i).bit_length()-1]
        for a,b,c,e,f,g in tests:
            if ((w>>a & w>>b)^(w>>c & w>>e)^(w>>f & w>>g)) & 1:
                break
        else:
            return True
    return False


def check(s,forms,target):
    # Renumber pure coordinates locally so all generators are small masks.
    d=len(s)
    units=[1<<j for j in range(d)]
    edges=[sum(t) for t in combinations(units,2)]
    triples=[sum(t) for t in combinations(units,3)]
    fives={sum(t):1<<i for i,t in enumerate(combinations(units,5))}
    original=lambda t: sum(1<<s[j] for j in range(d) if t>>j&1)
    old_edges=[original(t) for t in edges]
    h={}
    for form in forms:
        insert(h,sum(1<<j for j,e in enumerate(old_edges) if e in form))
    if contains_decomposable(h,edges,d):
        return None
    ideal={}
    for w in h.values():
        supp=[m for j,m in enumerate(edges) if w>>j&1]
        for t in triples:
            insert(ideal,sum(fives[m|t] for m in supp if not m&t))
    previous=len(ideal)
    tr=[t for t in triples if original(t) in target]
    for m in edges:
        insert(ideal,sum(fives[m|t] for t in tr if not m&t))
    gain=len(ideal)-previous
    return previous,gain,len(edges)-len(h),h


def restore_two(path,rows,active,pair_index,zeros):
    from pathlib import Path
    from extension_probe import emit
    records=[json.loads(line.split(" ",1)[1]) for line in Path(path).read_text().splitlines()
             if line.startswith("certificate ")]
    if len(records)!=1:
        raise ValueError("expected exactly one degree-two certificate")
    s,r,words,old_rank,old_gain=records[0]
    if r not in (0,1) or sorted(set(s))!=s or not set(s)<=set(range(2,23)):
        raise ValueError("invalid projection")
    pairs=[(1<<u)|(1<<v) for u,v in combinations(s,2)]
    if any(w<=0 or w>=1<<len(pairs) for w in words):
        raise ValueError("invalid quadratic word")
    forms=[{e for j,e in enumerate(pairs) if w>>j&1} for w in words]
    result=check(s,forms,rows[r])
    if result is None:
        raise ValueError("decomposable element in projected span")
    rank,gain,required,h=result
    if gain!=required or rank!=old_rank:
        raise ValueError("rank-three cut does not apply to this target")
    print("validated projected quotient rank >=3",len(s),rank,gain,flush=True)
    return emit(s,h,active,pair_index,zeros,threshold=3)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("model")
    p.add_argument("dimensions",nargs="+",type=int)
    a=p.parse_args()
    forms=load_forms(a.model+".jsonl")
    for d in a.dimensions:
        s=sorted([2+i+7*k for i in range(7) for k in range(3)][:d])
        start=monotonic()
        result=check(s,forms,target_rows[0])
        if result is None:
            print(d,"span contains a decomposable",flush=True)
            continue
        rank,gain,expected,h=result
        print(d,"dim H",len(h),"all nonzero elements have rank >=4",
              "ideal rank",rank,"gain",gain,"required",expected,"seconds",round(monotonic()-start,2),flush=True)
        if gain==expected:
            print("certificate",json.dumps([s,0,list(h.values()),rank,gain]),flush=True)
            break
