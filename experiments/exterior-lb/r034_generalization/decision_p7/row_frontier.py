"""Run one resumable logical checkpoint per frozen pending leaf."""
import concurrent.futures
import json
from pathlib import Path
import subprocess
import sys
from verify import verify

out=Path("row-batch")
def run(item):
    i,leaf=item
    stem=out/f"job{i:02}"
    args=[sys.executable,"decide.py","3",str(leaf["rho"]),"--gauge","--full-word","--cube",leaf["prefix"],
          "--seconds","1800","--checkpoint-models","8","--refinement-batch","4","--learn-image","joint-scalar",
          "--exact-duals","--dual-seed","uf-seven.json","--refinement-seed","row-start.json",
          "--samples",str(stem.with_suffix(".jsonl"))]
    if leaf.get("owners"): args+=["--owners",*map(str,leaf["owners"])]
    with stem.with_suffix(".log").open("x") as sink:
        subprocess.run(args,stdout=sink,stderr=subprocess.STDOUT,check=True)
    log=stem.with_suffix(".log")
    status,=[x for x in log.read_text().splitlines() if x in ("unknown","sat","unsat")]
    if status=="sat": assert verify(log,3)==leaf["rho"]
    print(i,leaf,status,flush=True)
    return status

if __name__=="__main__":
    state=json.loads(Path("frontier.json").read_text())
    out.mkdir()
    (out/"leaves.json").write_text(json.dumps(state["pending"],indent=2)+"\n")
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for result in concurrent.futures.as_completed([pool.submit(run,item) for item in enumerate(state["pending"])]):
            result.result()
