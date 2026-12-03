"""Audit the binary obstruction from extension-field probes on archived and control models."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import ast,json
from audit_staged_artifacts import check_model
from compare_check import target,pair_masks
from mixed_joint import linear_parts
from pencil_probe import probe

def rows(lam):
    goal=target(lam)
    return [{q^(1<<r) for q in goal if q&(1<<r)} for r in (0,1)]

def decode(model):
    return [[{m for k,m in enumerate(pair_masks) if int(w,16)>>k&1} for w in pair] for pair in model]

if __name__=="__main__":
    d=Path('staged47063107401')
    stats=Counter()
    for art in sorted(json.loads((d/'manifest.json').read_text()),key=lambda x:x['index']):
        with ZipFile(d/f"{art['index']}.zip") as z:
            rho=json.loads(z.read('job.json'))['leaf']['rho']
            for raw in z.read('models.jsonl').splitlines()[:8]:
                model=json.loads(raw)
                ls=linear_parts(decode(model),rho)
                flags=[bool(probe(ls,rows(3),w,False)) for w in ((1,0),(0,1),(1,1))]
                base=any(flags)
                stats.update(row0=flags[0],row1=flags[1],diagonal=flags[2])
                cert=probe(ls,rows(3))
                if cert: check_model(model,rho,cert)
                stats.update(models=1,base=int(base),extension=int(bool(cert)),extension_only=int(bool(cert) and not base),both_miss=int(not base and not cert))
    print(dict(stats))
    log=Path('shared-color-control2.log').read_text()
    factors=ast.literal_eval(log.split('Verified SAT witness: ')[1])
    for w in ((1,0),(0,1),(1,1),(1,2),(1,3)):
        assert probe(linear_parts(factors,14),rows(2),w) is None
    print("verified LB39 witness passes all five projective F4 slopes")
