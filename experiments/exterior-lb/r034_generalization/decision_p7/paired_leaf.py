"""Run one arm on the same seed and rank-14 all-threes leaf."""
import argparse
import subprocess
import sys

p = argparse.ArgumentParser()
p.add_argument("arm",choices=["base","original","reduced","shear"])
p.add_argument("--seconds",type=int,default=120)
args=p.parse_args()
cmd = [sys.executable,"decide.py","3","14","--gauge","--full-word","--cube","3"*14,
       "--refinement-seed","representative-final.json","--refinement-batch","1",
       "--seconds",str(args.seconds)]
if args.arm != "base":
    seed = "projected-all.json" if args.arm in ("original","shear") else "quotient-duals.json"
    cmd += ["--exact-duals","--dual-seed",seed]
if args.arm=="shear":
    cmd.append("--factor-shear")
subprocess.run(cmd,check=True)
