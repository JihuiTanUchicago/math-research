"""Run one long continuation from immutable local evidence in an isolated checkout."""
from pathlib import Path
from zipfile import ZipFile
import json
import subprocess
import sys
from verify import verify


def run(i):
    out=Path("row-long")
    out.mkdir()
    state=json.loads(Path("frontier.json").read_text())
    leaf={"rho":9,"prefix":"3"*14} if i==-1 else json.loads(Path("row-batch/leaves.json").read_text())[i]
    rho,prefix=leaf["rho"],leaf["prefix"]
    if i>=0 and leaf not in state["pending"]:
        raise ValueError("leaf no longer pending")
    seeds=set(json.loads(Path("row-start.json").read_text()))
    replay={}
    args=[]
    extra={"cubic_seed":set(),"two_seed":set()}
    for record in state["runs"]:
        if (record["rho"],record["prefix"],record.get("owners",[]))!=(rho,prefix,leaf.get("owners",[])):
            continue
        if not record.get("adaptive_replay"): continue
        if record.get("artifacts"):
            from staged_checkpoint import materialize
            for archive in record["artifacts"]: materialize(archive)
        seeds.update(json.loads(Path(record["seed_in"]).read_text()))
        for field in extra:
            if record.get(field): extra[field].add(record[field])
        history=record.get("replay_logs",[])
        for mode,log in zip(record.get("replay_modes",[record["learn_image"]]*len(history)),history,strict=True):
            replay[log]=mode
        replay[record["log"]]=record["learn_image"]
    # Restore complete logical records from the interrupted traces on precisely their domains.
    previous={ (9,"3"*14):["progress-parent9"],(10,"00"):["progress-10-00"],
               (8,"3"*14):["progress-8"],(10,"02"):["compressed/leaf-10-02-3600","leaf-10-02-3600"],
               (14,"3"*14):["scalar-cont/leaf-14-33333333333333-1800"] }
    with ZipFile("row-interrupted.zip") as z:
        for name in previous.get((rho,prefix),[]):
            dest=out/(name.replace("/","_")+".replay")
            dest.write_bytes(z.read(name+".log"))
            replay[str(dest)]="joint-scalar" if name.startswith("scalar-cont") else "joint-mixed"
    for log,mode in replay.items(): args+=["--replay-run",mode,log]
    cubics={tuple(row) for p in extra["cubic_seed"] for row in json.loads(Path(p).read_text())}
    if cubics:
        fn=out/"cubics.json"
        fn.write_text(json.dumps(sorted(cubics)))
        args+=["--cubic-seed",str(fn)]
    if extra["two_seed"]:
        seed,=extra["two_seed"]
        args+=["--two-seed",seed]
    seedpath=out/"seed.json"
    seedpath.write_text(json.dumps(sorted(seeds)))
    if leaf.get("owners"): args+=["--owners",*map(str,leaf["owners"])]
    budget=3600 if i<0 or (rho==10 and prefix in ("00","02")) else 1800
    log=out/"solve.log"
    cmd=[sys.executable,"decide.py","3",str(rho),"--gauge","--full-word","--cube",prefix,"--seconds",str(budget),
         "--learn-image","joint-staged","--refinement-batch","4","--exact-duals","--dual-seed","uf-seven.json",
         "--refinement-seed",str(seedpath),"--samples",str(out/"models.jsonl"),*args]
    (out/"job.json").write_text(json.dumps(dict(index=i,leaf=leaf,command=cmd),indent=2))
    with log.open("x") as f: subprocess.run(cmd,stdout=f,check=True)
    status,=[s for s in log.read_text().splitlines() if s in ("sat","unknown","unsat")]
    if status=="sat": assert verify(log,3)==rho
    print(leaf,status)
if __name__=="__main__": run(int(sys.argv[1]))
