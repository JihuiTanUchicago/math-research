"""Exercise one pending leaf at each remaining rank with all three exact duals."""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def run(leaf):
    rho,prefix = leaf["rho"],leaf["prefix"]
    args = [sys.executable,"decide.py","3",str(rho),"--gauge","--full-word","--cyclic",
            "--cube",prefix,"--dual-seed","projected-all.json","--exact-duals",
            "--refinement-batch","1","--seconds","130"]
    if leaf.get("owners"):
        args += ["--owners",*map(str,leaf["owners"])]
    with Path(f"projected-sweep{rho}.log").open("x") as out:
        subprocess.run(args,stdout=out,check=True)


if __name__=="__main__":
    pending = json.loads(Path("frontier.json").read_text())["pending"]
    with ThreadPoolExecutor(max_workers=5) as pool:
        list(pool.map(run,[next(x for x in pending if x["rho"]==r) for r in [8,9,11,12,13]]))
