"""Paired diagnostic using a common checkpoint, solver budget and model quota."""
from pathlib import Path
import subprocess,sys
from verify import verify

def run(probes):
    stem="quotient-pilot"+str(probes)
    args=[sys.executable,"decide.py","3","9","--gauge","--full-word","--cube","022",
          "--refinement-batch","4","--learn-image","joint-staged","--exact-duals","--dual-seed","uf-seven.json",
          "--refinement-seed","row-start.json","--replay-run","joint-scalar","row-batch/job30.log",
          "--seconds","65","--checkpoint-models","8","--samples",stem+".jsonl"]
    if probes: args+=["--quotient-row","quotient-row-seed.json"]
    with Path(stem+".log").open("x") as f: subprocess.run(args,stdout=f,check=True)
    lines=Path(stem+".log").read_text().splitlines()
    status,=[s for s in lines if s in ("unknown","unsat","sat")]
    if status=="sat": assert verify(stem+".log",3)==9
    print(probes,status,len(Path(stem+".jsonl").read_text().splitlines()),lines[-1])
if __name__=="__main__": run(int(sys.argv[1]))
