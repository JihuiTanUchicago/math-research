"""Re-evaluate archived short equation sets after enlargement of the allowed edits."""
import json
from pathlib import Path
from time import monotonic
from patch_refute import equations,reduce_system
from transfer_triples import BASE,FORMS

def main():
    cores={}
    for path in Path('patch-cores').glob('*.json'):
        core=json.loads(path.read_text())
        if len(core)<100: cores[path.stem]=set(core)
    cores['union']=set.union(*cores.values())
    closed=[]
    remaining=[]
    for group in json.loads(Path('transfer-triples.json').read_text())['open']:
        k=BASE|sum(1<<i for i in group)
        for ident,core in sorted(cores.items(),key=lambda kv:len(kv[1])):
            n,rules=equations(FORMS,k,core)
            stats=dict(contradictions=0,linear_steps=0,splits=0)
            if reduce_system(n,rules,monotonic()+0.18,stats):
                closed.append((group,ident,stats))
                break
        else: remaining.append(group)
    print('checked algebraic refutations',len(closed),'open',len(remaining))
    Path('transfer-refute.json').write_text(json.dumps(dict(certified=closed,open=remaining),indent=2)+'\n')

if __name__=='__main__': main()
