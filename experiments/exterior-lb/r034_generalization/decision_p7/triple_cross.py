"""Apply verified triple cores to other triples after rechecking affine inclusion."""
from pathlib import Path
import json
from transfer_triples import BASE,FORMS,variables_used,included
from patch_coordinate_check import kernel_coordinates

def verified():
    keys={int(s.split()[0]) for s in Path('triple-checked.log').read_text().splitlines() if s.split()[3]=='True'}
    keys.update(int(s.split()[0]) for s in Path('triple-retry.log').read_text().splitlines() if s.split()[1]!='unknown')
    return keys

def main():
    keys=verified()
    sources=[]
    for k in keys:
        core=json.loads(Path(f'triple-cores/{k}.json').read_text())
        sources.append((len(core),k,core,kernel_coordinates(k,FORMS)[0]))
    transferred=[]
    pending=[]
    groups=json.loads(Path('transfer-refute.json').read_text())['open']
    for g in groups:
        k=BASE|sum(1<<i for i in g)
        if k in keys: continue
        current,_=kernel_coordinates(k,FORMS)
        for _,old,core,mapping in sorted(sources):
            coords=variables_used(core,mapping,current)
            if included(coords,mapping,current):
                transferred.append([g,old])
                break
        else: pending.append(g)
    Path('triple-pending.json').write_text(json.dumps(dict(verified=sorted(keys),transferred=transferred,pending=pending),indent=2)+'\n')
    print('directly checked',len(keys),'additional transfers',len(transferred),'remaining triples',len(pending))

if __name__=='__main__': main()
