"""Check learned obstructions against every pure coefficient of their source model."""
from collections import Counter
from zipfile import ZipFile
import json
from pathlib import Path
from adaptive_edge import certificate
from audit_sparse_pairs import indices
from common_contraction import dimensions
from decide import code_target
from mixed_joint import slots,partners
from shared_edge_audit import rejected,targets


def check(raw,rho,lam):
    model=json.loads(raw)
    words=[int(model[i][s],16) for i,s in partners(rho)]
    ls=[tuple(sum((w>>k&1)<<(2+j) for j,k in enumerate(ix)) for ix in indices) for w in words]
    tr=[{sum(1<<v for v in q[1:]) for q in code_target(7,lam) if q[0]==r} for r in (0,1)]
    cert=certificate(ls,tr)
    assert bool(cert)==bool(rejected(model,rho,targets(lam)))
    if cert:
        rhs=0
        pure={}
        for k in cert:
            r,q=slots[k]
            rhs ^= q in tr[r]
            for j,forms in enumerate(ls):
                v=q&forms[r]
                while v:
                    b=v&-v
                    pure[j,q^b]=1^pure.get((j,q^b),0)
                    v^=b
        assert rhs and not any(pure.values())
    return len(cert or []), dimensions(ls,tr)


if __name__=='__main__':
    root=Path("staged47063107401")
    sizes=Counter()
    deficiencies=Counter()
    cross=Counter()
    for e in json.loads((root/"manifest.json").read_text()):
        with ZipFile(root/f"{e['index']}.zip") as z:
            rho=json.loads(z.read('job.json'))['leaf']['rho']
            for raw in z.read('models.jsonl').splitlines():
                n,(k,d)=check(raw,rho,3)
                sizes[n]+=1
                deficiencies[d]+=1
                cross[bool(n),bool(d)]+=1
    print('edge trace sizes',sorted(sizes.items()))
    print('common contraction obstruction ranks',sorted(deficiencies.items()))
    print('edge-hit/common-hit',sorted(cross.items()))
    for raw in Path('leaf-10-00-120-retry.jsonl').read_text().splitlines():
        print('separately feasible reference: edge trace size, (kernel dimension, obstruction rank)',check(raw,10,3))
