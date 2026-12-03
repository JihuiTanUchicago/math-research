"""Verify an affine obstruction by evaluating its constant and every pure direction."""
import json
from pathlib import Path
from itertools import combinations
from compare_check import expand, target
from jm_fiber import mixed, literal
from row_completion import obstruction

pure_edges=[1<<a|1<<b for a,b in combinations(range(2,23),2)]

def check(factors,rho,goal,support):
    assert len(set(support))==len(support) and all(q&3 and q.bit_count()==4 for q in support)
    f=set(support)
    constant=len(f&goal)
    for i,(a,b) in enumerate(factors):
        left={m for m in a if m&3}
        right={m for m in b if m&3}
        constant+=sum((m|n) in f for m in left for n in right if not m&n)
        for mate in ([left,right] if i>=14-rho else [left]):
            for e in pure_edges:
                assert sum((e|m) in f for m in mate if not e&m)%2==0
    assert constant%2==1


def calibrated():
    from mixed_joint import solve,linear_parts
    for lam in (2,3):
        goal=target(lam)
        for mask in range(4):
            factors=[mixed(lam,b) for b in range(7)]
            for pair in factors:
                for j,side in enumerate(pair):
                    if mask>>j&1: side.add(3)
            rows=[{q^(1<<r) for q in goal if q&(1<<r)} for r in (0,1)]
            old,_,dim=solve(linear_parts(factors,14),rows)
            support,n=obstruction(factors,14,goal)
            assert old is None
            if support: check(factors,14,goal,support)
            print("lambda",lam,"uniform mask",mask,"cubic nullity",dim,
                  "full row nullity",n,"obstruction coordinates",len(support))
    assert obstruction(literal(2),14,target(2))[0]==[]


def logs(path,rho):
    trace=Path(path+".log").read_text().splitlines()
    models=[json.loads(s) for s in Path(path+".jsonl").read_text().splitlines()]
    active=set()
    checked=0
    k=-1
    for line in trace:
        if line.startswith(("row_completion_cut ","row_completion_pass ")):
            k+=1
            if line.startswith("row_completion_cut "):
                f=json.loads(line.split(" ",1)[1])
                forms,out=expand(models[k])
                check(list(zip(forms[::2],forms[1::2])),rho,target(3),f)
                assert len((out^target(3)).intersection(f))%2
                checked+=1
        if line.startswith("violated="):
            additions=list(map(int,line.split("add_masks=")[1].split(",")))
            assert not active.intersection(additions)
            active.update(additions)
    assert k+1==len(models)
    print(path,"models",len(models),"checked affine obstructions",checked,"fresh coordinates",len(active))


if __name__=="__main__":
    import sys
    calibrated()
    if len(sys.argv)>1: logs(sys.argv[1],int(sys.argv[2]))
