"""Run complete patch equations for still-open triples; no global frontier updates."""
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout
from pathlib import Path
import json
from patch_smt import solve
from transfer_triples import FORMS,BASE

def worker(group):
    K=BASE|sum(1<<i for i in group)
    with Path('triple-logs',f'{K}.log').open('w') as f, redirect_stdout(f):
        print('extra',group,'K',K)
        status=solve(FORMS,K,4,Path('triple-cores'),staged=True)
        print('result',status)
    return group,status

if __name__=='__main__':
    for d in ('triple-logs','triple-cores'): Path(d).mkdir(exist_ok=True)
    groups=json.loads(Path('transfer-refute.json').read_text())['open']
    with ProcessPoolExecutor(max_workers=4) as pool:
        for group,status in pool.map(worker,groups):
            print(group,status,flush=True)
            if status=='sat': break
