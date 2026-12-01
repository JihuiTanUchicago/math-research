"""Process one unrestricted leaf. Commit the updated state and logs after a run."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from verify import verify
from cyclic_prefixes import smaller_rotation

parser = argparse.ArgumentParser()
parser.add_argument("--seconds", type=int, default=300)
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
with log.open("w") as out:
    subprocess.run(command,stdout=out,check=True)
status = next(s for s in log.read_text().splitlines() if s in ("sat","unsat","unknown"))
state["pending"].pop(0)
if status == "sat":
    assert verify(log,3) == rho
    state["witness"] = str(log)
elif status == "unsat":
    state["unsat_to_certify"].append({**leaf,"log":str(log)})
elif len(prefix)<14:
    for i in range(4):
        child = {"rho":rho, "prefix":prefix+str(i)}
        shift = smaller_rotation(child["prefix"])
        if shift is None:
            state["pending"].append(child)
        else:
            state["symmetry_skips"].append({**child,"shift":shift})
elif prefix=="3"*14 and len(owners)<42:
    state["pending"].extend({"rho":rho,"prefix":prefix,"owners":owners+[i]} for i in range(rho))
else:
    state["pending"].append({**leaf,"seconds":seconds*2})
state["runs"].append({**leaf,"result":status,"seconds":seconds,"log":str(log)})
from incidence_prefix import prune
prune(state)
temporary = state_file.with_suffix(".tmp")
temporary.write_text(json.dumps(state,indent=2)+"\n")
temporary.replace(state_file)
print(status, rho, repr(prefix), log)

