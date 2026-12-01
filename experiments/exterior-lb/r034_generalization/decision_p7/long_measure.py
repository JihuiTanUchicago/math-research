"""Run a frozen frontier with bounded parallelism and no mutation or splitting."""
import concurrent.futures
import json
import subprocess
import sys
from pathlib import Path
from time import monotonic
from verify import verify

def run(item):
    tag, leaf, seconds = item
    dest = Path("long-logs") / (tag+".log")
    cmd = [sys.executable,"decide.py","3",str(leaf["rho"]),"--gauge","--full-word","--cube",leaf["prefix"],"--seconds",str(seconds)]
    if leaf.get("owners"):
        cmd += ["--owners", *map(str,leaf["owners"])]
    start = monotonic()
    with dest.open("x") as out:
        print("START",tag,cmd,flush=True)
        rc = subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT).returncode
    status = next((s for s in dest.read_text().splitlines() if s in ("sat","unsat","unknown")), "interrupted")
    if rc: status="interrupted"
    if status=="sat": assert verify(dest,3)==leaf["rho"]
    print("END",tag,status,round(monotonic()-start,2),flush=True)

if __name__=="__main__":
    state=json.loads(Path("frontier.json").read_text())
    jobs=[("parent9",{"rho":9,"prefix":"3"*14},3600)]
    for i,leaf in enumerate(state["pending"]):
        jobs.append((f"leaf{i}",leaf,3600 if leaf=={"rho":10,"prefix":"00"} else 1800))
    Path("long-logs").mkdir(exist_ok=False)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(run,jobs))
