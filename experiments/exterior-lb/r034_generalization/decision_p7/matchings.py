"""Bounded exact calls for each local perfect matching at rho=14."""
from concurrent.futures import ThreadPoolExecutor
from itertools import permutations
from pathlib import Path
import subprocess
import sys

lam = int(sys.argv[1])
p = 7
out = Path(f"match-{lam}")
out.mkdir(exist_ok=True)
perms = [m for m in permutations(range(p)) if all((i-j)%p in (0,1,pow(lam,-1,p)) for i,j in enumerate(m))]
def run(m):
    arg = ",".join(map(str,m))
    logfile = out / ("".join(map(str,m))+".log")
    with logfile.open("w") as log:
        subprocess.run([sys.executable,"decide.py",str(lam),"14","--matching",arg,"--seconds","30"],stdout=log,check=True)
    lines = logfile.read_text().splitlines()
    status = next(s for s in lines if s in ("sat","unsat","unknown"))
    if status=="sat":
        subprocess.run([sys.executable,"verify.py",str(logfile),str(lam),"14"],check=True)
    return arg,status
with ThreadPoolExecutor(max_workers=3) as pool:
    for arg,status in pool.map(run,perms):
        print(arg,status,flush=True)

