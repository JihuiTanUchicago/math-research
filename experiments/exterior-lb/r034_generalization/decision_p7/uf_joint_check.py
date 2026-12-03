from jm_check import check_cert, rows, pair_masks
from pathlib import Path
import json

if __name__=="__main__":
    for name,rho in (("leaf-10-02-180",10),("leaf-10-02-150",10),("leaf-14-33333333333333-160",14)):
        records=[json.loads(s.split(" ",1)[1]) for s in Path(name+".log").read_text().splitlines()
                 if s.startswith("mixed_joint_cut ")]
        models=[json.loads(s) for s in Path(name+".jsonl").read_text().splitlines()]
        assert len(models)==len(records)
        for model,cert in zip(models,records):
            ls=[]
            for i,pair in enumerate(model):
                for side in range(2):
                    if side==0 and i<14-rho: continue
                    masks=[m for j,m in enumerate(pair_masks) if int(pair[1-side],16)>>j&1]
                    ls.append(tuple(sum(m^(1<<r) for m in masks if m&3==1<<r) for r in (0,1)))
            check_cert(ls,rows(3),cert)
        print(name,"unrestricted joint-image separators independently verified",len(records))
