"""Audit all saved models and merge terminal worker records into their frozen frontier."""
from collections import Counter
from pathlib import Path
import json
from check_row_completion import check
from compare_check import expand,target
from audit_frontier import audit
from verify import verify

def main():
    statefile=Path("frontier.json")
    state=json.loads(statefile.read_text())
    jobs=json.loads(Path("row-batch/leaves.json").read_text())
    root={3:target(3)}
    totals=Counter()
    for i,leaf in enumerate(jobs):
        stem=Path("row-batch")/f"job{i:02}"
        log=stem.with_suffix(".log")
        lines=log.read_text().splitlines()
        status,=[s for s in lines if s in ("unknown","unsat","sat")]
        models=[json.loads(s) for s in stem.with_suffix(".jsonl").read_text().splitlines()]
        k=-1
        added=set(json.loads(Path("row-start.json").read_text()))
        for line in lines:
            if line.startswith(("row_completion_cut ","row_completion_pass ")):
                k+=1
                forms,out=expand(models[k])
                residual=out^root[3]
                assert not residual&added
                if line.startswith("row_completion_cut "):
                    support=json.loads(line.split(" ",1)[1])
                    check(list(zip(forms[::2],forms[1::2])),leaf["rho"],root[3],support)
                    assert len(residual.intersection(support))%2
                    totals["obstructions"]+=1
                    totals["two_row_obstructions"]+=any(q&3==3 for q in support)
            if line.startswith("violated="):
                xs=list(map(int,line.split("add_masks=")[1].split(",")))
                assert xs and len(xs)==len(set(xs)) and set(xs)<=residual
                assert not added.intersection(xs)
                added.update(xs)
                totals["added"]+=len(xs)
        assert k+1==len(models)
        if status=="unknown" and '(:reason-unknown "model checkpoint")' in lines:
            assert len(models)==8
            totals["model_checkpoints"]+=1
        if status=="sat": assert verify(log,3)==leaf["rho"]
        totals[status]+=1
        totals["models"]+=len(models)
        record={**leaf,"result":status,"log":str(log),"seconds":1800,"checkpoint_models":8,
                "seed_in":"row-start.json","cubic_seed":"row-empty.json","learn_image":"joint-scalar",
                "adaptive_replay":True,"exact_seeds":["uf-seven.json"],"refinement_batch":4}
        if not any(r["log"]==str(log) for r in state["runs"]):
            assert leaf in state["pending"]
            state["runs"].append(record)
            if status=="unsat":
                state["pending"].remove(leaf)
                state["unsat_to_certify"].append({**leaf,"log":str(log)})
            if status=="sat": state["witness"]=str(log)
        print(i,leaf["rho"],leaf["prefix"],status,len(models),len(added)-12)
    print(dict(totals))
    audit(state)
    tmp=statefile.with_suffix(".new")
    tmp.write_text(json.dumps(state,indent=2)+"\n")
    tmp.replace(statefile)

if __name__=="__main__": main()
