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
parser.add_argument("--checkpoint",help="continue an archived adaptive job by log filename")
parser.add_argument("--joint-mixed",action="store_true",help="switch a resumed job to joint mixed-row elimination")
parser.add_argument("--joint-pencil",action="store_true",help="first test the extension-field row pencil")
parser.add_argument("--checkpoint-models",type=int,default=0)
parser.add_argument("--joint-color",action="store_true",help="pivot on nonmonochromatic cubic rows first")
parser.add_argument("--joint-scalar",action="store_true",help="use all row-containing coefficients in linear completion")
parser.add_argument("--quotient-row",help="attach a first-row quotient seed on restart")
parser.add_argument("--first-cubic",action="store_true")
parser.add_argument("--tripartite",action="store_true",help="activate all XYZW equations on this continuation")
parser.add_argument("--exact-seed",help="file of exact quartet parity equations for a resumed job")
parser.add_argument("--block-lines",action="store_true")
parser.add_argument("--block-planes",action="store_true")
parser.add_argument("--mixed-orbit",action="store_true")
parser.add_argument("--shared-orbit",action="store_true")
parser.add_argument("--adaptive-edge",action="store_true")
parser.add_argument("--column-repair",action="store_true")
parser.add_argument("--coordinate-cover",action="store_true")
args = parser.parse_args()
if (args.tripartite or args.quotient_row or args.first_cubic) and not args.checkpoint:
    parser.error("projection options require an adaptive checkpoint")
if args.exact_seed and not args.checkpoint:
    parser.error("--exact-seed requires --checkpoint")
modes=[name for name,selected in (("joint-pencil",args.joint_pencil),("joint-color",args.joint_color),
       ("joint-scalar",args.joint_scalar),("joint-mixed",args.joint_mixed)) if selected]
if len(modes)>1 or (modes and not args.checkpoint):
    parser.error("select one completion mode on an adaptive checkpoint")
if args.checkpoint_models<0 or (args.checkpoint_models and not args.checkpoint):
    parser.error("a model quota requires an adaptive checkpoint and a nonnegative value")
state_file = Path("frontier.json")
state = json.loads(state_file.read_text())
if state.get("witness") or not state["pending"]:
    raise SystemExit("Inspect witness or review all recorded UNSAT leaves.")
leaf = state["pending"][0]
restart = {}
if args.checkpoint:
    prior = next((r for r in reversed(state["runs"]) if r["log"] == args.checkpoint), None)
    if not prior or not prior.get("adaptive_replay") or prior["result"] != "unknown":
        raise SystemExit("The requested log needs an unrestricted adaptive UNKNOWN record.")
    key = lambda r: (r["rho"], r["prefix"], r.get("owners", []))
    leaf = next((item for item in state["pending"] if key(item) == key(prior)), None)
    if leaf is None:
        raise SystemExit("This checkpoint leaf is no longer pending.")
    restart = {k: prior[k] for k in ("seed_in","cubic_seed","learn_image","refinement_batch","adaptive_replay")}
    if prior.get("artifacts"):
        from staged_checkpoint import materialize
        for archive in prior["artifacts"]: materialize(archive)
        restart["artifacts"]=prior["artifacts"]
    if prior.get("first_cubic") or args.first_cubic: restart["first_cubic"]=True
    if prior.get("quotient_row") and args.quotient_row not in (None,prior["quotient_row"]):
        parser.error("replacement quotient seed must preserve previous assertions")
    if args.quotient_row or prior.get("quotient_row"): restart["quotient_row"]=args.quotient_row or prior["quotient_row"]
    if prior.get("tripartite") or args.tripartite:
        restart["tripartite"]=True
    if prior.get("two_seed"):
        restart["two_seed"] = prior["two_seed"]
    exact_seeds=prior.get("exact_seeds",[])
    if args.exact_seed:
        def supports(filename):
            return {tuple(sorted(row)) for row in json.loads(Path(filename).read_text())}
        requested = supports(args.exact_seed)
        if any(not supports(old) <= requested for old in exact_seeds):
            parser.error("replacement exact seed must include every previous support")
        exact_seeds = [args.exact_seed]
    if exact_seeds:
        restart["exact_seeds"]=exact_seeds
    earlier=prior.get("replay_logs", [])
    restart["replay_logs"] = earlier + [prior["log"]]
    restart["replay_modes"] = prior.get("replay_modes",[prior["learn_image"]]*len(earlier)) + [prior["learn_image"]]
    if modes: restart["learn_image"]=modes[0]
    if args.checkpoint_models: restart["checkpoint_models"]=args.checkpoint_models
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
if args.column_repair or (args.checkpoint and prior.get("column_repair")):
    restart["column_repair"] = True
    command.append("--column-repair")
if args.coordinate_cover or (args.checkpoint and prior.get("coordinate_cover")):
    restart["coordinate_cover"]=True
    command.append("--coordinate-cover")
if args.adaptive_edge or (args.checkpoint and prior.get("adaptive_edge")):
    if restart.get("learn_image") not in ("joint-staged","joint-mixed","joint-color","joint-pencil"):
        parser.error("--adaptive-edge requires a joint mixed checkpoint")
    restart["adaptive_edge"]=True
    command.append("--adaptive-edge")
if args.shared_orbit or (args.checkpoint and prior.get("shared_orbit")):
    restart["shared_orbit"]=True
    command.append("--shared-orbit")
if args.mixed_orbit or (args.checkpoint and prior.get("mixed_orbit")):
    restart["mixed_orbit"]=True
    command.append("--mixed-orbit")
if args.block_planes or (args.checkpoint and prior.get("block_planes")):
    restart["block_planes"]=True
    command.append("--block-planes")
elif args.block_lines or (args.checkpoint and prior.get("block_lines")):
    restart["block_lines"]=True
    command.append("--block-lines")
if args.checkpoint:
    command += ["--refinement-seed",restart["seed_in"],"--refinement-batch",str(restart["refinement_batch"]),
                "--learn-image",restart["learn_image"],"--cubic-seed",restart["cubic_seed"]]
    if restart.get("first_cubic"): command.append("--first-cubic")
    if restart.get("quotient_row"): command+=["--quotient-row",restart["quotient_row"]]
    if args.checkpoint_models: command+=["--checkpoint-models",str(args.checkpoint_models)]
    if restart.get("tripartite"): command.append("--tripartite")
    if restart.get("two_seed"):
        command += ["--two-seed",restart["two_seed"]]
    if restart.get("exact_seeds"):
        command += ["--exact-duals","--dual-seed",restart["exact_seeds"][0]]
    for mode,archived in zip(restart["replay_modes"],restart["replay_logs"],strict=True):
        command += ["--replay-run",mode,archived]
    command += ["--samples",str(log.with_suffix(".jsonl"))]
with log.open("x") as out:
    subprocess.run(command,stdout=out,check=True)
status = next(s for s in log.read_text().splitlines() if s in ("sat","unsat","unknown"))
state["pending"].remove(leaf)
if status == "sat":
    assert verify(log,3) == rho
    state["witness"] = str(log)
elif status == "unsat":
    state["unsat_to_certify"].append({**leaf,"log":str(log)})
else:
    state["pending"].append(leaf)
state["runs"].append({**leaf,**restart,"result":status,"seconds":seconds,"log":str(log)})
from incidence_prefix import prune
prune(state)
temporary = state_file.with_suffix(".tmp")
temporary.write_text(json.dumps(state,indent=2)+"\n")
temporary.replace(state_file)
print(status, rho, repr(prefix), log)

