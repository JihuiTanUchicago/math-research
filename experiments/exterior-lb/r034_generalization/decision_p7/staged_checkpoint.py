"""Register audited long-run traces without changing the frozen leaf partition."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile

def materialize(path):
    archive=Path(path)
    out=archive.with_suffix("")
    out.mkdir(exist_ok=True)
    with ZipFile(archive) as z:
        for n in z.namelist():
            if Path(n).name!=n or not (n in ("seed.json","cubics.json","solve.log","job.json","models.jsonl") or n.endswith(".replay")):
                raise ValueError("unexpected archive member")
            (out/n).write_bytes(z.read(n))
    return out

def register():
    from audit_frontier import audit
    from verify import verify
    d=Path("staged47063107401")
    statepath=Path("frontier.json")
    state=json.loads(statepath.read_text())
    for a in sorted(json.loads((d/"manifest.json").read_text()),key=lambda a:a["index"]):
        idx=a["index"]
        path=d/f"{idx}.zip"
        assert sha256(path.read_bytes()).hexdigest()==a["digest"].removeprefix("sha256:")
        out=materialize(path)
        job=json.loads((out/"job.json").read_text()); leaf=job["leaf"]; c=job["command"]
        def inputpath(p): return str(out/Path(p).name) if p.startswith("row-long/") else p
        log=str(out/"solve.log");lines=Path(log).read_text().splitlines()
        status,=[s for s in lines if s in ("sat","unsat","unknown")]
        if any(r["log"]==log for r in state["runs"]): continue
        if idx>=0: assert leaf in state["pending"]
        pos=[i for i,v in enumerate(c) if v=="--replay-run"]
        record={**leaf,"result":status,"seconds":int(c[c.index("--seconds")+1]),"log":log,
                "artifacts":[str(path)],"adaptive_replay":True,"learn_image":"joint-staged",
                "refinement_batch":4,"exact_seeds":["uf-seven.json"],
                "seed_in":inputpath(c[c.index("--refinement-seed")+1]),
                "cubic_seed":inputpath(c[c.index("--cubic-seed")+1]) if "--cubic-seed" in c else "row-empty.json",
                "replay_logs":[inputpath(c[i+2]) for i in pos],"replay_modes":[c[i+1] for i in pos]}
        if "--two-seed" in c: record["two_seed"]=inputpath(c[c.index("--two-seed")+1])
        if idx<0: record["overlapping_parent"]=True
        if status=="sat":
            assert verify(log,3)==leaf["rho"];state["witness"]=log
        if status=="unsat" and idx>=0:
            state["pending"].remove(leaf)
            state["unsat_to_certify"].append({**leaf,"log":log})
        state["runs"].append(record)
    audit(state)
    temp=statepath.with_suffix(".new");temp.write_text(json.dumps(state,indent=2)+"\n");temp.replace(statepath)

if __name__=="__main__": register()
