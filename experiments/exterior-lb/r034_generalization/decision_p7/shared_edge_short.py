"""Enumerate short candidate-specific contradictions in all target-incident edge systems."""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from compare_check import pairs
from decide import code_target
from mixed_joint import partners
from shared_edge_audit import targets


def short(model,rho,lam):
    words = [int(model[i][s],16) for i,s in partners(rho)]
    target = code_target(7,lam)
    certs = set()
    for u,v in targets(lam):
        table = []
        for r in range(2):
            for w in range(21):
                if w in (u,v):
                    continue
                q = tuple(sorted((u+2,v+2,w+2)))
                # Pack columns of mixed factors into disjoint fields, one per pure edge.
                lhs = 0
                for j,k in enumerate(q):
                    column = sum((word>>pairs.index((r,k))&1)<<i for i,word in enumerate(words))
                    lhs |= column << (rho*pairs.index(q[:j]+q[j+1:]))
                table.append((lhs,(r,q),int((r,*q) in target)))
        for size in (1,2,3):
            for subset in combinations(table,size):
                # Only odd right-hand sides can refute.
                if sum(t[2] for t in subset)%2==0:
                    continue
                total=0
                for lhs,_,_ in subset:
                    total ^= lhs
                if not total:
                    certs.add(tuple(sorted(t[1] for t in subset)))
    return sorted(certs,key=lambda c:(len(c),c))


if __name__ == '__main__':
    model=json.loads(Path('leaf-10-00-120-retry.jsonl').read_text().splitlines()[0])
    certs=short(model,10,3)
    print('distinct short edge obstructions by weight',sorted(Counter(map(len,certs)).items()))
    used=set()
    for cert in certs:
        touched={(r,v) for r,q in cert for v in q}
        if touched.isdisjoint(used):
            used.update(touched)
            print('disjoint obstruction',cert)
