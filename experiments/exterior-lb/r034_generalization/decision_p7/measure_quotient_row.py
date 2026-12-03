"""Choose four coefficient tests on early trajectories; measure on disjoint jobs."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
import json
from compare_check import pairs
from mixed_joint import partners
from quotient_row import images,terms

def forms(model,rho):
    ix=[pairs.index((0,2+j)) for j in range(21)]
    for i,mate in partners(rho):
        word=int(model[i][mate],16)
        yield sum(((word>>s)&1)<<j for j,s in enumerate(ix))

if __name__=="__main__":
    root=Path('staged47063107401')
    train=[]; hold=[]
    for a in sorted(json.loads((root/'manifest.json').read_text()),key=lambda a:a['index']):
        with ZipFile(root/f"{a['index']}.zip") as z:
            rho=json.loads(z.read('job.json'))['leaf']['rho']
            # Keep parent and all of its owner children on the same side.
            group=z.read('job.json')
            leaf=json.loads(group)['leaf']
            if rho==9 and leaf['prefix']=='3'*14: training=False
            else: training=a['index']%2==0
            for raw in z.read('models.jsonl').splitlines():
                row=terms(images(forms(json.loads(raw),rho)),3)
                (train if training else hold).append(row)
    probes=[];live=train
    for _ in range(4):
        counts=Counter(q for r in live for q in r)
        if not counts: break
        hit=min(counts,key=lambda q:(-counts[q],q))
        probes.append(hit)
        live=[r for r in live if hit not in r]
    print("training",len(train),"held-out",len(hold),"zero projections",sum(not r for r in train+hold))
    for n in range(1,len(probes)+1):
        s=set(probes[:n])
        print(n,probes[n-1],"training rejected",sum(not s.isdisjoint(r) for r in train),"held-out rejected",sum(not s.isdisjoint(r) for r in hold))
    Path("quotient-row-seed.json").write_text(json.dumps(probes)+"\n")
