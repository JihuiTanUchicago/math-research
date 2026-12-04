"""Replay the 35 new local refutations and verify their disjoint accounting."""
import json
from pathlib import Path
from time import monotonic
from itertools import combinations
from transfer_triples import BASE,FORMS,variables_used,ZERO
from patch_coordinate_check import kernel_coordinates
from patch_refute import reduce_system,equations
from triple_certificate import compact

def get(path): return json.loads(Path(path).read_text())
def mask(g): return BASE|sum(1<<v for v in g)
def rank(cols):
    pivots={}
    for v in cols:
        while v:
            j=v.bit_length()-1
            if j not in pivots:
                pivots[j]=v
                break
            v ^= pivots[j]
    return len(pivots)

def replay(k,core,compressed):
    n,r=equations(FORMS,k,set(core))
    if compressed: n,r=compact(r)
    stats=dict(contradictions=0,linear_steps=0,splits=0)
    assert reduce_system(n,r,monotonic()+300,stats),k

def main():
    first=get('transfer-triples.json')
    second=get('transfer-refute.json')
    end=get('triple-pending.json')
    closed=set()
    for group,src,_ in first['certified']:
        old,_=kernel_coordinates(src,FORMS)
        new,_=kernel_coordinates(mask(group),FORMS)
        coords=variables_used(get(f'patch-cores/{src}.json'),old,new)
        a=[old.get(p,ZERO)[j] for p,j in coords]
        b=[new.get(p,ZERO)[j] for p,j in coords]
        shift=max(v.bit_length() for v in a)
        assert rank(a)==rank([x|(y<<shift) for x,y in zip(a,b)])
        closed.add(mask(group))
    print('archived proof transfers checked by concatenated rank',len(closed),flush=True)
    cores={p.stem:get(p) for p in Path('patch-cores').glob('*.json') if len(get(p))<100}
    cores['union']=set.union(*(set(s) for s in cores.values()))
    for group,src,_ in second['certified']:
        k=mask(group)
        assert k not in closed
        replay(k,cores[src],False)
        closed.add(k)
    ok={int(s.split()[0]) for s in Path('triple-checked.log').read_text().splitlines() if s.split()[3]=='True'}
    retried={int(s.split()[0]):s.split()[1] for s in Path('triple-retry.log').read_text().splitlines()}
    for k in end['verified']:
        assert k not in closed and (k in ok or retried[k] in ('original','compressed'))
        replay(k,get(f'triple-cores/{k}.json'),k in ok or retried.get(k)=='compressed')
        closed.add(k)
    assert not end['transferred']
    pending={mask(g) for g in end['pending']}
    baseline={mask(g) for g,n,z in get('patch-scan-records.json') if len(g)==3 and z}
    all_groups={mask(g) for g in combinations([v for v in range(23) if not BASE>>v&1],3)}
    assert len(closed)+len(pending)+len(baseline)==len(all_groups)
    assert closed|pending|baseline==all_groups
    print('prior coordinate obstructions',len(baseline),'new checked',len(closed),'pending',len(pending),'total',len(all_groups))

if __name__=='__main__': main()
