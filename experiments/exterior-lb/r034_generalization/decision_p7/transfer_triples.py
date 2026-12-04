"""Transfer a checked quartet core when its visible factor coefficients have a smaller image."""
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json

from patch_coordinate_check import kernel_coordinates
from tangent_delta import witness

BASE = 1784894
FORMS = witness()

def variables_used(core, old, new):
    slots = set()
    for q in core:
        vs = [i for i in range(23) if q >> i & 1]
        for u,v in combinations(vs,2):
            p=(1<<u)|(1<<v)
            for j in range(0,14,2):
                pair=((p,j),(q^p,j+1))
                if any(not ((m in FORMS[s]) or old.get(m,ZERO)[s] or new.get(m,ZERO)[s])
                       for m,s in pair):
                    continue
                slots.update(pair)
    return sorted(slots)

ZERO=(0,)*14

def included(slots,old,new):
    # Reduce each old row and carry the corresponding new row as its label.
    basis={}
    for p,j in slots:
        x=old.get(p,ZERO)[j]
        y=new.get(p,ZERO)[j]
        while x:
            k=x.bit_length()-1
            if k not in basis:
                basis[k]=x,y
                break
            u,v=basis[k]
            x ^= u
            y ^= v
        if not x and y: return False
    return True

def main():
    cores=[]
    for p in sorted(Path('patch-cores').glob('*.json'),key=lambda p:len(p.read_bytes())):
        k=int(p.stem)
        cores.append((k,kernel_coordinates(k,FORMS)[0],json.loads(p.read_text())))
    groups=[g for g,n,z in json.loads(Path('patch-scan-records.json').read_text()) if len(g)==3 and not z]
    passed=[]
    open_groups=[]
    for g in groups:
        k=BASE|sum(1<<v for v in g)
        new,_=kernel_coordinates(k,FORMS)
        for oldk,old,core in cores:
            slots=variables_used(core,old,new)
            if included(slots,old,new):
                passed.append((g,oldk,len(slots)))
                break
        else: open_groups.append(g)
    print('input',len(groups),'certified by inclusion',len(passed),'open',len(open_groups))
    Path('transfer-triples.json').write_text(json.dumps(dict(certified=passed,open=open_groups),indent=2)+'\n')

if __name__=='__main__': main()
