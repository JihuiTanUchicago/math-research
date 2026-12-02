"""Add a separator outside the projected span after checking full projected rank."""
import json
from pathlib import Path
from joint_image import image
from shared_cubic import certificates,load_forms,target_rows
from refinement_seed import collect

forms=load_forms("joint-models.jsonl")
fs=[set(s) for s in json.loads(Path("joint-basis.json").read_text())]
assert len(image(forms,fs))==1<<len(fs)
rank,g=certificates(forms)
assert g and any(len(set(g)&t)%2 for t in target_rows)
new=image(forms,fs+[set(g)])
assert all(x<1<<len(fs) for x in new)
print("full cubic image rank",rank,"new separator terms",len(g),"extended image cardinality",len(new))
Path("joint-extended.json").write_text(json.dumps([sorted(f) for f in fs]+[g])+"\n")
seed=set(json.loads(Path("shared-next14.json").read_text()))
_,added=collect([Path("joint-leaf14.log")])
Path("joint-seed14.json").write_text(json.dumps(sorted(seed.union(added)))+"\n")
