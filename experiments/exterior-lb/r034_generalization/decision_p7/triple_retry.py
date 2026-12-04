"""Recheck unverified solver cores with longer budgets in the original and compressed bases."""
import json
from pathlib import Path
from time import monotonic
from concurrent.futures import ProcessPoolExecutor
from patch_refute import equations,reduce_system
from triple_certificate import compact
from transfer_triples import FORMS

def retry(k):
    core=set(json.loads(Path(f'triple-cores/{k}.json').read_text()))
    n,r=equations(FORMS,k,core)
    for mode,(size,rules) in [('original',(n,r)),('compressed',compact(r))]:
        stats=dict(contradictions=0,linear_steps=0,splits=0)
        if reduce_system(size,rules,monotonic()+8,stats):
            return k,mode,stats
    return k,'unknown',None

if __name__=='__main__':
    pending=[int(s.split()[0]) for s in Path('triple-checked.log').read_text().splitlines() if s.split()[3]=='False']
    with ProcessPoolExecutor(max_workers=3) as pool:
        for r in pool.map(retry,pending): print(*r,flush=True)
