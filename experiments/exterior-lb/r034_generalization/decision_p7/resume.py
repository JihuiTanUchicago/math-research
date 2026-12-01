"""Process one unrestricted leaf. Commit the updated state and logs after a run."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from verify import verify
from cyclic_prefixes import smaller_rotation

parser = argparse.ArgumentParser()
parser.add_argument("--seconds", type=int, default=3600)
args = parser.parse_args()
state_file = Path("frontier.json")
state = json.loads(state_file.read_text())
if state.get("witness") or not state["pending"]:
    raise SystemExit("Inspect witness or review all recorded UNSAT leaves.")
leaf = state["pending"][0]
rho, prefix = leaf["rho"], leaf["prefix"]
seconds = max(args.seconds,leaf.get("seconds",0))
owners = leaf.get("owners", [])
suffix = "-o" + "_".join(map(str,owners)) if owners else ""
log = Path(f"leaf-{rho}-{prefix or 'root'}{suffix}-{seconds}.log")
command = [sys.executable,"decide.py","3",str(rho),"--gauge","--cyclic","--full-word","--cube",prefix,"--seconds",str(seconds)]
if owners:
    command += ["--owners", *map(str,owners)]
while log.exists():
    log = log.with_name(log.stem+"-retry.log")
with log.open("x") as out:
    subprocess.run(command,stdout=out,check=True)
status = next(s for s in log.read_text().splitlines() if s in ("sat","unsat","unknown"))
state["pending"].pop(0)
if status == "sat":
    assert verify(log,3) == rho
    state["witness"] = str(log)
elif status == "unsat":
    state["unsat_to_certify"].append({**leaf,"log":str(log)})
else:
    state["pending"].append(leaf)
state["runs"].append({**leaf,"result":status,"seconds":seconds,"log":str(log)})
from incidence_prefix import prune
prune(state)
temporary = state_file.with_suffix(".tmp")
temporary.write_text(json.dumps(state,indent=2)+"\n")
temporary.replace(state_file)
print(status, rho, repr(prefix), log)

