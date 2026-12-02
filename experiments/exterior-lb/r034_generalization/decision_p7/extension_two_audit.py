"""Independently check multiplication ranks by transposed elimination and factor ranks."""
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from extension_audit import low_insert, model_rows, distance
from compare_check import target, simplifier, pair_index
from extension_probe import emit


def load_record(name):
    line=next(l for l in Path(name).read_text().splitlines() if l.startswith("certificate "))
    return json.loads(line.split(" ",1)[1])


def verify_two(record,lam):
    s,r,h,claimed,gain=record
    d=len(s)
    edges=[sum(1<<v for v in p) for p in combinations(s,2)]
    triples=[sum(1<<v for v in p) for p in combinations(s,3)]
    ei={m:i for i,m in enumerate(edges)}
    ti={m:i for i,m in enumerate(triples)}
    entries=[sum((w>>i&1)<<j for j,w in enumerate(h)) for i in range(len(edges))]
    rhs={q ^ (1<<r) for q in target(lam) if q & (1<<r)}
    width=len(edges)
    echelon={}
    for five in combinations(s,5):
        q=sum(1<<v for v in five)
        left=right=0
        for u,v in combinations(five,2):
            m=(1<<u)|(1<<v)
            j=ei[m]
            t=q^m
            left |= entries[j] << (len(h)*ti[t])
            if t in rhs:
                right |= 1<<j
        x=(left<<width)|right
        while x:
            pivot=x.bit_length()-1
            if pivot not in echelon:
                echelon[pivot]=x
                break
            x^=echelon[pivot]
    actual=sum(p>=width for p in echelon)
    extra=len(echelon)-actual
    assert actual==claimed and extra==gain==width-len(h)
    hist=Counter()
    row_matrices=[]
    for w in h:
        matrix=[0]*d
        for j,(i,k) in enumerate(combinations(range(d),2)):
            if w>>j&1:
                matrix[i]|=1<<k
                matrix[k]|=1<<i
        row_matrices.append(matrix)
    matrix=[0]*d
    for i in range(1,1<<len(h)):
        step=row_matrices[(i&-i).bit_length()-1]
        matrix=[x^y for x,y in zip(matrix,step)]
        basis={}
        for x in matrix:
            low_insert(basis,x)
        hist[len(basis)]+=1
    assert min(hist)>=4
    return actual,extra,dict(sorted(hist.items()))


def check_smt(record,base):
    s,_,words,_,_=record
    old={}
    for w in words:
        low_insert(old,w)
    new=[list(p) for p in base]
    check,close=simplifier()
    for k in range(4):
        if k:
            side=(k-1)%2
            pair=(k-1)//2
            for u,v in combinations(s,2):
                j=pair_index[u,v]
                new[pair][side]=format(int(base[pair][side],16)^1<<j,"x")
                if distance(new,s,old)==k:
                    break
        assert distance(new,s,old)==k
        rows=[["true" if int(w,16)>>j&1 else "false" for j in range(253)]
              for pair in new for w in pair]
        h={w.bit_length()-1:w for w in words}
        assert len(h)==len(words)
        script=emit(s,h,rows,pair_index,{"false"},threshold=3)
        assert check(script[8:-1])==str(k>=3).lower()
    close()


if __name__=="__main__":
    for rho,src in [(10,"compare-common"),(14,"compare-extension14")]:
        record=load_record(f"compare-two{rho}.log")
        base=json.loads(Path(src+".jsonl").read_text().splitlines()[0])
        check_smt(record,base)
        rank,extra,hist=verify_two(record,3)
        print("rho",rho,"projection",len(record[0]),"ideal rank",rank,"target gain",extra,
              "matrix rank histogram",hist,"SMT checked quotient ranks 0..3",flush=True)
        old={}
        for w in record[2]:
            low_insert(old,w)
        instances=[json.loads(l) for l in Path(f"compare-rank3{rho}.jsonl").read_text().splitlines()]
        assert all(distance(model,record[0],old)>=3 for model in instances)
        print("rho",rho,"rank-three solver candidates satisfying certificate",len(instances),flush=True)
