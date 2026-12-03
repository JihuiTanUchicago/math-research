"""Expand the six-direction description and measure its use on sampled pure products."""
from itertools import combinations
from pathlib import Path
import json
from compare_check import pair_masks

def unit(g,j): return 1<<(2+7*g+j)
def axis(g): return sum(unit(g,j) for j in range(7))
def product(directions):
    out={0}
    for x in directions:
        tmp=set()
        for m in out:
            for i in range(2,23):
                u=1<<i
                if x&u and not m&u: tmp.symmetric_difference_update({m|u})
        out=tmp
    return out

def check():
    a,b,c=unit(0,0),axis(0),axis(1)
    d,e,f=axis(2),unit(2,1),unit(2,6)
    support=product([a,d,b,f])^product([a,d,c,e])
    assert support==set(json.loads(Path('uf-cert1.json').read_text()))
    print("decomposable summands 2; support",len(support))
    seed=json.loads(Path("uf-exact.json").read_text())
    assert len(seed)==1 and set(seed[0])==support
    for name in ("jm10","leaf-10-02-180","leaf-10-02-150"):
        p=Path(name+".jsonl")
        if not p.exists(): continue
        outcomes=[]
        for line in p.read_text().splitlines():
            model=json.loads(line)
            v=0
            for pair in model:
                x,y=map(lambda w:int(w,16),pair)
                for q in support:
                    for i,m in enumerate(pair_masks):
                        if m&q==m and x>>i&1:
                            v^=y>>pair_masks.index(q^m)&1
            outcomes.append(v)
        print(name,"checked",len(outcomes),"failed parity",sum(outcomes))

if __name__=="__main__": check()
