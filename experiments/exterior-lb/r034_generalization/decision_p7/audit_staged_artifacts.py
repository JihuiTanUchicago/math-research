"""Verify the partial long batch and compare its archived models to the XYZW projection."""
from collections import Counter
from hashlib import sha256
from itertools import combinations,product
from pathlib import Path
from zipfile import ZipFile
import json,re,sys
from compare_check import pairs,pair_masks,target
from audit_frontier import audit
from verify import verify

DIR=Path("staged47063107401")
EDGE={m:i for i,m in enumerate(pair_masks)}
CUBICS=list(combinations(range(2,23),3))
GOAL=target(3)
XYZW=[(r,(i,j,k)) for r,i,j,k in product(range(2),range(2,9),range(9,16),range(16,23))]

def projected_impossible(ls):
    # Keep only rows of type XYZW, using the SAME pure slots on both rows.
    bas={}
    columns={}
    for r,vs in XYZW:
        row=0
        for j,v in enumerate(vs):
            edge=tuple(u for u in vs if u!=v)
            key=r,v,edge
            if key not in columns:
                cols=ls[r,v]
                columns[key]=sum(1<<(253*s+EDGE[sum(1<<w for w in edge)]) for s in cols)
            row^=columns[key]
        rhs=int(((1<<r)|sum(1<<w for w in vs)) in GOAL)
        while row:
            p=row.bit_length()-1
            if p not in bas:
                bas[p]=row,rhs
                break
            x,b=bas[p];row^=x;rhs^=b
        if not row and rhs: return True
    return False

def check_model(model,rho,certificate):
    # Represent each mixed coefficient column by its bits across allowed pure slots.
    w=[[int(v,16) for v in pair] for pair in model]
    allowed=[w[i][mate] for i in range(7) for mate in (1,0) if mate==0 or i>=14-rho]
    cols={(r,v):sum(((a>>EDGE[(1<<r)|(1<<v)])&1)<<s for s,a in enumerate(allowed))
          for r in (0,1) for v in range(2,23)}
    contractions={}
    visible=0
    for k in certificate:
        r,j=divmod(k,len(CUBICS));vs=CUBICS[j]
        visible^=int(((1<<r)|sum(1<<v for v in vs)) in GOAL)
        for v in vs:
            e=tuple(u for u in vs if u!=v)
            contractions[e]=contractions.get(e,0)^cols[r,v]
    assert visible and not any(contractions.values())
    return cols

def main():
    frontier=json.loads(Path("frontier.json").read_text())
    leaves=json.loads(Path("row-batch/leaves.json").read_text())
    total=Counter()
    for art in sorted(json.loads((DIR/"manifest.json").read_text()),key=lambda a:a["index"]):
        idx=art["index"]; zpath=DIR/f"{idx}.zip"
        assert sha256(zpath.read_bytes()).hexdigest()==art["digest"].removeprefix("sha256:")
        with ZipFile(zpath) as z:
            job=json.loads(z.read("job.json"))
            leaf=leaves[idx] if idx>=0 else {"rho":9,"prefix":"3"*14}
            assert job["index"]==idx and job["leaf"]==leaf
            c=job["command"];rho=leaf["rho"];prefix=leaf["prefix"]
            assert c[1:4]==["decide.py","3",str(rho)] and c[c.index("--cube")+1]==prefix
            assert "--full-word" in c and "--gauge" in c and "--template" not in c
            owners=list(map(int,c[c.index("--owners")+1:])) if "--owners" in c else []
            assert owners==leaf.get("owners",[])
            lines=z.read("solve.log").decode().splitlines()
            status,=[s for s in lines if s in ("sat","unsat","unknown")]
            budget=int(c[c.index("--seconds")+1])
            if status=="unknown":
                assert any("reason-unknown" in s for s in lines)
                assert float(lines[-1].split("=")[1])>=budget-1
            elif status=="sat":
                log=DIR/f"witness{idx}.log";log.write_bytes(z.read("solve.log"))
                assert verify(log,3)==rho
            events=[s for s in lines if s.startswith(("mixed_joint_cut ","mixed_joint_pass "))]
            models=z.read("models.jsonl").splitlines()
            assert len(events)==len(models)
            nc=np=0
            # Test the projection on a fixed, equally weighted prefix of each trajectory.
            for j,(event,raw) in enumerate(zip(events,models,strict=True)):
                if event.startswith("mixed_joint_cut "):
                    cert=json.loads(event.split(" ",1)[1])
                    cols=check_model(json.loads(raw),rho,cert);nc+=1
                    if j<8:
                        ls={k:[i for i in range(rho) if v>>i&1] for k,v in cols.items()}
                        np+=projected_impossible(ls)
                        total["projection_tested"]+=1
            added=set()
            for s in lines:
                if s.startswith("violated="):
                    b=list(map(int,s.split("add_masks=")[1].split(",")))
                    assert not added.intersection(b) and len(b)==len(set(b))
                    added.update(b)
            total.update(jobs=1,models=len(events),cubic_rejected=nc,projection_rejected=np,seconds=budget,added=len(added))
            total[status]+=1
            print(idx,rho,prefix,status,budget,len(events),nc,len(added),np)
    print(dict(total));audit(frontier)
if __name__=="__main__": main()
