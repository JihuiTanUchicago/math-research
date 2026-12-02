"""Independently verify both quotient cuts reloaded by resume.py."""
from pathlib import Path
import json
from extension_audit import audit, distance, low_insert
from extension_two_audit import load_record

prior = audit("compare-rank314")
log = Path(Path("compare-resume.log").read_text().split()[-1])
audit(str(log.with_suffix("")))
indices, _, words, _, _ = load_record("compare-two14.log")
frozen = {}
for word in words:
    low_insert(frozen,word)
distances = []
for line in log.with_suffix(".jsonl").read_text().splitlines():
    model = json.loads(line)
    d = distance(model,indices,frozen)
    assert d >= 3
    for _,record,old in prior:
        assert distance(model,record[0],old)>=2
    distances.append(d)
print("replayed fixed rank-three cut, observed quotient ranks",distances)
print("previous adaptive rank-two checks",len(prior)*len(distances))
