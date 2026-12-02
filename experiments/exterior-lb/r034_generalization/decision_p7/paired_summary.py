"""Summarize terminal verdicts and save the union of activated coefficient masks."""
import json
from pathlib import Path
from refinement_seed import collect

seed = set(json.loads(Path("representative-final.json").read_text()))
initial = len(seed)
for arm in ("base","original","reduced","shear"):
    path=Path(f"paired-{arm}.log")
    lines=path.read_text().splitlines()
    terminal=[x for x in lines if x in {"sat","unknown","unsat"}]
    if len(terminal)!=1 or not any(x.startswith("elapsed_seconds=") for x in lines):
        raise ValueError(f"incomplete log {path}")
    rounds,masks=collect([path])
    seed.update(masks)
    print(arm,terminal[0],"rejections",rounds)
Path("paired-next.json").write_text(json.dumps(sorted(seed))+"\n")
print("seed",initial,"->",len(seed))
