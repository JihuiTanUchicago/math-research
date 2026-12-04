"""Replay the local proof and test its visible image on the remaining triples."""
import json
from pathlib import Path
from transfer_triples import BASE,FORMS,ZERO,variables_used
from patch_coordinate_check import kernel_coordinates
from verify_triples import rank
from patch_trace import cnf,check
import lzma

def main():
    source=3898686
    file=Path('reduced-3898686.json')
    core=json.loads(file.read_text())
    assert set(core)<=set(json.loads(Path('triple-cores/3898686.json').read_text()))
    with lzma.open('reduced-3898686.trace.xz','rt') as f:
        print('checked source clauses',check(cnf(source,file),f))
    old,_=kernel_coordinates(source,FORMS)
    pending=[]
    hits=[]
    for g in json.loads(Path('triple-pending.json').read_text())['pending']:
        k=BASE|sum(1<<v for v in g)
        if k==source: continue
        new,_=kernel_coordinates(k,FORMS)
        coords=variables_used(core,old,new)
        a=[old.get(p,ZERO)[j] for p,j in coords]
        b=[new.get(p,ZERO)[j] for p,j in coords]
        shift=max(x.bit_length() for x in a)
        r=rank(a)
        joint=rank([x|(y<<shift) for x,y in zip(a,b)])
        print('extra',g,'rank',r,'joint',joint,'transfer',r==joint)
        (hits if joint==r else pending).append(g)
    assert len(hits)+len(pending)==15
    print('transfers',len(hits),'checked',120-len(pending),'open',len(pending))
    Path('reduced-pending.json').write_text(json.dumps(dict(transfers=hits,pending=pending),indent=2)+'\n')

if __name__=='__main__': main()
