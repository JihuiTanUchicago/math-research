"""Cover impossible three-coordinate repairs by globally valid odd cubic sums."""
import json
from itertools import combinations
from pathlib import Path
from adaptive_edge import certificate
from mixed_joint import slots
from projected_repairs import vertices,project,reference
from projected_cubic import obstruction


def verify(cert,forms,targets):
    rhs=0
    unknowns=set()
    used=0
    for k in cert:
        r,q=slots[k]
        rhs ^= q in targets[r]
        used |= q
        for i,f in enumerate(forms):
            s=f[r]&q
            while s:
                b=s&-s
                unknowns.symmetric_difference_update([(i,q^b)])
                s^=b
    if not rhs or unknowns:
        raise ValueError('invalid projected refutation')
    return used


def generate():
    forms,targets=reference()
    masks=[sum(1<<v for v in vs) for vs in combinations(vertices,3)]
    pool={}
    possible=[]
    for m in masks:
        if any(not (m&used) for used in pool):
            continue
        ls,tr=project(forms,targets,m)
        cert=certificate(ls,tr)
        # Edge traces can include a deleted vertex when its target is zero.
        if not cert or any(slots[k][1]&m for k in cert):
            cert=obstruction(forms,targets,m)
        if cert is None:
            possible.append(m)
        else:
            used=verify(cert,forms,targets)
            assert not (used&m)
            pool[used]=cert
    remaining=set(masks)-set(possible)
    result=[]
    while remaining:
        used=max(pool,key=lambda u:(sum(not (m&u) for m in remaining),-len(pool[u]),-u))
        hit={m for m in remaining if not (m&used)}
        assert hit
        result.append(pool[used])
        remaining-=hit
    return possible,result


if __name__=='__main__':
    possible,certs=generate()
    print('surviving projected triples',len(possible),'certificates',len(certs))
    print('certificate sizes',[len(c) for c in certs])
    Path('coordinate-cover-seed.json').write_text(json.dumps(certs)+'\n')


def assertions(target,rho,names,pair_index,zeros):
    from mixed_joint import emit
    rows=[{sum(1<<v for v in q[1:]) for q in target if q[0]==r} for r in range(2)]
    seeds=json.loads(Path(__file__).with_name('coordinate-cover-seed.json').read_text())
    return [emit(cert,rows,rho,names,pair_index,zeros) for cert in seeds
            if sum(slots[k][1] in rows[slots[k][0]] for k in cert)%2]
