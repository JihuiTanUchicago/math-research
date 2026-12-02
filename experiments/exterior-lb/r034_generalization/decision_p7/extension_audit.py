"""Independent exterior expansion and rank checks for the projected extension cuts."""
import json
from itertools import combinations
from pathlib import Path
from functools import lru_cache
from compare_check import pair_masks, target, simplifier,pair_index
from extension_probe import emit


def low_reduce(x,basis):
    while x:
        pivot=x & -x
        if pivot not in basis:
            break
        x ^= basis[pivot]
    return x


def low_insert(basis,x):
    x=low_reduce(x,basis)
    if x:
        basis[x & -x]=x


@lru_cache(maxsize=16)
def selected_cols(indices):
    edges=[(1<<u)|(1<<v) for u,v in combinations(indices,2)]
    return [pair_masks.index(mask) for mask in edges]


def model_rows(model,indices):
    cols=selected_cols(tuple(indices))
    words=(int(word,16) for pair in model for word in pair)
    return [sum(((w>>i)&1)<<j for j,i in enumerate(cols)) for w in words]


def independent(record,model,lam):
    s,r,h,rank=record
    two=[sum(1<<i for i in e) for e in combinations(s,2)]
    four={sum(1<<i for i in q):1<<j for j,q in enumerate(combinations(s,4))}
    old={}
    for word in h:
        low_insert(old,word)
    assert len(old)==len(h)
    initial=model_rows(model,s)
    assert all(not low_reduce(w,old) for w in initial)
    source={}
    for w in initial:
        low_insert(source,w)
    assert len(source)==len(old)
    # Build from actual sampled rows, with a pivot rule different from the solver.
    ideal={}
    for w in source.values():
        supp=[m for j,m in enumerate(two) if w>>j&1]
        for e in two:
            low_insert(ideal,sum(four[m|e] for m in supp if not m&e))
    assert len(ideal)==rank
    restricted=sum(1<<i for i in s)
    terms={q^1<<r for q in target(lam) if q & 1<<r}
    for i in s:
        v=1<<i
        col=sum(four[t|v] for t in terms if t&restricted==t and not t&v)
        low_insert(ideal,col)
    assert len(ideal)==rank+len(s)
    return old


def distance(model,s,old):
    rows=model_rows(model,s)
    # Include the old pivots in the elimination even after new pivots are inserted.
    ext=old.copy()
    for w in rows:
        low_insert(ext,w)
    return len(ext)-len(old)


def emitter_check(rec,model,old):
    s,r,h,rank=rec
    check,close=simplifier()
    cases=[model]
    # Change coefficient words in zero, one or two factors. Validate rank
    # using the independent column order before comparing the SMT predicate.
    for count in (1,2):
        edited=[list(p) for p in model]
        for u,v in combinations(s,2):
            j=pair_index[u,v]
            edited[0][count-1]=format(int(model[0][count-1],16)^1<<j,"x")
            if count==2:
                edited[0][0]=cases[1][0][0]
            if distance(edited,s,old)==count:
                break
        assert distance(edited,s,old)==count
        cases.append(edited)
    for model in cases:
        rows=[["true" if int(w,16)>>j&1 else "false" for j in range(len(pair_masks))]
              for pair in model for w in pair]
        script=emit(s,{w.bit_length()-1:w for w in h},rows,pair_index,{"false"})
        assert check(script[8:-1])==str(distance(model,s,old)>=2).lower()
    close()


def audit(name):
    records=[]
    models=[json.loads(l) for l in Path(name+".jsonl").read_text().splitlines()]
    pos=0
    for line in Path(name+".log").read_text().splitlines():
        if line.startswith("extension "):
            rec=json.loads(line.split(" ",1)[1])
            old=independent(rec,models[pos],3)
            if not records:
                emitter_check(rec,models[pos],old)
            records.append((pos,rec,old))
        elif line.startswith("image_rank "):
            pos+=1
    assert pos==len(models)
    previous=0
    for j,rec,old in records:
        for model in models[j+1:]:
            assert distance(model,rec[0],old)>=2
            previous+=1
    print(name,"candidates",pos,"rank certificates",len(records),"later rank tests",previous)
    if records:
        _,rec,old=records[0]
        print("first certificate: restricted dimension",len(rec[0]),"ideal rank",rec[3],
              "augmented",rec[3]+len(rec[0]),"SMT checks at quotient ranks 0,1,2 passed")
    return records


if __name__=="__main__":
    for rho in (10,14):
        audit("compare-extension"+str(rho))
