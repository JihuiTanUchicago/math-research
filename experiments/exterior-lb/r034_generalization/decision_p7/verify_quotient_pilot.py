"""Re-evaluate pilot models in the original mixed coordinates and forward quotient."""
import json
from pathlib import Path
from audit_staged_artifacts import check_model
from measure_quotient_row import forms
from quotient_row import images,terms
probes=set(json.loads(Path("quotient-row-seed.json").read_text()))
for k in (0,4):
    stem="quotient-pilot"+str(k)
    logs=Path(stem+".log").read_text().splitlines()
    certs=[json.loads(s.split(" ",1)[1]) for s in logs if s.startswith("mixed_joint_cut ")]
    model_lines=Path(stem+".jsonl").read_text().splitlines()
    passes=fails_row=0
    for raw,c in zip(model_lines,certs,strict=True):
        m=json.loads(raw)
        check_model(m,9,c)
        output=terms(images(forms(m,9)),3)
        passes+=probes.isdisjoint(output)
        fails_row+=bool(output)
    if k: assert passes==len(model_lines)
    print(k,"models",len(model_lines),"pass four probes",passes,"fail full first row",fails_row,"checked coupled cuts",len(certs))
