"""Enlarge the repair support and save finite dual certificates for the full target."""
import json
from itertools import combinations
from pathlib import Path
from patch_space import run
from row_lift_walk import indices,target
from tangent_delta import witness
from verify import verify

def main():
    forms=witness()
    core=2
    for t in target(3,1)[:4]:
        core |= t
    extra=list(indices(((1<<23)-1)^core))
    certs=[]
    for num in range(2):
        for vs in combinations(extra,num):
            K=core|sum(1<<v for v in vs)
            dual=[]
            n,r,status,sol=run(forms,K,15,dual)
            print('extra',vs,'kernel',n,'quadratic span rank',r,status,'dual weight',len(dual),flush=True)
            if sol is not None:
                path=Path('patch-full.log')
                path.write_text('Verified SAT witness: '+repr([(sorted(a),sorted(b)) for a,b in zip(sol[::2],sol[1::2])])+'\n')
                verify(path,3)
                return
            if status=='outside-span':
                certs.append(dict(K=K,dual=dual,nullity=n))
    Path('patch-full-certs.json').write_text(json.dumps(certs,indent=2)+'\n')

if __name__=='__main__':
    main()
